/*
  AZ Driving School - admin panel API  (Vercel serverless function, no npm packages)
  Used by /admin/ to log in and to change prices, offers, contact details, government fees and the banner.

  HOW IT WORKS - DIRECT PUBLISHING (recommended, no GitHub commits)
    Saving in the panel stores your settings in the Vercel environment variable AZ_CONTENT_JSON and starts a rebuild with a Vercel Deploy Hook.
    Vercel runs build.py (vercel.json buildCommand), which reads AZ_CONTENT_JSON, and publishes. About 1 minute. The panel shows when it is live.
    Nothing is pushed to the repository. Earlier versions are kept in AZ_CONTENT_HISTORY (last 12) for the History tab.

    ONE-TIME SETUP for direct publishing (Vercel > Project > Settings > Environment Variables):
      AZ_VERCEL_TOKEN  Vercel > Account Settings > Tokens > Create (scope: your account/team). Lets the panel save settings.
      AZ_DEPLOY_HOOK   Vercel > Project > Settings > Git > Deploy Hooks > create one for your production branch. Paste the URL.
      AZ_TEAM_ID       only if the project belongs to a Vercel team (Team Settings > General > Team ID).
      AZ_PROJECT_ID    optional: Vercel provides VERCEL_PROJECT_ID itself (Settings > General > Project ID if it is missing).
      Also set the project Build Command to:  python3 build.py   (vercel.json already contains it).

  ALTERNATIVE (GitHub mode, used only if the three direct-publishing settings above are missing)
    Saving commits content.json to your GitHub repo. The GitHub Action "Rebuild site" (.github/workflows/rebuild.yml) then runs build.py and Vercel publishes it.

  GitHub mode setup (Vercel > Project > Settings > Environment Variables)
    GITHUB_TOKEN   required to save. GitHub > Settings > Developer settings > Fine-grained tokens > Generate:
                   Repository access = only your site repo, Permissions > Contents = Read and write. Paste the token here.
    ADMIN_SECRET   recommended: any long random text (signs the login cookie).
    ADMIN_PASSWORD optional: set this to change the password without touching code (overrides the built-in one).
    GITHUB_REPO / GITHUB_BRANCH optional: "owner/name" and branch. Vercel already provides them when the project is connected to Git.

  EXTRA SAFETY (all optional, set in Vercel):
    ADMIN_TOTP_SECRET  turns on 2-step sign-in: password + 6-digit code from Google/Microsoft Authenticator. Make one with:  node tools/make-2fa.js
    ADMIN_ALLOW_IPS    comma separated IP addresses allowed to reach the panel at all (everyone else gets a plain 404).

  PASSWORD: the built-in password is stored only as a scrypt hash below (never as plain text). Keep the repo PRIVATE.
  LOCAL TEST: run  node dev-server.js  - saving then writes content.json and runs  python3 build.py  on your computer.
*/
'use strict';
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');
const { execFile } = require('child_process');

const ROOT = path.join(__dirname, '..');
const FILE = 'content.json';
const BUILT_IN_HASH = 'scrypt$16384$8$1$GyNMPvR0A2fFvgrtr9Teeg==$ulltaOojuqK1G317avKXjG+c9eH7GFpzcyWM/Bj6WoM=';
const SESSION_HOURS = 8;
const GH_API = (process.env.GITHUB_API_URL || 'https://api.github.com').replace(/\/+$/, '');

const DEFAULTS = {
  updated: '2026-11-14',
  /* two price lists: manual and automatic (same in every area). intro = the First 2 lessons offer */
  prices: {
    man:  { intro: 60, standard: 40, block5: 190, block10: 370, pass_plus: 250, motorway_refresher: 85, eco: 90 },
    auto: { intro: 80, standard: 45, block5: 215, block10: 395, pass_plus: 250, motorway_refresher: 90, eco: 90 }
  },
  contact: { phone: '+44 7380 323268', email: 'info@azdriving.co.uk' },
  fees: { provisional: 34, theory: 23, practical_weekday: 62, practical_evening: 75 },
  banner: { enabled: false, text: '', link_text: '', link_url: '' }
};

/* ------------------------------------------------------------------ helpers */
const sha256 = s => crypto.createHash('sha256').update(String(s)).digest();
const sleep = ms => new Promise(r => setTimeout(r, ms));
const b64u = b => Buffer.from(b).toString('base64').replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
const fromB64u = s => Buffer.from(s.replace(/-/g, '+').replace(/_/g, '/'), 'base64');
const eq = (a, b) => crypto.timingSafeEqual(sha256(a), sha256(b));
const revOf = text => crypto.createHash('sha1').update(Buffer.from(text, 'utf8')).digest('hex').slice(0, 12);
const today = () => new Date().toLocaleDateString('en-CA', { timeZone: 'Europe/London' });
const clientIp = req => String((req.headers['x-forwarded-for'] || '').split(',')[0] || (req.socket && req.socket.remoteAddress) || 'x').trim();
const isHttps = req => String(req.headers['x-forwarded-proto'] || '').split(',')[0] === 'https' || !!process.env.VERCEL;

function passwordOk(pw) {
  if (typeof pw !== 'string' || !pw || pw.length > 200) return false;
  if (process.env.ADMIN_PASSWORD) return eq(pw, process.env.ADMIN_PASSWORD);
  const rec = (process.env.ADMIN_PASSWORD_HASH || BUILT_IN_HASH).split('$');
  if (rec[0] !== 'scrypt' || rec.length !== 6) return false;
  const want = Buffer.from(rec[5], 'base64');
  const got = crypto.scryptSync(pw, Buffer.from(rec[4], 'base64'), want.length, { N: +rec[1], r: +rec[2], p: +rec[3] });
  return got.length === want.length && crypto.timingSafeEqual(got, want);
}

/* ---- 2-step sign-in: standard TOTP (RFC 6238, SHA-1, 6 digits, 30 s) - works with Google/Microsoft Authenticator, Authy, 1Password ---- */
const B32 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
function b32decode(s) {
  let bits = '', out = [];
  for (const ch of String(s || '').toUpperCase().replace(/[\s=-]/g, '')) { const v = B32.indexOf(ch); if (v < 0) return null; bits += v.toString(2).padStart(5, '0'); }
  for (let i = 0; i + 8 <= bits.length; i += 8) out.push(parseInt(bits.slice(i, i + 8), 2));
  return Buffer.from(out);
}
const totpKey = () => { const k = b32decode(process.env.ADMIN_TOTP_SECRET); return k && k.length >= 10 ? k : null; };
function hotp(key, counter, digits) {
  const c = Buffer.alloc(8); c.writeBigUInt64BE(BigInt(counter));
  const h = crypto.createHmac('sha1', key).update(c).digest();
  const o = h[h.length - 1] & 15;
  const n = ((h[o] & 0x7f) << 24) | (h[o + 1] << 16) | (h[o + 2] << 8) | h[o + 3];
  return String(n % Math.pow(10, digits || 6)).padStart(digits || 6, '0');
}
let lastTotpStep = 0; // a code works once only (blocks replay of a shoulder-surfed code)
// returns the matching time-step, or 0. It is only "used up" (commit) after the password was right too, so a typo in the password does not burn the code.
function totpMatch(code, now) {
  const key = totpKey(); if (!key) return -1; // 2-step not switched on
  code = String(code == null ? '' : code).replace(/\s/g, '');
  const step = Math.floor((now || Date.now()) / 30000);
  let hit = 0;
  for (const d of [0, -1, 1]) { const m = eq(hotp(key, step + d), code) && /^\d{6}$/.test(code) && step + d > lastTotpStep; if (m && !hit) hit = step + d; }
  return hit;
}
const totpCommit = st => { if (st > 0) lastTotpStep = Math.max(lastTotpStep, st); };
/* optional IP allow-list: anyone else sees a plain 404, as if the panel did not exist */
const allowedIp = req => { const l = String(process.env.ADMIN_ALLOW_IPS || '').split(',').map(s => s.trim()).filter(Boolean); return !l.length || l.includes(clientIp(req)); };

/* signed session cookie: base64url(payload).hmac - HttpOnly, SameSite=Strict, expires after SESSION_HOURS */
const sessionKey = () => sha256('az-admin-v1|' + (process.env.ADMIN_SECRET || '') + '|' + (process.env.ADMIN_PASSWORD || process.env.ADMIN_PASSWORD_HASH || BUILT_IN_HASH) + '|' + (process.env.GITHUB_TOKEN || '') + '|' + (process.env.AZ_VERCEL_TOKEN || '') + '|' + (process.env.ADMIN_TOTP_SECRET || ''));
const sign = p => crypto.createHmac('sha256', sessionKey()).update(p).digest('hex');
function makeToken() {
  const p = b64u(JSON.stringify({ exp: Date.now() + SESSION_HOURS * 3600e3, n: crypto.randomBytes(8).toString('hex') }));
  return p + '.' + sign(p);
}
function readCookie(req, name) {
  const m = String(req.headers.cookie || '').split(/;\s*/).find(c => c.startsWith(name + '='));
  return m ? m.slice(name.length + 1) : '';
}
function authed(req) {
  const t = readCookie(req, 'az_admin'); const i = t.lastIndexOf('.');
  if (i < 1) return false;
  const p = t.slice(0, i), mac = t.slice(i + 1);
  if (!/^[0-9a-f]{64}$/.test(mac) || !crypto.timingSafeEqual(Buffer.from(mac), Buffer.from(sign(p)))) return false;
  try { return JSON.parse(fromB64u(p).toString('utf8')).exp > Date.now(); } catch (e) { return false; }
}
const setCookie = (req, res, val, maxAge) => res.setHeader('Set-Cookie',
  'az_admin=' + val + '; Path=/api/; HttpOnly; SameSite=Strict; Max-Age=' + maxAge + (isHttps(req) ? '; Secure' : ''));

/* brute-force guard (per server instance) - 5 wrong passwords = 15 minute lock, plus a delay on every failure */
const FAILS = new Map();
function lockLeft(ip) { const f = FAILS.get(ip); return f && f.until > Date.now() ? Math.ceil((f.until - Date.now()) / 1000) : 0; }
const GLOBAL = { n: 0, since: 0, until: 0 }; // across ALL visitors: 25 failures in 15 min = everyone waits 10 min (stops IP-rotating guessers)
function globalLeft() { return GLOBAL.until > Date.now() ? Math.ceil((GLOBAL.until - Date.now()) / 1000) : 0; }
function noteFail(ip) {
  if (Date.now() - GLOBAL.since > 15 * 60e3) { GLOBAL.n = 0; GLOBAL.since = Date.now(); }
  if (++GLOBAL.n >= 25) GLOBAL.until = Date.now() + 10 * 60e3;
  const f = FAILS.get(ip) || { n: 0, until: 0 };
  if (f.until && f.until <= Date.now()) { f.n = 0; f.until = 0; }
  f.n++; if (f.n >= 5) f.until = Date.now() + 15 * 60e3;
  FAILS.set(ip, f);
  if (FAILS.size > 500) FAILS.clear();
}

/* ------------------------------------------------------------------ validation (the server is the final judge) */
function normPhone(raw) {
  const orig = String(raw == null ? '' : raw).trim();
  let t = orig.replace(/[\s().-]/g, '');
  if (t.startsWith('00')) t = '+' + t.slice(2); else if (t.startsWith('0')) t = '+44' + t.slice(1);
  if (t.startsWith('+440')) t = '+44' + t.slice(4); // +44 (0) 7380 ... written with the optional trunk zero
  if (!/^\+\d{8,15}$/.test(t)) return null;
  const typed = orig.startsWith('+') && /\s/.test(orig) && /^\+[\d ]+$/.test(orig.replace(/\s+/g, ' ')) && orig.replace(/\s+/g, '') === t;
  const shown = typed ? orig.replace(/\s+/g, ' ') : (t.startsWith('+44') && t.length === 13 ? '+44 ' + t.slice(3, 7) + ' ' + t.slice(7) : t);
  return { shown, digits: t };
}

function validate(input) {
  const errors = [];
  const inp = input && typeof input === 'object' ? input : {};
  const num = (v, label, lo, hi) => {
    const x = typeof v === 'number' ? v : parseFloat(String(v == null ? '' : v).replace(/[£,\s]/g, ''));
    if (!isFinite(x) || x < lo || x > hi) { errors.push(label + ' must be a number between ' + lo + ' and ' + hi); return null; }
    if (Math.abs(x * 100 - Math.round(x * 100)) > 1e-6) { errors.push(label + ' can have at most 2 decimal places'); return null; }
    return Math.round(x * 100) / 100;
  };
  const out = { updated: today() };
  const L = { intro: 'First 2 lessons', standard: 'Standard lesson', block5: 'Block of 5', block10: 'Block of 10', pass_plus: 'Pass Plus', motorway_refresher: 'Motorway & Refresher', eco: 'Eco Driving' };
  const A = { man: 'Manual', auto: 'Automatic' };
  out.prices = {};
  for (const a of Object.keys(A)) {
    out.prices[a] = {};
    for (const k of Object.keys(L)) out.prices[a][k] = num(((inp.prices || {})[a] || {})[k], A[a] + ' - ' + L[k], 1, 5000);
  }
  const F = { provisional: 'Provisional licence fee', theory: 'Theory test fee', practical_weekday: 'Practical test fee (weekday)', practical_evening: 'Practical test fee (evening/weekend)' };
  out.fees = {};
  for (const k of Object.keys(F)) out.fees[k] = num((inp.fees || {})[k], F[k], 1, 1000);
  const c = inp.contact || {};
  const ph = normPhone(c.phone);
  if (!ph) errors.push('Phone number is not valid. Use a UK number like 07380 323268 or +44 7380 323268');
  const em = String(c.email == null ? '' : c.email).trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em) || em.length > 120) errors.push('Email address is not valid');
  out.contact = { phone: ph ? ph.shown : '', email: em };
  const b = inp.banner || {};
  const clean = (v, n) => String(v == null ? '' : v).replace(/[\u0000-\u001F\u007F]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);
  const bt = clean(b.text, 160), bl = clean(b.link_text, 30), bu = clean(b.link_url, 300);
  const on = b.enabled === true || b.enabled === 'true';
  if (on && !bt) errors.push('Banner text is required when the banner is switched on');
  if (bu && !/^(https:\/\/|\/(?!\/)|tel:|mailto:)/.test(bu)) errors.push('Banner link must start with https://, / (a page on this site), tel: or mailto:');
  if (bu && !bl) errors.push('Add the button text for the banner link (or clear the link)');
  out.banner = { enabled: on, text: bt, link_text: bu ? bl : '', link_url: bu };
  return { ok: errors.length === 0, errors, content: out };
}

/* lenient read of a stored file: anything missing or odd falls back to the built-in default, so the form always loads */
/* older files had two lists called gl (Gloucester) and st (Stroud...): those were really the manual and the automatic prices */
function migrate(j) {
  const p = j && j.prices;
  if (!p || typeof p !== 'object' || (!p.gl && !p.st) || p.man || p.auto) return j;
  const au = (j.automatic && typeof j.automatic === 'object') ? j.automatic : {};
  const man = Object.assign({}, p.gl || {}), auto = Object.assign({}, p.st || {});
  if (j.intro_price != null) man.intro = j.intro_price;
  if (au.intro_price != null) auto.intro = au.intro_price;
  const o = Object.assign({}, j); delete o.intro_price; delete o.automatic; o.prices = { man, auto };
  return o;
}
function normaliseStored(raw) {
  let j = {}; try { j = JSON.parse(raw); } catch (e) { j = {}; }
  j = migrate(j);
  const merged = JSON.parse(JSON.stringify(DEFAULTS));
  const walk = (dst, src) => { for (const k of Object.keys(dst)) {
    if (src && src[k] !== undefined && src[k] !== null) {
      if (dst[k] && typeof dst[k] === 'object') walk(dst[k], src[k]); else dst[k] = src[k];
    } } };
  walk(merged, j);
  const v = validate(merged);
  return v.ok ? v.content : Object.assign(JSON.parse(JSON.stringify(DEFAULTS)), { _warn: v.errors });
}

function flat(o, p, acc) {
  acc = acc || {}; p = p || '';
  for (const k of Object.keys(o || {})) {
    if (k === 'updated' || k === '_warn') continue;
    const v = o[k];
    if (v && typeof v === 'object') flat(v, p + k + '.', acc); else acc[p + k] = v;
  }
  return acc;
}
function summary(before, after) {
  const a = flat(before), b = flat(after), ch = [];
  for (const k of Object.keys(b)) if (String(a[k]) !== String(b[k])) ch.push(k.replace(/^prices\./, '').replace(/\.intro$/, '.first2') + ' ' + (a[k] === '' ? '-' : a[k]) + '>' + (b[k] === '' ? '-' : b[k]));
  return ch.length ? ch.slice(0, 6).join(', ') + (ch.length > 6 ? ' +' + (ch.length - 6) + ' more' : '') : 'no value changes';
}

/* ------------------------------------------------------------------ storage: GitHub (live) or local files (dev-server) */
function ghConfig() {
  const token = process.env.GITHUB_TOKEN;
  const repo = process.env.GITHUB_REPO || (process.env.VERCEL_GIT_REPO_OWNER && process.env.VERCEL_GIT_REPO_SLUG ? process.env.VERCEL_GIT_REPO_OWNER + '/' + process.env.VERCEL_GIT_REPO_SLUG : '');
  const branch = process.env.GITHUB_BRANCH || process.env.VERCEL_GIT_COMMIT_REF || 'main';
  return token && repo ? { token, repo, branch } : null;
}
async function gh(cfg, method, url, body) {
  const r = await fetch(GH_API + url, {
    method, body: body ? JSON.stringify(body) : undefined,
    headers: { Authorization: 'Bearer ' + cfg.token, Accept: 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'az-driving-admin', 'Content-Type': 'application/json' }
  });
  let data = null; try { data = await r.json(); } catch (e) { /* empty body */ }
  return { status: r.status, data };
}

/* ---- direct publishing: settings live in a Vercel environment variable, a Deploy Hook rebuilds the site (no GitHub involved) ---- */
const VERCEL_API = 'https://api.vercel.com';
const CONTENT_KEY = 'AZ_CONTENT_JSON', HIST_KEY = 'AZ_CONTENT_HISTORY', HIST_MAX = 12;
const coded = (code, extra) => Object.assign(new Error(code), { code }, extra || {});
function vcConfig() {
  const token = process.env.AZ_VERCEL_TOKEN, hook = String(process.env.AZ_DEPLOY_HOOK || '').trim();
  const project = process.env.AZ_PROJECT_ID || process.env.VERCEL_PROJECT_ID, team = process.env.AZ_TEAM_ID || '';
  if (!token || !project || !/^https:\/\/api\.vercel\.com\/v1\/integrations\/deploy\//.test(hook)) return null;
  return { token, hook, project, team };
}
async function vc(cfg, method, pq, body) {
  const url = VERCEL_API + pq + (cfg.team ? (pq.includes('?') ? '&' : '?') + 'teamId=' + encodeURIComponent(cfg.team) : '');
  const r = await fetch(url, { method, body: body ? JSON.stringify(body) : undefined, headers: { Authorization: 'Bearer ' + cfg.token, 'Content-Type': 'application/json' } });
  let data = null; try { data = await r.json(); } catch (e) { /* empty body */ }
  return { status: r.status, data };
}
async function vcEnvs(cfg) { // returns { KEY: value } for production
  const r = await vc(cfg, 'GET', '/v9/projects/' + encodeURIComponent(cfg.project) + '/env?decrypt=true');
  if (r.status === 401 || r.status === 403) throw coded('vercel_auth');
  if (r.status !== 200 || !r.data) throw coded('vercel_read');
  const out = {};
  for (const e of (Array.isArray(r.data.envs) ? r.data.envs : [])) {
    if (e && typeof e.value === 'string' && (e.key === CONTENT_KEY || e.key === HIST_KEY) && (!e.target || [].concat(e.target).includes('production'))) out[e.key] = e.value;
  }
  return out;
}
async function vcSet(cfg, key, value) {
  const r = await vc(cfg, 'POST', '/v10/projects/' + encodeURIComponent(cfg.project) + '/env?upsert=true', { key, value, type: 'plain', target: ['production'] });
  if (r.status === 401 || r.status === 403) throw coded('vercel_auth');
  if (r.status !== 200 && r.status !== 201) throw coded('vercel_write');
}
async function vcDeploy(cfg) {
  let ok = false; try { const r = await fetch(cfg.hook, { method: 'POST' }); ok = r.ok; } catch (e) { ok = false; }
  if (!ok) throw coded('vercel_hook');
}
function parseHist(v) {
  try { const a = JSON.parse(v); return Array.isArray(a) ? a.filter(x => x && typeof x.id === 'string' && /^[0-9a-f]{7,40}$/.test(x.id) && x.c && typeof x.c === 'object') : []; } catch (e) { return []; }
}
const stripWarn = c => { const o = JSON.parse(JSON.stringify(c || {})); delete o._warn; return o; };

const mode = () => (vcConfig() ? 'vercel' : ghConfig() ? 'github' : (process.env.VERCEL ? 'readonly' : 'local'));

async function readDeployed(req) {
  const host = req.headers['x-forwarded-host'] || req.headers.host;
  try { const r = await fetch('https://' + host + '/' + FILE + '?t=' + Date.now(), { cache: 'no-store' }); if (r.ok) return { text: await r.text(), sha: null }; } catch (e) { /* fall through */ }
  return { text: '', sha: null };
}

async function readContent(req, ref) {
  const m = mode();
  if (m === 'github') {
    const cfg = ghConfig();
    const r = await gh(cfg, 'GET', '/repos/' + cfg.repo + '/contents/' + FILE + '?ref=' + encodeURIComponent(ref || cfg.branch));
    if (r.status === 404) return { text: '', sha: null };
    if (r.status === 401 || r.status === 403) throw Object.assign(new Error('github_auth'), { code: 'github_auth' });
    if (r.status !== 200 || !r.data || !r.data.content) throw Object.assign(new Error('github_' + r.status), { code: 'github_read' });
    return { text: Buffer.from(r.data.content, 'base64').toString('utf8'), sha: r.data.sha };
  }
  if (m === 'local') {
    try { return { text: fs.readFileSync(path.join(ROOT, FILE), 'utf8'), sha: null }; } catch (e) { return { text: '', sha: null }; }
  }
  if (m === 'vercel') {
    const t = (await vcEnvs(vcConfig()))[CONTENT_KEY];
    if (t && t.trim()) return { text: t.trim() + '\n', sha: null };
  }
  // read-only (or nothing saved from the panel yet): the deployed copy of content.json
  return readDeployed(req);
}

function runBuild() {
  return new Promise(resolve => {
    const tryRun = cmd => execFile(cmd, ['build.py'], { cwd: ROOT, timeout: 90000 }, (err, so, se) => {
      if (err && err.code === 'ENOENT' && cmd === 'python3') return tryRun('python');
      resolve({ ok: !err, log: String(so || '').trim().split('\n').pop() || '', error: err ? String(se || err.message).slice(-400) : '' });
    });
    tryRun('python3');
  });
}

async function writeContent(content, sha, before) {
  const text = JSON.stringify(content, null, 2) + '\n';
  const rev = revOf(text);
  const m = mode();
  if (m === 'github') {
    const cfg = ghConfig();
    const body = { message: 'Admin panel: ' + summary(before, content), content: Buffer.from(text, 'utf8').toString('base64'), branch: cfg.branch };
    if (sha) body.sha = sha;
    const r = await gh(cfg, 'PUT', '/repos/' + cfg.repo + '/contents/' + FILE, body);
    if (r.status === 409 || r.status === 422) throw Object.assign(new Error('conflict'), { code: 'conflict' });
    if (r.status === 401 || r.status === 403 || r.status === 404) throw Object.assign(new Error('github_auth'), { code: 'github_auth', status: r.status });
    if (r.status !== 200 && r.status !== 201) throw Object.assign(new Error('github_' + r.status), { code: 'github_write' });
    return { rev, sha: r.data && r.data.content ? r.data.content.sha : null, text };
  }
  if (m === 'vercel') {
    const cfg = vcConfig(), envs = await vcEnvs(cfg);
    let hist = parseHist(envs[HIST_KEY]);
    if (!hist.length && before) hist.push({ id: revOf('seed' + JSON.stringify(stripWarn(before))), d: new Date(Date.now() - 1000).toISOString(), m: 'Admin panel: starting version', c: stripWarn(before) });
    hist.unshift({ id: revOf(text + Date.now()), d: new Date().toISOString(), m: 'Admin panel: ' + summary(before, content), c: content });
    await vcSet(cfg, CONTENT_KEY, text);
    try { await vcSet(cfg, HIST_KEY, JSON.stringify(hist.slice(0, HIST_MAX))); } catch (e) { console.error('admin: history not saved:', e && e.message); }
    await vcDeploy(cfg);
    return { rev, sha: null, text };
  }
  if (m === 'local') {
    fs.writeFileSync(path.join(ROOT, FILE), text);
    const b = await runBuild();
    if (!b.ok) throw Object.assign(new Error('build_failed'), { code: 'build_failed', detail: b.error });
    return { rev, sha: null, text, built: b.log };
  }
  throw Object.assign(new Error('readonly'), { code: 'readonly' });
}

/* ------------------------------------------------------------------ request handling */
function parseBody(req) {
  const b = req.body;
  if (b && typeof b === 'object' && !Buffer.isBuffer(b)) return b;
  if (typeof b === 'string' || Buffer.isBuffer(b)) { try { return JSON.parse(b.toString()); } catch (e) { /* ignore */ } }
  return {};
}
const originOk = req => {
  const o = req.headers.origin; if (!o) return true;
  try { return new URL(o).host === (req.headers['x-forwarded-host'] || req.headers.host); } catch (e) { return false; }
};
const gitMsg = c => ({ github_auth: 'GitHub refused the token. Check GITHUB_TOKEN has Contents: Read and write access to this repository.', github_read: 'Could not read content.json from GitHub.', github_write: 'GitHub could not save the change. Please try again.', conflict: 'The prices were changed somewhere else (another device or tab) after you opened this page. Reload to get the latest values, then make your change again.', readonly: 'Saving is not connected yet. Add AZ_VERCEL_TOKEN and AZ_DEPLOY_HOOK in Vercel (see the setup box).', vercel_auth: 'Vercel refused the token. Check AZ_VERCEL_TOKEN is valid and can access this project (add AZ_TEAM_ID if the project is in a team).', vercel_read: 'Could not read the saved settings from Vercel. Check AZ_PROJECT_ID / AZ_TEAM_ID.', vercel_write: 'Vercel could not save the change. Please try again.', vercel_hook: 'Your change was saved, but the website rebuild could not be started. Check AZ_DEPLOY_HOOK, or press Redeploy in Vercel, then try again.', build_failed: 'The local rebuild failed.' }[c] || 'Something went wrong. Please try again.');

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex, nofollow');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  try {
    if (!allowedIp(req)) return res.status(404).json({ ok: false });
    if (req.method === 'GET') return res.status(200).json({ ok: true, authed: authed(req), totp: !!totpKey() });
    if (req.method !== 'POST') { res.setHeader('Allow', 'GET, POST'); return res.status(405).json({ ok: false, error: 'method_not_allowed' }); }
    if (!originOk(req)) return res.status(403).json({ ok: false, error: 'bad_origin' });
    const d = parseBody(req);

    if (d.action === 'login') {
      const ip = clientIp(req), left = Math.max(lockLeft(ip), globalLeft());
      if (left) return res.status(429).json({ ok: false, error: 'locked', retry: left });
      // password AND (if switched on) the 6-digit code are both checked every time, so a wrong answer never reveals which part failed
      const pwGood = passwordOk(d.password), step = totpMatch(d.code);
      if (pwGood && step) { totpCommit(step); FAILS.delete(ip); setCookie(req, res, makeToken(), SESSION_HOURS * 3600); return res.status(200).json({ ok: true }); }
      noteFail(ip); await sleep(700);
      const l2 = lockLeft(ip);
      return res.status(l2 ? 429 : 401).json({ ok: false, error: l2 ? 'locked' : 'bad_login', retry: l2 });
    }
    if (d.action === 'logout') { setCookie(req, res, '', 0); return res.status(200).json({ ok: true }); }
    if (!authed(req)) return res.status(401).json({ ok: false, error: 'auth' });

    if (d.action === 'load') {
      const cur = await readContent(req);
      const content = normaliseStored(cur.text);
      const gc = ghConfig();
      return res.status(200).json({ ok: true, mode: mode(), canSave: mode() !== 'readonly', repo: gc ? gc.repo : null, content, sha: cur.sha, rev: cur.text ? revOf(cur.text) : 'default', warn: content._warn || null });
    }
    if (d.action === 'save') {
      const v = validate(d.content);
      if (!v.ok) return res.status(400).json({ ok: false, error: 'invalid', errors: v.errors });
      const cur = await readContent(req);
      const before = normaliseStored(cur.text);
      const w = await writeContent(v.content, d.sha || cur.sha, before);
      return res.status(200).json({ ok: true, content: v.content, sha: w.sha, rev: w.rev, mode: mode(), built: w.built || null });
    }
    if (d.action === 'history' && mode() === 'vercel') {
      const items = parseHist((await vcEnvs(vcConfig()))[HIST_KEY]).map(h => ({ sha: h.id, short: h.id.slice(0, 7), date: h.d, message: String(h.m || '').slice(0, 160) }));
      return res.status(200).json({ ok: true, items });
    }
    if (d.action === 'history') {
      const cfg = ghConfig();
      if (!cfg) return res.status(200).json({ ok: true, items: [] });
      const r = await gh(cfg, 'GET', '/repos/' + cfg.repo + '/commits?path=' + FILE + '&sha=' + encodeURIComponent(cfg.branch) + '&per_page=15');
      const items = Array.isArray(r.data) ? r.data.map(c => ({ sha: c.sha, short: c.sha.slice(0, 7), date: c.commit.author.date, message: String(c.commit.message || '').split('\n')[0].slice(0, 160) })) : [];
      return res.status(200).json({ ok: true, items });
    }
    if (d.action === 'version') {
      if (!/^[0-9a-f]{7,40}$/.test(String(d.sha || ''))) return res.status(400).json({ ok: false, error: 'bad_ref' });
      if (mode() === 'vercel') {
        const h = parseHist((await vcEnvs(vcConfig()))[HIST_KEY]).find(x => x.id === d.sha);
        return h ? res.status(200).json({ ok: true, content: normaliseStored(JSON.stringify(h.c)) }) : res.status(404).json({ ok: false, error: 'bad_ref' });
      }
      const v = await readContent(req, d.sha);
      return res.status(200).json({ ok: true, content: normaliseStored(v.text) });
    }
    return res.status(400).json({ ok: false, error: 'unknown_action' });
  } catch (e) {
    console.error('admin:', e && e.message);
    const code = (e && e.code) || 'server';
    const status = code === 'conflict' ? 409 : code === 'readonly' ? 503 : 502;
    return res.status(code === 'server' ? 500 : status).json({ ok: false, error: code, message: gitMsg(code), detail: e && e.detail ? String(e.detail) : undefined });
  }
};
module.exports._test = { hotp, b32decode, totpMatch, validate, normaliseStored, normPhone, revOf, summary };

/* AZ Driving School - scroll story engine (no libraries).
   Desktop (>=1000px): each chapter is pinned with position:sticky and scroll progress drives the scene.
   Tablet/phone: nothing is pinned; each chapter animates as it passes through the screen.
   prefers-reduced-motion: every scene is shown in a calm, finished state with no movement. */
(function () {
  var D = document, W = window;
  var scenes = [].slice.call(D.querySelectorAll('.jsc'));
  if (!scenes.length) return;
  var RM = W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var MQ = W.matchMedia('(min-width: 1000px)');
  var desk = MQ.matches;
  var rail = D.querySelector('.jrail'), mob = D.querySelector('.jmob'), journey = D.querySelector('.journey');
  var stops = rail ? [].slice.call(rail.querySelectorAll('.jstop')) : [];
  var railCar = rail && rail.querySelector('.jcar');
  var NS = 'http://www.w3.org/2000/svg';

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function seg(p, a, b) { return clamp((p - a) / (b - a), 0, 1); }
  function eo(t) { return 1 - Math.pow(1 - t, 3); }
  function eio(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return [].slice.call((r || D).querySelectorAll(s)); }
  function tf(el, v) { if (el) el.setAttribute('transform', v); }
  function css(el, k, v) { if (el) el.style[k] = v; }

  /* ---------- per-scene viewBox: wide on desktop, cropped around the action on small screens */
  function setViewBoxes() {
    scenes.forEach(function (s) {
      var svg = $('svg.art', s); if (!svg) return;
      var m = (svg.getAttribute('data-m') || '0 0 1600 900').split(' ').map(Number);
      var vb;
      if (desk) vb = [0, 0, 1600, 900];
      else if (W.innerWidth >= 700) { // tablet: same height as the phone crop, 16:10 wide, kept inside the scene
        var w = Math.min(1600, m[3] * 1.6), cx = m[0] + m[2] / 2, x = clamp(cx - w / 2, 0, 1600 - w);
        vb = [x, m[1], w, m[3]];
      } else vb = m;
      svg.setAttribute('viewBox', vb.join(' '));
    });
  }

  /* ---------- scene 2 helpers: perspective road dashes */
  var s2 = scenes[1], dashG = s2 && $('.rdash', s2), dashes = [];
  if (dashG) for (var i = 0; i < 9; i++) { var r = D.createElementNS(NS, 'path'); r.setAttribute('fill', '#fff'); dashG.appendChild(r); dashes.push(r); }
  var trees2 = s2 ? $$('.ptree', s2) : [];

  /* ---------- scene 3 helpers: the route around the roundabout */
  var s3 = scenes[2], rpath = s3 && $('.rpath', s3), rlen = rpath ? rpath.getTotalLength() : 0;
  var myCar = s3 && $('.mycar', s3), oA = s3 && $('.oA', s3), oB = s3 && $('.oB', s3), rlabel = s3 && $('.rlabel', s3), rtext = rlabel && $('text', rlabel);
  var myInd = myCar ? $$('.il', myCar) : [];
  var GIVEWAY = 223; // path length where the car waits at the give-way line
  var PHASES = [[0, 'Check mirrors'], [.12, 'Left lane: ahead'], [.25, 'Give way'], [.45, 'Enter when safe'], [.7, 'Signal left'], [.86, 'Exit safely']];

  /* ---------- confetti */
  var conf = $('.jconf'), cctx = conf && conf.getContext('2d'), bits = [], confOn = false, burstDone = false;
  function burst() {
    if (!cctx || RM) return;
    var cw = conf.width = W.innerWidth * (W.devicePixelRatio > 1 ? 2 : 1), ch = conf.height = W.innerHeight * (W.devicePixelRatio > 1 ? 2 : 1);
    var cols = ['#e9b93a', '#c8960c', '#f6d77a', '#0b1f4d', '#2652b8', '#ffffff', '#2a9d5c'];
    var ox = desk ? cw * .32 : cw * .5, oy = desk ? ch * .45 : ch * .35;
    for (var k = 0; k < 170; k++) {
      var a = Math.random() * Math.PI * 2, v = (desk ? 9 : 6) + Math.random() * 12;
      bits.push({ x: ox, y: oy, vx: Math.cos(a) * v, vy: Math.sin(a) * v - 8, r: Math.random() * 6.28, vr: (Math.random() - .5) * .3,
        w: 6 + Math.random() * 8, h: 4 + Math.random() * 6, c: cols[k % cols.length], life: 1 });
    }
    confOn = true;
  }
  function drawConfetti() {
    if (!confOn) return;
    var cw = conf.width, ch = conf.height, s = W.devicePixelRatio > 1 ? 2 : 1;
    cctx.clearRect(0, 0, cw, ch);
    bits = bits.filter(function (b) { return b.life > 0 && b.y < ch + 40; });
    bits.forEach(function (b) {
      b.vy += .32 * s; b.vx *= .985; b.x += b.vx; b.y += b.vy; b.r += b.vr; b.life -= .006;
      cctx.save(); cctx.translate(b.x, b.y); cctx.rotate(b.r); cctx.globalAlpha = Math.min(1, b.life * 2); cctx.fillStyle = b.c;
      cctx.fillRect(-b.w / 2 * s, -b.h / 2 * s, b.w * s, b.h * s); cctx.restore();
    });
    if (!bits.length) { confOn = false; cctx.clearRect(0, 0, cw, ch); }
  }

  /* ---------- list helper: items before the current one are ticked, the current one is highlighted */
  function stepList(list, idx, doneAll) {
    if (!list) return;
    $$('li', list).forEach(function (li, j) {
      li.classList.toggle('done', doneAll || j < idx);
      li.classList.toggle('act', !doneAll && j === idx);
    });
  }

  /* ---------- the six scenes */
  var now = 0;
  var R = [
    function intro(p, s) {
      var car = $('.i-car', s), ins = $('.i-ins', s), bub = $('.i-bub', s);
      var cp = eio(seg(p, 0, .34)), x = -640 + cp * 720;
      var bob = (cp > 0 && cp < 1 && !RM) ? Math.sin(now / 70) * 1.6 : 0;
      tf(car, 'translate(' + x.toFixed(1) + ' ' + bob.toFixed(2) + ')');
      $$('.whl', car).forEach(function (w) { w.style.transform = 'rotate(' + (x * 1.55).toFixed(1) + 'deg)'; });
      var ip = eo(seg(p, .2, .48));
      tf(ins, 'translate(' + ((1 - ip) * 460).toFixed(1) + ' 0)'); css(ins, 'opacity', seg(p, .2, .32));
      var wave = $('.wave', s); if (wave) wave.style.transform = 'rotate(' + (p > .45 && !RM ? Math.sin(now / 260) * 9 : 0).toFixed(2) + 'deg)';
      var bp = seg(p, .44, .58); css(bub, 'opacity', bp); tf(bub, 'translate(0 ' + ((1 - eo(bp)) * 24).toFixed(1) + ')');
      var meet = $('.jmeet', s); if (meet) meet.classList.toggle('on', p > .46);
      var dash = $('.dash', s); if (dash) dash.style.strokeDashoffset = (-x * .9).toFixed(0);
      $$('.px', s).forEach(function (g) { tf(g, 'translate(' + (-p * 120 * +g.getAttribute('data-d')).toFixed(1) + ' 0)'); });
    },
    function basics(p, s) {
      var drive = p * 4.2;
      dashes.forEach(function (d, k) {
        var t = ((k / dashes.length) + drive) % 1, t2 = Math.pow(t, 2.1), y = 404 + 496 * t2, h = 4 + 70 * t2, w = 2 + 16 * t;
        d.setAttribute('d', 'M' + (700 - w) + ' ' + y + 'L' + (700 + w) + ' ' + y + 'L' + (700 + w * 1.08) + ' ' + (y + h) + 'L' + (700 - w * 1.08) + ' ' + (y + h) + 'Z');
        d.setAttribute('opacity', Math.min(1, t * 6).toFixed(2));
      });
      trees2.forEach(function (g, k) {
        var side = +g.getAttribute('data-s'), t = ((k / trees2.length) + drive * .7) % 1, t2 = t * t;
        var x = 700 + side * (90 + 980 * t2), y = 404 + 470 * t2, sc = .06 + 1.5 * t2;
        tf(g, 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') scale(' + sc.toFixed(3) + ')'); g.setAttribute('opacity', Math.min(1, t * 5).toFixed(2));
      });
      var kb = $('.kb', s); if (kb) tf(kb, 'translate(800 450) scale(' + (1.02 + .1 * p).toFixed(4) + ') translate(' + (-800 - p * 30).toFixed(1) + ' ' + (-450 + p * 10).toFixed(1) + ')');
      var wh = $('.wheel', s); if (wh) wh.style.transform = 'rotate(' + (Math.sin(p * 9) * 9).toFixed(2) + 'deg)';
      var mph = Math.round(eo(seg(p, .05, .45)) * 26), nd = $('.needle', s), sp = $('.spd', s);
      if (nd) nd.style.transform = 'rotate(' + (mph * 4.2) + 'deg)'; if (sp) sp.textContent = mph + ' mph';
      stepList($('.jlist', s), Math.min(3, Math.floor(p * 4.4)), p > .97);
    },
    function roundabout(p, s) {
      if (!rpath) return;
      var d;
      if (p < .3) d = eo(seg(p, 0, .3)) * GIVEWAY;
      else if (p < .45) d = GIVEWAY;
      else d = GIVEWAY + eio(seg(p, .45, 1)) * (rlen - GIVEWAY - 40);
      var a = rpath.getPointAtLength(d), b = rpath.getPointAtLength(Math.min(rlen, d + 3));
      var ang = Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI + 90;
      tf(myCar, 'translate(' + a.x.toFixed(1) + ' ' + a.y.toFixed(1) + ') rotate(' + ang.toFixed(1) + ')');
      var blink = p > .7 && p < .9 && (RM || Math.floor(now / 330) % 2 === 0);
      myInd.forEach(function (e) { e.classList.toggle('on', blink); });
      [[oA, 0], [oB, 180]].forEach(function (o) {
        var deg = 454 * p - 68 + o[1], rad = deg * Math.PI / 180, x = 516 + 185 * Math.cos(rad), y = 414 + 185 * Math.sin(rad);
        tf(o[0], 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + (deg + 180).toFixed(1) + ')');
      });
      var ph = 0; PHASES.forEach(function (q, k) { if (p >= q[0]) ph = k; });
      if (rtext && rtext.textContent !== PHASES[ph][1]) rtext.textContent = PHASES[ph][1];
      css(rlabel, 'opacity', seg(p, .02, .08) * (1 - seg(p, .96, 1)));
      var lx = a.x - 330 < 110 ? a.x + 82 : a.x - 330, ly = clamp(a.y - 26, 60, 800);
      tf(rlabel, 'translate(' + lx.toFixed(1) + ' ' + ly.toFixed(1) + ')');
      stepList($('.jlist', s), ph, p > .985);
    },
    function together(p, s) {
      var k = Math.min(5, Math.floor(p * 6.4));
      var kb = $('.kb', s); if (kb) tf(kb, 'translate(800 450) scale(' + (1.03 + .08 * p).toFixed(4) + ') translate(' + (-800 + p * 40).toFixed(1) + ' -450)');
      $$('.jsk', s).forEach(function (e, j) { e.classList.toggle('act', j === k); });
      var aims = desk ? [-24, -18, -12, -4, 2, 8] : [6, 10, 14, 18, 22, 26];
      var pt = $('.point', s); if (pt) pt.style.transform = 'rotate(' + aims[k] + 'deg)';
      var cab = $('.cab', s); if (cab && !RM) cab.style.transform = 'translateY(' + (Math.sin(now / 420) * 2).toFixed(2) + 'px)';
    },
    function test(p, s) {
      var pct = Math.round(eo(seg(p, .05, .78)) * 100), jr = $('.jr', s), pc = $('.jpct', s);
      if (jr) jr.style.strokeDashoffset = (314.2 * (1 - pct / 100)).toFixed(1); if (pc) pc.textContent = pct;
      var n = pct >= 100 ? 4 : Math.floor(pct / 25);
      stepList($('.jlist', s), n, pct >= 100);
      var st = $('.stamp', s), sp = seg(p, .8, .9);
      css(st, 'opacity', sp); var stin = $('.stamp-in', s); if (stin) tf(stin, 'scale(' + (1.35 - .35 * eo(sp)).toFixed(3) + ')');
      var car = $('.t-car', s); tf(car, 'translate(' + ((1 - eo(seg(p, 0, .3))) * -300).toFixed(1) + ' 0)');
      $$('.whl', car).forEach(function (w) { w.style.transform = 'rotate(' + ((1 - eo(seg(p, 0, .3))) * -460).toFixed(1) + 'deg)'; });
      css($('.t-lrn', s), 'opacity', seg(p, .08, .2)); css($('.t-exm', s), 'opacity', seg(p, .14, .26));
      $$('.px', s).forEach(function (g) { tf(g, 'translate(' + (-p * 100 * +g.getAttribute('data-d')).toFixed(1) + ' 0)'); });
    },
    function passed(p, s) {
      var rays = $('.rays', s); if (rays) rays.setAttribute('transform', 'rotate(' + (p * 50 + (RM ? 0 : now / 300)).toFixed(2) + ')');
      var cp = eo(seg(p, 0, .35)), car = $('.p-car', s);
      tf(car, 'translate(' + ((1 - cp) * 700).toFixed(1) + ' 0)');
      $$('.whl', car).forEach(function (w) { w.style.transform = 'rotate(' + ((1 - cp) * -900).toFixed(1) + 'deg)'; });
      var fl = $('.flag', s); if (fl) fl.style.transform = 'skewY(' + (RM ? 0 : Math.sin(now / 200) * 6).toFixed(2) + 'deg)';
      var lr = $('.p-lrn', s), jump = (p > .3 && !RM) ? Math.abs(Math.sin(now / 340)) * 16 : 0;
      tf(lr, 'translate(0 ' + ((1 - eo(seg(p, .1, .35))) * 120 - jump).toFixed(1) + ')'); css(lr, 'opacity', seg(p, .12, .3));
      if (p > (desk ? .3 : .62) && !burstDone) { burstDone = true; burst(); }
      if (p < .05) burstDone = false;
    }
  ];

  /* ---------- progress for each chapter */
  var intro0 = performance.now(), introDur = 2600, prog = scenes.map(function () { return 0; });
  function measure() {
    var vh = W.innerHeight;
    scenes.forEach(function (s, k) {
      var p;
      if (desk) { var r = s.getBoundingClientRect(); p = clamp(-r.top / Math.max(1, r.height - vh), 0, 1); }
      else { var a = $('.jart', s).getBoundingClientRect(); p = clamp((vh * .9 - a.top) / (vh * .78), 0, 1); }
      if (k === 0) { // the opening scene plays by itself on arrival, then scrolling takes over
        var t = RM ? 1 : clamp((performance.now() - intro0) / introDur, 0, 1);
        p = Math.max(p, (desk ? .6 : 1) * eo(t));
      }
      if (RM) p = [.62, .55, .62, .5, 1, .62][k];
      prog[k] = p;
    });
  }

  function cardFade(s, p, k) {
    var c = $('.jcard', s); if (!c) return;
    if (!desk || RM) { c.style.removeProperty('--co'); c.style.removeProperty('--cy'); return; }
    var i = k === 0 ? 1 : seg(p, 0, .07), o = k === scenes.length - 1 ? 0 : seg(p, .93, 1);
    c.style.setProperty('--co', (Math.min(i, 1 - o)).toFixed(3));
    c.style.setProperty('--cy', ((1 - i) * 40 - o * 40).toFixed(1) + 'px');
  }

  function railUpdate() {
    if (!journey) return;
    var r = journey.getBoundingClientRect(), vh = W.innerHeight;
    var jp = clamp(-r.top / Math.max(1, r.height - vh), 0, 1);
    if (rail) {
      rail.classList.toggle('on', desk && r.top < vh * .5 && r.bottom > vh * .5);
      rail.style.setProperty('--jp', jp.toFixed(4));
      if (railCar) railCar.style.setProperty('--jy', (jp * rail.clientHeight).toFixed(1) + 'px');
      var cur = 0; scenes.forEach(function (s, k) { var b = s.getBoundingClientRect(); if (b.top <= vh * .5) cur = k; });
      stops.forEach(function (a, k) { a.classList.toggle('cur', k === cur); a.classList.toggle('done', k < cur); });
    }
    if (mob) mob.style.setProperty('--jp', jp.toFixed(4));
  }

  var visible = scenes.map(function () { return true; });
  if ('IntersectionObserver' in W) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { visible[scenes.indexOf(e.target)] = e.isIntersecting; }); }, { rootMargin: '20% 0px' });
    scenes.forEach(function (s) { io.observe(s); });
  }

  function frame(t) {
    now = t || performance.now();
    measure();
    scenes.forEach(function (s, k) { if (visible[k]) { R[k](prog[k], s); cardFade(s, prog[k], k); } });
    railUpdate();
    drawConfetti();
    if (!RM) W.requestAnimationFrame(frame);
  }

  function onMQ() { desk = MQ.matches; setViewBoxes(); }
  if (MQ.addEventListener) MQ.addEventListener('change', onMQ); else if (MQ.addListener) MQ.addListener(onMQ);
  W.addEventListener('resize', function () { setViewBoxes(); }, { passive: true });
  setViewBoxes();
  if (RM) { frame(); W.addEventListener('scroll', railUpdate, { passive: true }); }
  else W.requestAnimationFrame(frame);
})();

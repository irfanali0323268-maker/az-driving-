/* Makes a private 2-step sign-in key for the admin panel.   Run:  node tools/make-2fa.js
   Then add the key to your phone's authenticator app and set ADMIN_TOTP_SECRET in Vercel (and in .env.local for local tests). */
const crypto = require('crypto');
const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567';
const bytes = crypto.randomBytes(20); let bits = '', secret = '';
for (const b of bytes) bits += b.toString(2).padStart(8, '0');
for (let i = 0; i < bits.length; i += 5) secret += A[parseInt(bits.slice(i, i + 5), 2)];
console.log('\nYour 2-step key (keep it private):\n\n   ' + secret.match(/.{4}/g).join(' ') + '\n');
console.log('1) On your phone open Google Authenticator (or Microsoft Authenticator / Authy) > Add > "Enter a setup key".');
console.log('   Account: AZ Driving admin    Key: the key above    Type: time-based');
console.log('2) In Vercel > Settings > Environment Variables add:   ADMIN_TOTP_SECRET = ' + secret);
console.log('3) Redeploy. The sign-in page will now ask for the 6-digit code.\n');
console.log('Or open this link on a phone that has the app:\notpauth://totp/AZ%20Driving%20admin?secret=' + secret + '&issuer=AZ%20Driving\n');

"""AZ Driving School - static site generator.
Edit the CONTENT section, then run:  python3 build.py
Pages are written as clean URLs: /about-us/index.html -> https://azdriving.co.uk/about-us/
"""
import os, re, json, html, shutil, glob
from urllib.parse import quote
from blog_data import POSTS, DATE as POST_DATE
import journey as JOURNEY

# ----------------------------------------------------------------- SITE SETTINGS
# content.json holds everything the owner can change from the admin panel (/admin/): prices, intro offer,
# phone, email, government fees and the announcement banner. Missing or invalid values fall back to DEFAULTS below,
# so a bad edit can never break the build.
import hashlib
DEFAULTS = {
    'updated': '2026-11-14',
    # Two price lists: manual and automatic (they apply in every area we cover). 'intro' is the First 2 Lessons offer.
    'prices': {
        'man':  {'intro': 60, 'standard': 40, 'block5': 190, 'block10': 370, 'pass_plus': 250, 'motorway_refresher': 85, 'eco': 90},
        'auto': {'intro': 80, 'standard': 45, 'block5': 215, 'block10': 395, 'pass_plus': 250, 'motorway_refresher': 90, 'eco': 90},
    },
    'contact': {'phone': '+44 7380 323268', 'email': 'info@azdriving.co.uk'},
    'fees': {'provisional': 34, 'theory': 23, 'practical_weekday': 62, 'practical_evening': 75},
    'banner': {'enabled': False, 'text': '', 'link_text': '', 'link_url': ''},
}
# Direct publishing: when the admin panel saves, the content is stored in the Vercel environment variable AZ_CONTENT_JSON and a rebuild is triggered.
# If that variable exists it wins over content.json (and content.json is rewritten from it, so /content.json on the live site matches).
_RAW = b''
_ENV = os.environ.get('AZ_CONTENT_JSON', '').strip()
if _ENV:
    try:
        if not isinstance(json.loads(_ENV), dict): raise ValueError('must be a JSON object')
        _RAW = (_ENV + '\n').encode('utf-8')
        open('content.json', 'wb').write(_RAW)
        print('content: using the settings saved in the admin panel (AZ_CONTENT_JSON)')
    except Exception as _e:
        print('WARNING: AZ_CONTENT_JSON is not valid (%s). Using content.json instead.' % _e); _RAW = b''
if not _RAW:
    _RAW = open('content.json', 'rb').read() if os.path.exists('content.json') else b''
CONTENT_REV = hashlib.sha1(_RAW).hexdigest()[:12] if _RAW else 'default'
try:
    _C = json.loads(_RAW.decode('utf-8')) if _RAW else {}
    if not isinstance(_C, dict): raise ValueError('content.json must be an object')
except Exception as _e:
    print('WARNING: content.json could not be read (%s). Using built-in defaults.' % _e); _C = {}

def _num(v, d, where, lo=0.01, hi=9999):
    try:
        if isinstance(v, bool): raise ValueError
        x = round(float(v), 2)
        if lo <= x <= hi: return int(x) if x == int(x) else x
    except (TypeError, ValueError): pass
    print('WARNING: content.json %s = %r is not a valid number, using %s' % (where, v, d)); return d

def norm_phone(raw):
    """'07380 323268' / '+44 7380 323268' / '00447380323268' -> ('+44 7380 323268', '+447380323268') or None (same rules as api/admin.js)"""
    orig = str(raw if raw is not None else '').strip()
    t = re.sub(r'[\s().-]', '', orig)
    if t.startswith('00'): t = '+' + t[2:]
    elif t.startswith('0'): t = '+44' + t[1:]
    if t.startswith('+440'): t = '+44' + t[4:]  # +44 (0) 7380 ... written with the optional trunk zero
    if not re.fullmatch(r'\+\d{8,15}', t): return None
    spaced = re.sub(r'\s+', ' ', orig)
    typed = orig.startswith('+') and re.search(r'\s', orig) and re.fullmatch(r'\+[\d ]+', spaced) and spaced.replace(' ', '') == t
    shown = spaced if typed else ('+44 %s %s' % (t[3:7], t[7:]) if t.startswith('+44') and len(t) == 13 else t)
    return shown, t

def _section(name): return _C.get(name) if isinstance(_C.get(name), dict) else {}
def _migrate(c):
    # Older content.json files had two lists called gl (Gloucester) and st (Stroud...): those were really the manual and the automatic prices.
    p = c.get('prices') if isinstance(c.get('prices'), dict) else {}
    if ('gl' in p or 'st' in p) and 'man' not in p and 'auto' not in p:
        au = c.get('automatic') if isinstance(c.get('automatic'), dict) else {}
        man = dict(p.get('gl') if isinstance(p.get('gl'), dict) else {}); aut = dict(p.get('st') if isinstance(p.get('st'), dict) else {})
        if 'intro_price' in c: man['intro'] = c['intro_price']
        if 'intro_price' in au: aut['intro'] = au['intro_price']
        c = dict(c); c['prices'] = {'man': man, 'auto': aut}
    return c
_C = _migrate(_C)
CT = {'updated': DEFAULTS['updated'], 'banner': dict(DEFAULTS['banner'])}
CT['prices'] = {a: {k: _num(_section('prices').get(a, {}).get(k, d) if isinstance(_section('prices').get(a), dict) else d, d, 'prices.%s.%s' % (a, k)) for k, d in v.items()} for a, v in DEFAULTS['prices'].items()}
CT['fees'] = {k: _num(_section('fees').get(k, d), d, 'fees.' + k, lo=0) for k, d in DEFAULTS['fees'].items()}
_ph = norm_phone(_section('contact').get('phone')) or norm_phone(DEFAULTS['contact']['phone'])
_em = str(_section('contact').get('email') or '').strip()
CT['contact'] = {'phone': _ph, 'email': _em if re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', _em) else DEFAULTS['contact']['email']}
if re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(_C.get('updated', ''))) and str(_C['updated']) > DEFAULTS['updated']: CT['updated'] = str(_C['updated'])
_b = _section('banner'); _bt = str(_b.get('text') or '').strip()[:160]; _bl = str(_b.get('link_url') or '').strip()
CT['banner'] = {'enabled': bool(_b.get('enabled')) and bool(_bt), 'text': _bt, 'link_text': str(_b.get('link_text') or '').strip()[:30],
                'link_url': _bl if re.match(r'^(https://|/(?!/)|tel:|mailto:)', _bl) else ''}

def money(x):
    x = round(float(x), 2); return str(int(x)) if x == int(x) else '%.2f' % x
def money_c(x):
    x = round(float(x), 2); return '{:,}'.format(int(x)) if x == int(x) else '{:,.2f}'.format(x)
_F = CT['fees']; _M = CT['prices']['man']; _A = CT['prices']['auto']
_lo, _hi = min(_M['standard'], _A['standard']), max(_M['standard'], _A['standard'])
def pair(m, a):  # "£40" when manual and automatic cost the same, otherwise "£40 manual and £45 automatic"
    return '£' + money(m) if round(float(m), 2) == round(float(a), 2) else '£%s manual and £%s automatic' % (money(m), money(a))
# [[tokens]] used in the page text below and in blog_data.py are replaced by these values when files are written
TOK = {'intro': money(_M['intro']), 'intro_hr': money(_M['intro'] / 2), 'intro_a': money(_A['intro']), 'intro_a_hr': money(_A['intro'] / 2),
       'intro_p': pair(_M['intro'], _A['intro']), 'std_m': money(_M['standard']), 'std_a': money(_A['standard']), 'std_p': pair(_M['standard'], _A['standard']),
       'b5_m': money(_M['block5']), 'b5_a': money(_A['block5']), 'b10_m': money(_M['block10']), 'b10_a': money(_A['block10']),
       'from': money(_lo), 'range': ('£%s-£%s' % (money(_lo), money(_hi))) if _lo != _hi else '£' + money(_lo),
       'fee_prov': money(_F['provisional']), 'fee_theory': money(_F['theory']), 'fee_wd': money(_F['practical_weekday']), 'fee_ev': money(_F['practical_evening']),
       'fee_total': money(_F['provisional'] + _F['theory'] + _F['practical_weekday']), 'ex30': money_c(30 * _M['standard'])}
import datetime as _dt
TOK['year'] = str(_dt.date.today().year)  # titles say the current year; updates on each deploy
_TOKRE = re.compile(r'\[\[(' + '|'.join(TOK) + r')\]\]')
def fill(t):
    t = _TOKRE.sub(lambda m: TOK[m.group(1)], t)
    left = re.search(r'\[\[[a-z][a-z0-9_]*\]\]', t)
    if left: raise SystemExit('Unknown token ' + left.group(0) + ' in page text. Known tokens: ' + ', '.join(sorted(TOK)))
    return t

BASE = 'https://azdriving.co.uk'
ADMIN_DIR = 'az-ctrl-4628181c2515'  # secret address of the admin panel (never linked, never in robots.txt or the sitemap)
PHONE, PHONE_D = CT['contact']['phone']
EMAIL = CT['contact']['email']
WA_DIGITS = PHONE_D.lstrip('+')
TODAY = CT['updated']
TODAY_H = '%d %s %s' % (int(TODAY[8:10]), ['January','February','March','April','May','June','July','August','September','October','November','December'][int(TODAY[5:7]) - 1], TODAY[:4])
AREAS = ['Gloucester', 'Stroud', 'Tewkesbury', 'Cheltenham']
ADDR = 'Diamond Jubilee Close, Gloucester, GL1\u00a04LR'
WA = 'https://wa.me/' + WA_DIGITS
WA_ICON = '<svg viewBox="0 0 24 24" width="28" height="28" fill="currentColor" aria-hidden="true"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.12-.27-.2-.57-.35m-5.42 7.4h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.17-3.48-8.41z"/></svg>'
FOOT_Q = [('How much are lessons?', 'Hi AZ Driving School, how much are your driving lessons?'), ('Manual or automatic?', 'Hi, do you offer both manual and automatic lessons?'),
          ('Which areas do you cover?', 'Hi, which areas do you cover for driving lessons?'), ('Do you teach beginners?', 'Hi, do you teach complete beginners?'), ('How do I book?', 'Hi, how do I book my first lesson?')]
MAPS = 'https://www.google.com/maps/search/?api=1&query=Diamond+Jubilee+Close+Gloucester+GL1+4LR'
import hashlib as _hl
SALT = b'r2'  # bump this to force new asset URLs everywhere (e.g. after a bad deploy cached 404s)
V = _hl.md5(open('style.css','rb').read() + open('app.js','rb').read() + SALT).hexdigest()[:8]  # auto cache-bust: changes whenever style.css/app.js change

esc = html.escape
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

# ----------------------------------------------------------------- CONTENT
NAV = [('about-us', 'About Us'), ('driving-courses', 'Courses'), ('pricing', 'Pricing'), ('driving-theory-test', 'Theory Test'),
       ('videos', 'Videos'), ('blog', 'Blog'), ('faqs', 'FAQs'), ('contact', 'Contact')]
EXTRA = [('your-driving-journey', 'Your Driving Journey'), ('success-stories', 'Success Stories'), ('best-driving-school-gloucester', 'Best Driving School'), ('privacy-policy', 'Privacy Policy')]
NAMES = dict(NAV); NAMES.update(EXTRA); NAMES['index'] = 'Home'
NAMES.update({'driving-lessons-stroud': 'Driving Lessons in Stroud', 'driving-lessons-tewkesbury': 'Driving Lessons in Tewkesbury', 'driving-lessons-cheltenham': 'Driving Lessons in Cheltenham'})
AREA_PAGE = {'Stroud': 'driving-lessons-stroud', 'Tewkesbury': 'driving-lessons-tewkesbury', 'Cheltenham': 'driving-lessons-cheltenham'}   # Gloucester is covered by the courses/pricing pages
AREA_KEYS = set(AREA_PAGE.values())
PROMO = '/assets/video/az-driving-school-promo.mp4'
PROMO_WEBM = '/assets/video/az-driving-school-promo.webm'
PROMO_POSTER = '/assets/video/az-driving-school-promo-poster.webp'

COURSES = [
 ('Manual Driving Lessons', 'Learn in a manual car and earn a full licence that lets you drive both manual and automatic cars.', 'Learners wanting maximum flexibility.'),
 ('Automatic Driving Lessons', 'Focus on the road without gear changes. A relaxed, confidence-building way to learn.', 'Nervous learners or anyone wanting simplicity.'),
 ('Beginner Driving Lessons', 'Start from lesson one at your own pace, with clear explanations and plenty of practice.', 'Anyone who has never driven.'),
 ('Intensive Driving Lessons', 'Concentrated learning when time is short. Ask about availability and durations.', 'Learners with a deadline.'),
 ('Refresher Driving Lessons', 'Rebuild confidence after a break with lessons that start where you are today.', 'Licence holders who have not driven recently.'),
 ('Pass Plus', 'Extra training after you pass to build experience in a wider range of conditions.', 'Newly qualified drivers.'),
 ('Motorway Driving Lessons', 'Learn to join, lane-change and exit motorways calmly and safely.', 'Learners and new drivers.'),
 ('Eco Driving Lessons', 'Drive smoothly and efficiently to use less fuel and reduce wear.', 'Any driver.'),
]
COURSE_ALT = ['Driver’s hands on a steering wheel on an open road', 'Automatic gear selector inside a car',
 'Red L plate on top of a learner car', 'Open road at sunset', 'Car driving along a coastal road at sunset',
 'Graduation cap with gold tassel', 'Cars driving on a motorway', 'Small white car beside a young green plant']

def _items(p):
    return [('First 2 Lessons', p['intro'], '2 Hours'), ('Standard Lesson', p['standard'], '1 Hour'), ('Block of 5 Lessons', p['block5'], '5 Hours'),
            ('Block of 10 Lessons', p['block10'], '10 Hours'), ('Pass Plus', p['pass_plus'], 'Approximately 5 Hours'),
            ('Motorway & Refresher', p['motorway_refresher'], '2 Hours'), ('Eco Driving', p['eco'], '2 Hours')]
PRICES = {  # the two price lists (they apply in every area we cover)
 'man': ('Manual', _M['standard'], _items(_M)),
 'auto': ('Automatic', _A['standard'], _items(_A)),
}

FAQ = [
 ('General Driving Lessons', [
  ('Where do you teach?', 'We teach in Gloucester, Stroud, Tewkesbury and Cheltenham.'),
  ('Does AZ Driving School cover Cheltenham and Stroud?', 'Yes. We offer lessons in Gloucester, Stroud, Tewkesbury and Cheltenham.'),
  ('How many lessons will I need?', 'It varies for each learner. Your instructor will assess your progress and advise honestly.'),
  ('Do you teach complete beginners?', 'Yes. Our beginner lessons start from lesson one, at your own pace.'),
  ('How old do I need to be to start driving lessons?', 'You can apply for a provisional licence from 15 years and 9 months, and start driving a car on public roads from your 17th birthday.'),
  ('What do I need to bring to my first lesson?', 'Bring your provisional driving licence and your glasses or contact lenses if you need them to drive. Wear comfortable, flat shoes.'),
  ('I have not driven for a while. Can you help?', 'Yes. Refresher lessons are designed to rebuild your confidence after a break.')]),
 ('Manual & Automatic Lessons', [
  ('Do you offer both manual and automatic lessons?', 'Yes, manual and automatic lessons are available.'),
  ('Do automatic lessons cost more than manual?', 'Automatic lessons are priced separately from manual. A standard one-hour lesson is [[std_p]], and your first two lessons (2 hours) are [[intro_p]]. The pricing page shows every manual and automatic rate side by side.'),
  ('Should I learn in a manual or an automatic car?', 'An automatic car has fewer controls, so you can concentrate on the road. A manual licence lets you drive both types of car. Your instructor can talk through which suits you best.')]),
 ('Pricing & Payments', [
  ('How much does a lesson cost?', 'A standard one-hour lesson is [[std_p]]. The same prices apply in Gloucester, Stroud, Tewkesbury and Cheltenham. Please confirm availability and pricing before booking.'),
  ('How much do driving lessons cost in Gloucester?', 'A standard one-hour lesson is [[std_p]] and your first two lessons (2 hours) are [[intro_p]]. A block of 5 lessons is £[[b5_m]] manual or £[[b5_a]] automatic, and a block of 10 is £[[b10_m]] manual or £[[b10_a]] automatic.'),
  ('How much does it cost to get a driving licence in total?', 'The official fees are £[[fee_prov]] for a provisional licence, £[[fee_theory]] for the theory test and £[[fee_wd]] for a weekday practical test (£[[fee_ev]] evenings, weekends and bank holidays). That is £[[fee_total]] in fees, plus your lessons.'),
  ('Do you offer block bookings?', 'Yes. A block of 5 lessons is £[[b5_m]] manual or £[[b5_a]] automatic, and a block of 10 lessons is £[[b10_m]] manual or £[[b10_a]] automatic. The same prices apply in every area we cover.')]),
 ('Booking & Scheduling', [
  ('How do I book?', f'Call or WhatsApp {PHONE}, email {EMAIL} or use the contact form.'),
  ('Where can I book driving lessons in Gloucester?', f'Use our contact page, or call or WhatsApp {PHONE}.')]),
 ('Courses & Extra Training', [
  ('Do you offer Pass Plus and motorway lessons?', 'Yes. Pass Plus, motorway, refresher and eco driving lessons are all available. See our pricing page for current rates.'),
  ('Can I take intensive lessons?', 'Intensive lessons are available for learners with a deadline. Please ask about availability.')]),
 ('Driving Theory Tests', [
  ('What is in the car theory test?', '50 multiple-choice questions in 57 minutes (pass mark 43), then hazard perception: 14 clips (pass mark 44 out of 75).'),
  ('How long is a theory test pass valid?', 'Your theory test certificate lasts 2 years. You need to pass your practical test within that time, or take the theory test again.'),
  ('How can I prepare for my UK driving theory test?', 'Study the Highway Code, practise multiple-choice and hazard perception questions, then book through GOV.UK. Our theory test page has a practice quiz.')]),
 ('Practical Driving Tests', [
  ('How do I book a practical test?', 'Practical tests are booked through GOV.UK. Your instructor can advise when you are ready.'),
  ('How long is the practical driving test?', 'About 40 minutes. It includes an eyesight check, show me tell me questions, around 20 minutes of independent driving and usually one manoeuvre.'),
  ('How many minors can I get and still pass?', 'You pass with up to 15 driving faults (minors) and no serious or dangerous faults.'),
  ('What happens if I fail my driving test?', 'You can book another test straight away, but the date must be at least 10 working days later. Use your examiner feedback to focus your next lessons.')]),
 ('Driving Instructor Training', [
  ('Do you train instructors?', f'For information about instructor training, please call {PHONE} or email {EMAIL}.')]),
]

GALLERY_ALT = {
 1: 'Learner holding a document beside a red lesson car, door open', 2: 'Learner holding a document in front of a grey lesson car',
 3: 'Learner in a maroon t-shirt holding a document beside a grey car with an L plate', 4: 'Learner standing in a parking bay behind a blue car with an L plate',
 5: 'Learner holding a document beside a white hybrid lesson car', 6: 'Learner holding a document behind a white car on a sunny day',
 7: 'Learner holding a document beside a grey lesson car', 8: 'Learner holding a document beside a black car with an L plate',
 9: 'Learner in a blue t-shirt holding a document beside a white lesson car', 10: 'Learner holding a document beside a grey lesson car',
 11: 'Learner in a light blue t-shirt holding a document beside a white car with an L plate', 12: 'Learner holding a document in front of a grey car with an L plate',
 13: 'Learner in a teal t-shirt holding a document beside a white lesson car', 14: 'Learner in a maroon t-shirt holding a document beside a white hybrid car',
 15: 'Learner holding a document in front of a black lesson car', 16: 'Learner holding a document beside a black car with an L plate',
 17: 'Learner standing beside a black lesson car on a residential street', 18: 'Learner standing beside a black lesson car in a parking bay',
 19: 'Learner holding a document beside a grey lesson car', 20: 'Learner in a white t-shirt holding a document behind a silver lesson car', 21: 'Learner in a light blue shirt holding a document beside a silver lesson car', 22: 'Learner in sunglasses holding a document beside a silver lesson car with the door open', 23: 'Learner in a grey t-shirt holding a document beside a silver lesson car', 24: 'Learner in a white t-shirt holding a document beside a silver lesson car with an L plate', 25: 'Learner in a red top holding a document beside a silver lesson car with an L plate', 26: 'Learner in a grey hoodie holding a document beside a silver lesson car', 27: 'Learner in a black hoodie holding a document beside a lesson car with an L plate',
 28: 'Learner in a dark top holding a document behind a silver lesson car in a car park',
 29: 'Learner in dark clothes holding a document in front of a grey hybrid lesson car with an L plate',
 30: 'Learner in a cream knitted jumper celebrating with a certificate beside a silver car, with a Just Passed sticker',
 31: 'Learner holding a document in front of a black lesson car on a residential street',
 32: 'Learner in a green jacket holding a document behind a black car with an L plate',
 33: 'Learner in a green jumper holding a document in front of a black lesson car on a town street',
 34: 'Learner in a navy hoodie and blue cap holding a certificate beside a grey car with the boot open'
}
GALLERY_DIM = {n: ((640, 853) if n not in (5, 13, 8, 9, 12) else ((640, 640) if n in (5, 13) else (484, 860))) for n in GALLERY_ALT}

PAGES = {  # key: (title, meta description)
 'index': ('Driving Lessons Gloucester from £[[from]]/hr | AZ Driving School', "Patient, friendly instructors for manual & automatic lessons in Gloucester, Stroud, Tewkesbury & Cheltenham. 15+ years' experience. Book your first lesson."),
 'about-us': ('About AZ Driving School | 15+ Years Teaching in Gloucester', 'Meet AZ Driving School: 15+ years helping Gloucester learners with patient, safety-first lessons in manual and automatic cars, tailored to how you learn.'),
 'driving-courses': ('Driving Courses Gloucester | Beginner, Intensive & Pass Plus', 'Beginner, intensive, refresher, motorway, Pass Plus & eco lessons in manual or automatic cars around Gloucester. Find the course that fits you and book today.'),
 'driving-theory-test': ('Free Theory Test Practice Quiz ([[year]]) | AZ Driving School', 'Try our free UK car theory test practice quiz, then learn the 50-question format, pass marks, hazard perception tips and how to book safely on GOV.UK.'),
 'success-stories': ('Learner Success Stories | AZ Driving School Gloucester', 'Real AZ Driving School learners from Gloucester, Stroud, Tewkesbury and Cheltenham. See their photos and start your own driving journey with us today.'),
 'pricing': ('Driving Lesson Prices Gloucester [[year]] | From £[[from]] an Hour', '[[year]] driving lesson prices in Gloucester: manual £[[std_m]]/hr, automatic £[[std_a]]/hr, first 2 hours from £[[intro]], plus block booking discounts. See every price.'),
 'videos': ('Driving School Videos | AZ Driving School Gloucester', 'Watch AZ Driving School in 30 seconds: friendly instructors, manual and automatic lessons and instructor training in Gloucester, Stroud and Cheltenham.'),
 'best-driving-school-gloucester': ('Best Driving School in Gloucester? [[year]] Guide to Choosing', 'How to choose the best driving school in Gloucester in 2026: what to compare, questions to ask, and how AZ Driving School measures up on prices and areas.'),
 'privacy-policy': ('Privacy Policy | AZ Driving School', 'How AZ Driving School collects, uses and protects your personal information when you use our website, enquiry form, phone or WhatsApp.'),
 'blog': ('Learner Driver Tips & Test Guides ([[year]]) | AZ Driving School', 'Practical advice from AZ Driving School in Gloucester: how many lessons you need, theory and practical test tips, costs, manual vs automatic and more.'),
 'faqs': ('Driving Lessons FAQs Gloucester: Prices, Tests & Booking', 'Quick answers on driving lessons in Gloucester: prices, booking, manual vs automatic, theory and practical tests, and the areas we cover. Ask us anything.'),
 'contact': ('Book Driving Lessons Gloucester | Call, WhatsApp or Email', f'Book driving lessons in Gloucester, Stroud, Tewkesbury or Cheltenham. Call or WhatsApp {PHONE}, email or send an enquiry. Start learning this week.'),
 'your-driving-journey': ('Your Journey to Becoming a Confident Driver | AZ Driving School', 'Scroll through the learner journey with AZ Driving School: first lessons, roundabouts, learning with your instructor, test day and passing. Book your first lesson.'),
 'driving-lessons-stroud': ('Driving Lessons Stroud from £[[from]]/hr | AZ Driving School', 'Manual & automatic driving lessons in Stroud from £[[from]]/hr with patient local instructors. First 2 hours from £[[intro]]. Book your first lesson today.'),
 'driving-lessons-tewkesbury': ('Driving Lessons Tewkesbury from £[[from]]/hr | AZ Driving School', 'Manual & automatic driving lessons in Tewkesbury from £[[from]]/hr with patient local instructors. First 2 hours from £[[intro]]. Book your first lesson today.'),
 'driving-lessons-cheltenham': ('Driving Lessons Cheltenham from £[[from]]/hr | AZ Driving School', 'Manual & automatic driving lessons in Cheltenham from £[[from]]/hr with patient local instructors. First 2 hours from £[[intro]]. Book your first lesson today.'),
}
PAGE_IMAGES = {'blog': [p['img'] for p in POSTS], 'videos': [PROMO_POSTER],
 'index': [f'/assets/gallery/photo-{i}.webp' for i in list(range(28, 35)) + list(range(1, 9)) + [20, 21, 22, 23]],
 'about-us': [f'/assets/gallery/photo-{i}.webp' for i in (2, 5, 9)],
 'driving-courses': [f'/assets/courses/course-{i}.webp' for i in range(1, 9)],
 'success-stories': [f'/assets/gallery/photo-{i}.webp' for i in list(range(28, 35)) + list(range(1, 28))]}
RELATED = {
 'blog': [('driving-courses', 'Driving lessons in Gloucester'), ('pricing', 'Driving lesson prices'), ('contact', 'Book your first lesson')],
 'videos': [('driving-courses', 'Driving lessons in Gloucester'), ('pricing', 'Driving lesson prices'), ('best-driving-school-gloucester', 'How to choose a driving school'), ('contact', 'Book your first lesson')],
 'best-driving-school-gloucester': [('driving-courses', 'Driving courses'), ('pricing', 'Driving lesson prices'), ('videos', 'Watch our video'), ('success-stories', 'Learner success stories'), ('contact', 'Book your first lesson')],
 'about-us': [('videos', 'Watch AZ Driving School in action'), ('driving-courses', 'Explore our driving lessons in Gloucester'), ('pricing', 'See driving lesson prices'), ('contact', 'Contact AZ Driving School')],
 'driving-courses': [('blog', 'Driving lesson tips and guides'), ('pricing', 'Driving lesson prices in Gloucester'), ('driving-theory-test', 'Driving theory test preparation'), ('contact', 'Book driving lessons in Gloucester')],
 'pricing': [('blog', 'How much does it cost to learn to drive?'), ('driving-courses', 'Compare manual and automatic driving lessons'), ('faqs', 'Driving lesson FAQs'), ('contact', 'Book your first lesson')],
 'driving-theory-test': [('blog', 'Theory test tips: how to pass first time'), ('faqs', 'Driving test questions answered'), ('driving-courses', 'Driving lessons in Gloucester'), ('contact', 'Book a lesson')],
 'success-stories': [('driving-courses', 'Driving courses we offer'), ('pricing', 'Driving lesson prices'), ('contact', 'Book a lesson')],
 'faqs': [('blog', 'Driving lesson tips and guides'), ('driving-theory-test', 'Theory test preparation'), ('pricing', 'Lesson prices'), ('contact', 'Contact AZ Driving School')],
 'contact': [('driving-courses', 'Driving courses'), ('pricing', 'Driving lesson prices'), ('faqs', 'Driving lesson FAQs')]}

for _a, _k in AREA_PAGE.items():
    RELATED[_k] = [('pricing', 'Driving lesson prices'), ('driving-courses', 'Driving courses'), ('success-stories', 'Learner success stories'), ('contact', 'Contact AZ Driving School')]
UPDATED = {'pricing', 'faqs', 'driving-theory-test', 'best-driving-school-gloucester', 'privacy-policy'}

# ----------------------------------------------------------------- HELPERS
def U(k): return BASE + ('/' if k == 'index' else f'/{k}/')
def L(k): return '/' if k == 'index' else f'/{k}/'

def hero_cta(label='Book Your First Lesson', href='/contact/'):
    return f'<a class="btn p" href="{href}">{label}</a>'

def CTA(t='Your Driving Journey Starts Here.', s='Call, WhatsApp or send an enquiry and we will help you choose the right lessons.'):
    return (f'<section class="w rv"><div class="gl cta"><span class="eyebrow">Get started</span><h2>{t}</h2><p>{s}</p>'
            f'<div class="row c"><a class="btn p gold" href="/contact/">Book Your First Lesson</a><a class="btn" href="tel:{PHONE_D}">Call {PHONE}</a></div></div></section>')

def crumbs(name, k):
    return (f'<nav class="cr w" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">{name}</li></ol></nav>')

def head(eyebrow, h1, sub, k):
    return crumbs(NAMES[k], k) + f'<header class="w ph"><span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{sub}</p></header>'

def sec_head(eyebrow, h2, sub=''):
    return f'<div class="sh rv"><span class="eyebrow">{eyebrow}</span><h2>{h2}</h2>{"<p class=lead>"+sub+"</p>" if sub else ""}</div>'

ICON3D = {'Gloucester': 'pin', 'Stroud': 'car', 'Tewkesbury': 'wheel', 'Cheltenham': 'cap'}
PE = '<i class="fx" aria-hidden="true"></i><i class="fold" aria-hidden="true"></i>'

def card(i, link=True):
    n, d, s = COURSES[i]
    return (f'<article class="gl pe rv cp" id="{slug(n)}">{PE}<img src="/assets/courses/course-{i+1}.webp" alt="{esc(COURSE_ALT[i])}" width="420" height="236" loading="lazy">'
            f'<div class="cb"><h3>{n}</h3><p>{d}</p><p class="su"><b>Suitable for:</b> {s}</p>'
            f'<a class="more" href="/contact/?course={n.replace(" ", "+")}">Book this course <span aria-hidden="true">→</span></a></div></article>')

def info(items, tag='div'):
    return ''.join(f'<{tag} class="gl pe rv">{PE}<h3>{t}</h3><p>{d}</p></{tag}>' for t, d in items)

def gallery(n, h2='Our learners', sub='Photos of AZ Driving School learners, shared with the school. Click a photo or use the arrows.'):
    figs = ''.join(f'<figure class="cc"><img src="/assets/gallery/photo-{i}.webp" alt="{esc(GALLERY_ALT[i])}" width="{GALLERY_DIM[i][0]}" height="{GALLERY_DIM[i][1]}" loading="lazy" draggable="false"></figure>' for i in (n if isinstance(n, (list, tuple)) else range(1, n + 1)))
    return (f'<section class="w rv" aria-labelledby="gal-h">{sec_head("Gallery", h2.replace("<h2", "<h2"), sub).replace("<h2>", "<h2 id=gal-h>")}'
            f'<div class="cf" id="cf" data-slides="{len(n) if isinstance(n, (list, tuple)) else n}" role="group" aria-roledescription="carousel" aria-label="AZ Driving School learner photos">{figs}</div>'
            f'<div class="row c" style="margin-top:18px"><button class="btn ic" id="cp" aria-label="Previous photo">←</button><button class="btn ic" id="cn" aria-label="Next photo">→</button></div></section>')

def reviews_block():
    # filled in by app.js from /api/reviews (live Google reviews); stays hidden until real reviews arrive
    return ('<section class="w rv" id="grv" aria-labelledby="grv-h" hidden>' + sec_head("Google reviews", "What our learners <span class=gr>say</span>", "Real Google reviews from our learners in Gloucester and Guildford.").replace("<h2>", "<h2 id=grv-h>")
            + '<div class="grv-sum" id="grv-sum"></div><div class="grid grv-list" id="grv-list"></div>'
            + '<div class="row c grv-by"><a class="btn p gold" id="grv-link" href="https://www.google.com/search?kgmid=%2Fg%2F11yjzjtn38&amp;q=AZ+Driving+School+%28Gloucester%29" target="_blank" rel="noopener">See Gloucester reviews on Google</a></div><p class="fine grv-by">Reviews and ratings are from Google.</p></section>')

def per_hour(name, price, hrs):
    m = re.match(r'^(\d+) Hours?$', hrs)
    return round(price / int(m.group(1)), 2) if m and name not in ('Standard Lesson',) else None

def price_panel(key, data):
    area, std, items = data
    out = f'<div class="grid pg" id="{key}" role="tabpanel" aria-labelledby="tab-{key}"><p class="pg-t"><b>{area}</b> lessons &middot; same prices in all four areas</p>'
    for name, p, hrs in items:
        extra = ''; feat = ''
        ph = per_hour(name, p, hrs)
        mb = re.match(r'Block of (\d+)', name)
        if mb:
            n = int(mb.group(1)); save = round(std * n - p, 2)
            extra = (f'<p class="sv">≈ £{money(ph)} per hour · save £{money(save)} against the standard rate</p>' if save > 0 else f'<p class="sv">≈ £{money(ph)} per hour</p>')
            if n == 10: feat = ' feat'
        elif ph:
            extra = f'<p class="sv">≈ £{money(ph)} per hour</p>'
        badge = '<span class="bdg">Best value</span>' if feat else ''
        out += (f'<div class="gl pe rv{feat}">{PE}{badge}<h3>{name}</h3><div class="pr">£{money(p)}</div><p class="du">{hrs}</p>{extra}'
                f'<a class="btn p" href="/contact/?course={name.replace(" ", "+").replace("&", "%26")}&car={"automatic" if key == "auto" else "manual"}">Book Now</a></div>')
    return out + '</div>'


# ----------------------------------------------------------------- PLANNER (find a course + estimate cost)
def trust_strip():
    items = ['15+ years of experience', '3,000+ students trained', 'Manual &amp; automatic cars', 'First two lessons from £[[intro]]',
             'Gloucester · Stroud · Tewkesbury · Cheltenham', 'Pass Plus · Motorway · Eco driving', 'Flexible lesson times']
    row = ''.join(f'<li>{t}</li>' for t in items)
    return (f'<section class="w rv" aria-label="Why learners choose us"><div class="gl trust"><div class="tr-in"><ul class="tr-track">{row}</ul>'
            f'<ul class="tr-track" aria-hidden="true">{row}</ul></div></div></section>')

def planner(compact=False):
    import json as _j
    def _pl(v): return {'name': v[0], 'intro': v[2][0][1], 'std': v[1], 'b5': dict((n, p) for n, p, h in v[2])['Block of 5 Lessons'], 'b10': dict((n, p) for n, p, h in v[2])['Block of 10 Lessons']}
    data = {k: _pl(v) for k, v in PRICES.items()}
    areas = ''.join(f'<option value="{k}">{v[0]}</option>' for k, v in PRICES.items())
    def opts(name, items):
        return ''.join(f'<label class="pl-opt"><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(items))
    return (f'<section class="w rv" id="planner" aria-labelledby="pl-h">{sec_head("Lesson planner", "Plan your <span class=gr>lessons</span> in 30 seconds", "Find the right course, then see what your lessons could cost. A guide only: we confirm everything before you book.").replace("<h2>", "<h2 id=pl-h>")}'
      '<div class="gl pl" data-prices=\'' + _j.dumps(data).replace('&', '&amp;') + '\' data-courses=\'' + _j.dumps([[c[0], c[1]] for c in COURSES]).replace('&', '&amp;').replace("'", '&#39;') + '\'>'
      '<div class="pl-tabs" role="tablist" aria-label="Planner mode"><button type="button" role="tab" id="plt-c" aria-controls="plp-c" class="on" aria-selected="true" data-m="c">Find my course</button><button type="button" role="tab" id="plt-e" aria-controls="plp-e" tabindex="-1" aria-selected="false" data-m="e">Estimate my cost</button></div>'
      '<div class="pl-pane" id="plp-c" role="tabpanel" aria-labelledby="plt-c" data-p="c"><div class="pl-qs">'
      f'<fieldset><legend>1. Your driving experience</legend><div class="pl-opts">{opts("exp", [("new", "Never driven"), ("some", "Had some lessons"), ("back", "Licence, but rusty")])}</div></fieldset>'
      f'<fieldset><legend>2. What matters most</legend><div class="pl-opts">{opts("goal", [("calm", "Calm, steady pace"), ("fast", "Pass quickly"), ("skills", "Extra skills")])}</div></fieldset>'
      f'<fieldset><legend>3. Which car</legend><div class="pl-opts">{opts("gear", [("any", "Not sure yet"), ("man", "Manual"), ("auto", "Automatic")])}</div></fieldset>'
      '</div><div class="pl-res" id="pl-rc" aria-live="polite"></div></div>'
      '<div class="pl-pane" id="plp-e" role="tabpanel" aria-labelledby="plt-e" data-p="e" hidden><div class="pl-ctl">'
      f'<div class="fld"><label for="pl-area">Which car?</label><select id="pl-area">{areas}</select></div>'
      '<div class="fld"><label for="pl-h2">Hours of lessons: <b id="pl-hv">45</b></label><input id="pl-h2" type="range" min="10" max="80" step="1" value="45">'
      '<div class="pl-pre"><button type="button" data-h="30">Quick · 30h</button><button type="button" data-h="45" class="on">Typical · 45h</button><button type="button" data-h="60">Relaxed · 60h</button></div></div>'
      '<label class="pl-chk"><input type="checkbox" id="pl-in" checked><span>Start with the 2-lesson intro (<b id="pl-ip">£[[intro]]</b>)</span></label></div>'
      '<div class="pl-res" id="pl-re" aria-live="polite"></div>'
      '<p class="fine">45 hours is the DVSA average with a professional instructor, but everyone is different. Your instructor will give honest advice as you progress. Prices are indicative and must be confirmed before booking.</p></div>'
      '</div></section>')

def inp(i, l, t='text', ac=''):
    return f'<div class="fld"><label for="{i}">{l}</label><input id="{i}" name="{i}" type="{t}" required{(" autocomplete=%s" % ac) if ac else ""}><div class="er" aria-live="polite"></div></div>'
def sel(i, l, o):
    return f'<div class="fld"><label for="{i}">{l}</label><select id="{i}" name="{i}">' + ''.join(f'<option>{x}</option>' for x in o) + '</select></div>'

VID = ('<div class="vd"><video id="lv" autoplay muted loop playsinline preload="auto" poster="/assets/logo-poster.webp" width="720" height="427" '
       'aria-label="AZ Driving School animated logo"><source src="/assets/logo-animated.mp4" type="video/mp4"><source src="/assets/logo-animated.webm" type="video/webm"></video></div>')

# ----------------------------------------------------------------- PAGE BODIES
def body_index():
    stats = ''.join(f'<div class="st"><div class="big">{n}</div><span>{t}</span></div>' for n, t in
        [('<span data-n="15">15</span>+', 'Years of experience'), ('<span data-n="3000">3,000</span>+', 'Students trained'),
         ('<span data-n="4">4</span>', 'Locations served'), ('<span class="tick" role="img" aria-label="Yes"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7.2"/></svg></span>', 'Experienced instructors')])
    steps = ''.join(f'<div class="gl pe rv step">{PE}<span class="num">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ('Get in touch', f'Call, WhatsApp, email or use the enquiry form. Tell us about your experience and which area you are in.'),
        ('Start with two lessons', 'Your first two lessons (2 hours) are [[intro_p]], so you can meet your instructor and see how you get on.'),
        ('Learn at your pace', 'Your instructor assesses your progress and gives you honest advice on what to practise next.'),
        ('Take your tests', 'Book your theory and practical tests through GOV.UK. Your instructor can advise when you are ready.')]))
    areas = ''.join(f'<a class="gl pe rv area" href="{L(AREA_PAGE[a]) if a in AREA_PAGE else "/pricing/"}">{PE}<span class="ico3d"><img src="/assets/areas/{ICON3D[a]}.webp" alt="" width="288" height="288" loading="lazy" decoding="async"></span><h3>Driving lessons in {a}</h3>'
        f'<p>{d}</p><span class="more">{"See " + a + " lessons" if a in AREA_PAGE else "See " + a + " prices"} <span aria-hidden="true">→</span></span></a>' for a, d in [
        ('Gloucester', 'Our home base in Gloucester. Standard lessons from £[[from]] per hour.'),
        ('Stroud', 'Manual and automatic lessons from £[[from]] per hour.'),
        ('Tewkesbury', 'Flexible lesson times from £[[from]] per hour.'),
        ('Cheltenham', 'Friendly, patient instruction from £[[from]] per hour.')])
    why = info([('Affordable pricing', 'Clear hourly rates from £[[from]], with block bookings that work out cheaper per hour.'),
        ('Experienced instructors', 'More than 15 years of teaching and over 3,000 students trained.'),
        ('Professional instruction', 'Structured lessons and honest feedback at every stage.'),
        ('Modern teaching techniques', 'Up-to-date methods that help you understand, not just memorise.'),
        ('Flexible lesson scheduling', 'Lesson times planned around your work, study and family life.'),
        ('Personalised learning', 'Manual or automatic, beginner or refresher: lessons tailored to you.')])
    faq3 = ''.join(f'<details class="gl rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in [FAQ[2][1][1], FAQ[0][1][1], FAQ[3][1][0]])
    return (f'''<section class="w hero"><div class="hc"><span class="eyebrow">Gloucester · Stroud · Tewkesbury · Cheltenham</span>
<h1><span class="g1">Learn to Drive.</span><br><span class="gr">Drive with</span><br><span class="brv" data-blob="14" data-words="Control.|Skill.|Calm.">Confidence.</span></h1>
<p class="lead">Your journey to becoming a confident, safe and independent driver starts with AZ Driving School in Gloucester. Friendly, experienced instructors, manual and automatic cars, and lessons planned around you.</p>
<div class="row"><a class="btn p gold" href="/contact/">Book Your First Lesson</a><a class="btn" href="/driving-courses/">Explore Our Courses</a></div>
<p class="fine">First two lessons (2 hours): [[intro_p]] · Call or WhatsApp <a href="tel:{PHONE_D}">{PHONE}</a></p></div>
<div class="hv">{VID}<i class="orb o1" aria-hidden="true"></i><i class="orb o2" aria-hidden="true"></i><i class="orb o3" aria-hidden="true"></i><div class="chip gl" style="top:-4%;left:-3%">Manual &amp; Automatic</div><div class="chip gl" style="top:44%;right:-4%;animation-delay:-2s">From £[[intro_hr]] / hour</div><div class="chip gl" style="bottom:-19%;left:34%;animation-delay:-4s">4 areas covered</div></div></section>
<section class="w rv"><div class="gl stats">{stats}</div></section>
{JOURNEY.teaser()}
{trust_strip()}
<section class="w two"><div class="rv"><span class="eyebrow">About us</span><h2>Your trusted driving school in <span class="brv" data-blob="9" data-words="Stroud|Tewkesbury|Cheltenham">Gloucester</span></h2>
<p>AZ Driving School pairs more than 15 years of experience with friendly, professional instruction. Whether you have never sat behind the wheel or you are returning after a break, every lesson is planned around you: your pace, your confidence and your goals.</p>
<p>We teach in Gloucester, Stroud, Tewkesbury and Cheltenham, in both manual and automatic cars, with modern teaching techniques and flexible scheduling that fits around work, study and family life.</p>
<a class="more" href="/about-us/">More about us <span aria-hidden="true">→</span></a></div>
<ul class="gl nv ticks rv"><li>Manual and automatic lessons</li><li>Beginner, intensive and refresher courses</li><li>Pass Plus, motorway and eco driving</li><li>Flexible lesson scheduling</li><li>Clear, transparent pricing</li></ul></section>
<section class="w two"><div class="rv"><span class="eyebrow">Watch</span><h2>See AZ Driving School <span class="gr">in 30 seconds</span></h2>
<p>Meet the school behind more than 3,000 learners: friendly instructors, manual and automatic lessons and clear prices across four areas.</p>
<div class="row"><a class="btn p" href="/videos/">Watch the video</a><a class="btn" href="/best-driving-school-gloucester/">How to choose a driving school</a></div></div>{promo_player()}</section>
<section class="w">{sec_head("Driving courses", "Lessons for every <span class=gr>learner</span>", "From your very first lesson to extra training after you pass.")}<div class="grid">{''.join(card(i) for i in (0, 1, 2))}</div>
<p class="rv" style="margin-top:22px"><a class="more" href="/driving-courses/">View all driving courses <span aria-hidden="true">→</span></a></p></section>
{planner()}
<section class="w">{sec_head("How it works", "From first call to <span class=gr>confident driver</span>")}<div class="grid steps">{steps}</div></section>
''' + quick_form('home')
    + gallery(list(range(28, 35)) + list(range(1, 9)) + [20, 21, 22, 23]) + reviews_block() +
    f'''<section class="w">{sec_head("Areas we cover", "Driving lessons across <span class=gr>Gloucestershire</span>")}<div class="grid">{areas}</div></section>
<section class="w">{sec_head("Why AZ Driving School", "Why choose <span class=gr>AZ Driving School?</span>")}<div class="grid">{why}</div><p class="rv" style="margin-top:22px"><a class="more" href="/best-driving-school-gloucester/">How to choose the best driving school in Gloucester <span aria-hidden="true">→</span></a> &nbsp;·&nbsp; <a class="more" href="/success-stories/">See learner success stories <span aria-hidden="true">→</span></a></p></section>
<section class="w">{sec_head("Quick answers", "Common <span class=gr>questions</span>")}<div class="faq">{faq3}</div><p class="rv" style="margin-top:18px"><a class="more" href="/faqs/">Read all FAQs <span aria-hidden="true">→</span></a></p></section>'''
    + latest_posts() + CTA())

def promo_player(cls='gl vp rv', eager=False):
    # below the fold: do not download the 4-6 MB video until it scrolls into view (app.js starts it then). On the videos page it is the main content, so it loads straight away.
    return (f'<div class="{cls}"><video controls{" autoplay" if eager else ""} muted loop playsinline preload="{"auto" if eager else "none"}" poster="{PROMO_POSTER}?v={V}" width="720" height="724" '
            f'aria-label="AZ Driving School promotional video: learn to drive with confidence in Gloucester, Stroud, Tewkesbury and Cheltenham">'
            f'<source src="{PROMO}?v={V}" type="video/mp4"><source src="{PROMO_WEBM}?v={V}" type="video/webm"><p>Your browser cannot play this video. <a href="{PROMO}?v={V}">Download the AZ Driving School video</a>.</p></video></div>')

TRANSCRIPT = [
 ('Learn to Drive. Drive with Confidence.', 'Experienced instructors with 15+ years of experience. Over 3,002 students trained. Manual and automatic lessons. Apply today at www.azdriving.co.uk.'),
 ('Become a Driving Instructor with AZ Driving School.', 'Train, qualify and build your career. Expert training with 15+ years of experience, flexible training options and ongoing support. ADI instructor training: start your career today. Drive. Teach. Inspire.'),
 ('Turn Your Driving Dreams Into Reality!', 'Congratulations on passing your driving test! Your journey with AZ Driving School starts here. Book your driving lessons today at www.azdriving.co.uk or call +44 7380 323268.'),
 ('Pass Your Driving Test! Your Success Starts with AZ!', 'Expert test preparation, manual and automatic lessons, build confidence, professional instructors. Your first driving lesson just £30. Book today in Gloucester, Stroud, Tewkesbury and Cheltenham. Learn. Drive. Achieve more.'),
]

def body_videos():
    tr = ''.join(f'<h3>{t}</h3><p>{d}</p>' for t, d in TRANSCRIPT)
    pts = info([('Manual and automatic lessons', 'Learn in the car that suits you, with friendly, experienced instructors.'),
        ('Four areas covered', 'Gloucester, Stroud, Tewkesbury and Cheltenham. See <a href="/pricing/">lesson prices</a> for manual and automatic.'),
        ('Start with two lessons', 'Your first two lessons (2 hours) are [[intro_p]], so you can meet your instructor and see how you get on.'),
        ('Instructor training', 'Thinking of becoming a driving instructor? Call or email us to ask about ADI instructor training.')])
    return (head('Videos', 'Watch AZ Driving School <span class="gr">in 30 Seconds</span>', 'A short video about our driving lessons in Gloucester, Stroud, Tewkesbury and Cheltenham.', 'videos')
      + f'<section class="w two"><div class="rv"><span class="eyebrow">Promo video &middot; 30 seconds</span><h2>Learn to drive. <span class="gr">Drive with confidence.</span></h2>'
        '<p>AZ Driving School has more than 15 years of experience and has trained over 3,000 students. Press play to see what we offer, then <a href="/contact/">book your first lesson</a>.</p>'
        f'<div class="row"><a class="btn p" href="/contact/">Book Your First Lesson</a><a class="btn" href="/driving-courses/">Explore Our Courses</a></div>'
        f'<p class="fine">Call or WhatsApp <a href="tel:{PHONE_D}">{PHONE}</a></p></div>{promo_player(eager=True)}</section>'
      + f'<section class="w">{sec_head("In the video", "What <span class=gr>you will see</span>")}<div class="grid">{pts}</div></section>'
      + f'<section class="w rv"><div class="gl prose"><span class="eyebrow">Transcript</span><h2>Text shown in the video</h2>{tr}</div></section>'
      + CTA('Ready to start driving?'))

def body_best():
    crit = info([
     ('Check the instructor’s credentials', 'In Great Britain, anyone who charges for driving lessons must be a DVSA-approved driving instructor, or a trainee with a licence, and must display their badge in the windscreen. Ask to see it.'),
     ('Compare clear prices', 'Look for a published hourly rate and block-booking prices. A fair deal is clear about what you pay and when. See ours on the <a href="/pricing/">pricing page</a>.'),
     ('Manual or automatic', 'Check the school offers the type of car you want to learn in. Our <a href="/blog/manual-or-automatic-driving-lessons/">guide to manual or automatic</a> explains the licence rules.'),
     ('Local knowledge and availability', 'A school that teaches where you will take your test, with lesson times that fit your week, saves time and money.'),
     ('Honest progress feedback', 'A good instructor tells you what to work on and when you are ready for your test, instead of promising a number of lessons up front.'),
     ('Be careful with pass-rate claims', 'Ask how any pass rate is measured. Look for real learner feedback and recent reviews on independent sites.')])
    facts = info([
     ('15+ years teaching', 'AZ Driving School has more than 15 years of experience and has trained over 3,000 students.'),
     ('Four areas', 'We teach in Gloucester, Stroud, Tewkesbury and Cheltenham.'),
     ('Clear prices', 'Manual lessons from &pound;[[std_m]] an hour and automatic from &pound;[[std_a]]. First two lessons (2 hours): [[intro_p]].'),
     ('Every kind of lesson', 'Manual, automatic, beginner, intensive, refresher, motorway, Pass Plus and eco driving. <a href="/driving-courses/">See all courses</a>.'),
     ('Free help with the theory test', 'A <a href="/driving-theory-test/">practice quiz and guide</a> for the UK car theory test.'),
     ('Real learners', 'See photos from our <a href="/success-stories/">learner success stories</a> and <a href="/videos/">watch our video</a>.')])
    qs = [('How many lessons will I need?', 'Ask for honest guidance, not a promise. Read our guide: <a href="/blog/how-many-driving-lessons-do-you-need/">how many driving lessons do you need</a>.'),
          ('What happens if I need to cancel?', 'Ask about the cancellation notice and how block bookings are handled before you pay.'),
          ('Which areas and test centres do you cover?', f'AZ Driving School covers Gloucester, Stroud, Tewkesbury and Cheltenham. Call or WhatsApp {PHONE} to check your postcode.'),
          ('Can I start with a short trial?', 'Our first two lessons (2 hours) are [[intro_p]], so you can meet your instructor before committing to a block.')]
    faq = ''.join(f'<details class="gl rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs)
    return (head('Guide', 'Best Driving School in <span class="gr">Gloucester</span> (2026)', 'How to choose a driving school you can trust, and what to compare before you book.', 'best-driving-school-gloucester')
      + '<section class="w rv"><div class="gl prose"><p>There is no official ranking of driving schools, so &ldquo;best&rdquo; really means best for you: the right instructor, car, area, price and teaching style. Use this checklist to compare schools in Gloucester, Stroud, Tewkesbury and Cheltenham, including us.</p></div></section>'
      + f'<section class="w">{sec_head("What to compare", "Six things that <span class=gr>matter most</span>")}<div class="grid">{crit}</div></section>'
      + f'<section class="w">{sec_head("About us", "How AZ Driving School <span class=gr>measures up</span>", "We will not call ourselves the best. Here are the facts, so you can decide.")}<div class="grid">{facts}</div></section>'
      + f'<section class="w">{sec_head("Before you book", "Questions to ask <span class=gr>any driving school</span>")}<div class="faq">{faq}</div></section>'
      + CTA('Compare us for yourself.', 'Call, WhatsApp or send an enquiry. We will answer your questions and help you choose the right lessons.'))

def body_privacy():
    sec = lambda h, p: f'<h2>{h}</h2>{p}'
    html_ = ''.join([
     sec('Who we are', f'<p>AZ Driving School, {ADDR}, is responsible for the personal information collected through azdriving.co.uk. Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="tel:{PHONE_D}">{PHONE}</a>.</p>'),
     sec('What we collect', '<p>We only collect what you choose to send us:</p><ul><li><b>Enquiry form:</b> your name, phone number, email address, preferred course, preferred location, preferred contact method and any message you write.</li><li><b>Phone, WhatsApp and email:</b> the details you share when you contact us, such as your number and your messages.</li></ul><p>We do not ask for payment details through this website.</p>'),
     sec('How we use it', '<p>We use your details to reply to your enquiry, confirm availability and prices, and arrange lessons. Our lawful basis is taking steps at your request before entering into a contract, and our legitimate interest in answering enquiries. We do not sell your information and we do not send marketing unless you ask for it.</p>'),
     sec('How the enquiry form works', f'<p>When you send the form, your enquiry is emailed to our own mailbox ({EMAIL}). The website does not keep a database of enquiries. If sending fails, you can contact us by phone, WhatsApp or email instead.</p>'),
     sec('Cookies and similar technologies', '<p>This website does not set advertising or tracking cookies. It uses a small session flag in your browser so the intro animation plays once per visit; it is deleted when you close the browser. If we add analytics in future, we will update this page.</p>'),
     sec('Other services', '<p>Our website is hosted by Vercel, which processes technical request data such as your IP address to deliver pages. Links to WhatsApp, Google Maps and GOV.UK take you to those services, which have their own privacy policies. Videos on this site are hosted by us and do not load third-party players.</p>'),
     sec('How long we keep it', '<p>We keep enquiry details only as long as needed to deal with your request and any lessons that follow, then delete them. If you become a learner, we keep records for as long as needed to run your lessons and meet legal obligations.</p>'),
     sec('Your rights', '<p>Under UK data protection law you can ask to see, correct or delete your information, object to how we use it, or ask us to restrict it. Email us and we will respond within one month. If you are unhappy, you can complain to the Information Commissioner&rsquo;s Office at <a href="https://ico.org.uk/make-a-complaint/" target="_blank" rel="noopener">ico.org.uk</a>.</p>'),
     sec('Changes to this policy', f'<p>We may update this policy from time to time. Last updated: {TODAY_H}.</p>')])
    return (head('Legal', 'Privacy <span class="gr">Policy</span>', 'How we look after your personal information.', 'privacy-policy')
      + f'<section class="w rv"><div class="gl prose">{html_}</div></section>')

def body_about():
    cards_ = info([
     ('Our story', 'AZ Driving School has over 15 years of experience and has trained more than 3,000 students across Gloucester, Stroud, Tewkesbury and Cheltenham.'),
     ('Our mission', 'To help every learner become a safe, confident and independent driver.'),
     ('Teaching philosophy', 'Patient, personalised instruction that moves at your pace, using modern teaching techniques.'),
     ('Road safety', 'Safety is at the heart of every lesson, from your first drive to your test and beyond.'),
     ('Our instructors', 'Friendly, experienced instructors who teach in both manual and automatic cars.'),
     ('Where we teach', 'Gloucester, Stroud, Tewkesbury and Cheltenham.')])
    pics = ''.join(f'<img src="/assets/gallery/photo-{n}.webp" alt="{esc(GALLERY_ALT[n])}" width="{GALLERY_DIM[n][0]}" height="{GALLERY_DIM[n][1]}" loading="lazy">' for n in (2, 5, 9))
    return (head('About us', 'Helping Gloucester Become More Confident Drivers', 'A friendly, professional Gloucester driving school built around the learner.', 'about-us')
      + f'<section class="w two"><div class="rv"><h2>A driving school built around <span class="gr">you</span></h2><p>Learning to drive is a big step. We aim to make it enjoyable, clear and stress-free, with instructors who explain things patiently and give honest feedback.</p><p>Whether you are learning in a manual or an automatic car, starting from scratch or rebuilding confidence, your lessons are planned around your progress, not a fixed script.</p></div>'
        f'<ul class="gl nv ticks rv"><li>15+ years of experience</li><li>3,000+ students trained</li><li>4 locations served</li><li>Manual and automatic cars</li></ul></section>'
      + f'<section class="w"><div class="grid">{cards_}</div></section>'
      + f'<section class="w rv">{sec_head("Our learners", "Meet some of our <span class=gr>learners</span>")}<div class="pics">{pics}</div></section>'
      + CTA('Ready to start learning?'))

def body_courses():
    tbl = ('<div class="gl rv tw"><table><caption class="sr">Manual and automatic lessons compared</caption><thead><tr><th></th><th scope="col">Manual</th><th scope="col">Automatic</th></tr></thead><tbody>'
     '<tr><th scope="row">Licence you earn</th><td>Full licence for manual and automatic cars</td><td>Licence for automatic cars</td></tr>'
     '<tr><th scope="row">Controls</th><td>Clutch and gears to learn</td><td>No clutch or gear changes</td></tr>'
     '<tr><th scope="row">Focus</th><td>Extra skill to master alongside road awareness</td><td>Concentrate fully on the road</td></tr>'
     '<tr><th scope="row">Often chosen by</th><td>Learners wanting maximum flexibility</td><td>Nervous learners or anyone wanting simplicity</td></tr></tbody></table></div>')
    return (head('Driving courses', 'Driving Lessons in Gloucester', 'Courses for every learner, in manual and automatic cars, across Gloucester, Stroud, Tewkesbury and Cheltenham.', 'driving-courses')
      + f'<section class="w"><div class="grid">{"".join(card(i) for i in range(8))}</div></section>'
      + f'<section class="w">{sec_head("Choosing a car", "Manual or <span class=gr>automatic?</span>", "Not sure which to choose? Here is a quick comparison. Your instructor can talk it through with you.")}{tbl}<p class="rv" style="margin-top:14px">Durations and availability are confirmed when you enquire.</p></section>'
      + CTA())


def readiness():
    items = ['I have read the Highway Code and kept practising little and often', 'I have tried hazard perception clips, not just questions',
             'I booked my test through the official GOV.UK service only', 'I know what to bring on the day and where the test centre is',
             'My instructor has told me I am ready for the practical test', 'I have planned a calm morning: sleep, food and no rush']
    li = ''.join(f'<li><label class="pl-chk"><input type="checkbox" class="rd"><span>{t}</span></label></li>' for t in items)
    return (f'<section class="w rv">{sec_head("Readiness check", "Are you <span class=gr>test-ready?</span>", "Tick what you have done. A friendly guide, not an official assessment.")}'
            f'<div class="gl rdy"><div class="rd-ring" role="img" aria-label="Readiness progress"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bgc" cx="60" cy="60" r="52"/><circle class="fgc" id="rd-c" cx="60" cy="60" r="52"/></svg><b id="rd-n">0/{len(items)}</b></div>'
            f'<div><ul class="rd-list">{li}</ul><p id="rd-m" class="fine" role="status">Tick the boxes as you go.</p></div></div></section>')

def body_theory():
    facts = info([('Multiple-choice', '50 questions in 57 minutes. Pass mark: 43 out of 50.'), ('Hazard perception', '14 video clips. Pass mark: 44 out of 75.'),
        ('Book your test', '<a href="https://www.gov.uk/book-theory-test" target="_blank" rel="noopener">Official GOV.UK booking →</a>')])
    signs = ''.join(f'<div class="gl pe rv sgc">{PE}<img class="sg" src="/assets/sign-{k}.webp" alt="{alt}" width="310" height="257" loading="lazy"><h3>{h}</h3><p>{p}</p></div>' for k, alt, h, p in
        [('stop', 'Red octagonal STOP road sign', 'Stop', 'Stop and give way.'), ('warning', 'Yellow triangular warning road sign with an exclamation mark', 'Warning', 'Triangles warn of hazards ahead.'),
         ('orders', 'Red circular road sign showing a car, a prohibition order', 'Orders', 'Circles give orders or prohibitions.'), ('information', 'Blue square information road sign with a letter i', 'Information', 'Rectangles give information.')])
    tips = info([('Study the Highway Code', 'The Highway Code is the foundation of the theory test. Read it little and often.'),
        ('Practise regularly', 'Short, regular practice sessions help the answers stick far better than last-minute cramming.'),
        ('Train your hazard perception', 'Practise spotting developing hazards early, and use lessons to notice them on real roads.'),
        ('Book through GOV.UK', 'Only book through the official GOV.UK service, and check what you need to bring on the day.')])
    return (head('Theory test', 'Prepare for Your Driving Theory Test with Confidence.', 'What the UK car theory test involves, and how to prepare.', 'driving-theory-test')
      + f'<section class="w"><div class="grid">{facts}</div></section>'
      + f'<section class="w">{sec_head("Preparation", "How to <span class=gr>prepare</span>")}<div class="grid">{tips}</div></section>'
      + f'<section class="w">{sec_head("Road signs", "Road signs <span class=gr>at a glance</span>")}<div class="grid">{signs}</div></section>'
      + readiness()
      + f'<section class="w rv">{sec_head("Practice quiz", "Test your <span class=gr>knowledge</span>", "Sample questions by AZ Driving School. Not official DVSA content. See the <a href=https://www.gov.uk/guidance/the-highway-code target=_blank rel=noopener>Highway Code</a>.")}<div class="grid" id="qz"></div><p id="qs" class="fine" role="status"></p></section>')

def body_success():
    return (head('Success stories', 'Real Learners. Real Progress. Real Success.', 'Photos of learners we have taught across Gloucester, Stroud, Tewkesbury and Cheltenham.', 'success-stories')
      + gallery(list(range(28, 35)) + list(range(1, 28)), 'Learners from across <span class=gr>Gloucestershire</span>', 'Photos of AZ Driving School learners, shared with the school. Click a photo or use the arrows.') + reviews_block()
      + '<section class="w rv"><div class="gl"><h3>Genuine reviews only</h3><p>We only ever publish real learner feedback. Reviews will appear here as they are added.</p></div></section>'
      + CTA('Be our next success story.'))

def body_pricing():
    tabs = ''.join(f'<button role="tab" id="tab-{k}" aria-selected="{"true" if k=="man" else "false"}" data-t="{k}" class="{"on" if k=="man" else ""}">{v[0]}</button>' for k, v in PRICES.items())
    panels = ''.join(price_panel(k, v) for k, v in PRICES.items())
    return (head('Pricing', 'Driving Lesson Prices in Gloucester', 'Clear, transparent prices for manual and automatic lessons across Gloucester, Stroud, Tewkesbury and Cheltenham.', 'pricing')
      + '<section class="w"><p class="rv" style="margin-bottom:14px"><strong>Manual or automatic?</strong> Choose the car you want to learn in. Prices are the same in Gloucester, Stroud, Tewkesbury and Cheltenham.</p>'
      + f'<div class="seg" role="tablist" aria-label="Choose manual or automatic">{tabs}</div>' + panels
      + '<p class="rv" style="margin-top:22px">Please confirm availability and pricing before booking. Per-hour figures are approximate and shown for comparison.</p></section>'
      + planner()
      + CTA('Ready to book?', 'Tell us your area, manual or automatic, and the course you want, and we will confirm availability and pricing.'))

def body_faqs():
    out = ''
    for g, qs in FAQ:
        out += f'<h2 class="fh">{g}</h2>' + ''.join(f'<details class="gl rv"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs)
    return (head('FAQs', 'Driving Lessons FAQs', 'Quick answers to common questions about lessons, prices, booking and tests.', 'faqs')
      + f'<section class="w faq">{out}</section>' + CTA('Still have questions?', 'We are happy to help. Call, WhatsApp or send us a message.'))

IC = {
 'phone': '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'wa': '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8z"/>',
 'mail': '<path d="M4 4h16a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="m22 6-10 7L2 6"/>',
 'pin': '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>'}
def ico(n): return f'<span class="ci" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC[n]}</svg></span>'

def body_contact():
    rows = (f'<a class="cl" href="tel:{PHONE_D}">{ico("phone")}<span><small>Call us</small><b>{PHONE}</b></span></a>'
            f'<a class="cl" href="https://wa.me/{PHONE_D[1:]}" target="_blank" rel="noopener">{ico("wa")}<span><small>WhatsApp</small><b>Message us directly</b></span></a>'
            f'<a class="cl" href="mailto:{EMAIL}">{ico("mail")}<span><small>Email</small><b>{EMAIL}</b></span></a>'
            f'<a class="cl" href="{MAPS}" target="_blank" rel="noopener">{ico("pin")}<span><small>Visit us</small><b>{ADDR}</b></span></a>')
    info_card = (f'<div class="gl nv cn rv"><span class="eyebrow">Get in touch</span><h2>Talk to <span class="gr">AZ Driving School</span></h2>'
                 f'<p>Call, WhatsApp or email us, or send an enquiry. We teach in Gloucester, Stroud, Tewkesbury and Cheltenham.</p><div class="cls">{rows}</div>'
                 f'<div class="row"><a class="btn p" href="https://wa.me/{PHONE_D[1:]}" target="_blank" rel="noopener">WhatsApp us</a><a class="btn" href="{MAPS}" target="_blank" rel="noopener">Open in Maps</a></div></div>')
    form = ('<form class="gl rv" id="f" novalidate><h2 style="font-size:1.7rem">Send an enquiry</h2><p>Tell us a little about what you need. Fields marked required help us reply faster.</p>'
      f'<div class="fr">{inp("n","Full Name","text","name")}{inp("p","Phone Number","tel","tel")}</div>'
      f'<div class="fr">{inp("e","Email Address","email","email")}{inp("e2","Confirm Email","email","email")}</div>'
      f'<div class="fr">{sel("c","Select Course",[c[0] for c in COURSES])}{sel("l","Preferred Location",AREAS)}</div>'
      f'{sel("m","Preferred Contact Method",["Phone","WhatsApp","Email"])}'
      '<div class="fld"><label for="g">Message</label><textarea id="g" rows="4" placeholder="Tell us about your experience, preferred days or any questions"></textarea></div>'
      '<div class="hp" aria-hidden="true"><label for="web">Leave this field empty</label><input id="web" name="web" type="text" tabindex="-1" autocomplete="off"></div>'
      '<p id="st" role="status" class="fine"></p><button class="btn p wide" type="submit">Send My Enquiry</button></form>')
    nxt = ''.join(f'<div class="gl pe rv step">{PE}<span class="num">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ('Send your enquiry', 'Use the form, call, WhatsApp or email. Tell us your area and the course you are interested in.'),
        ('We get back to you', 'We reply using your preferred contact method and confirm availability and pricing.'),
        ('Book your first lesson', 'Your first two lessons (2 hours) are [[intro_p]], so you can meet your instructor and get started.')]))
    return (head('Contact', 'Let’s Get You on the Road.', 'Call, WhatsApp, email or send an enquiry. We will get back to you.', 'contact')
      + f'<section class="w cg">{info_card}{form}</section>'
      + f'<section class="w">{sec_head("What happens next", "Three simple <span class=gr>steps</span>")}<div class="grid">{nxt}</div></section>')


def fmt_date(d):
    y, m, dd = d.split('-')
    return f"{int(dd)} {['January','February','March','April','May','June','July','August','September','October','November','December'][int(m)-1]} {y}"

def post_card(p):
    return (f'<a class="gl pe rv bc" href="/blog/{p["slug"]}/">{PE}<img src="{p["img"]}" alt="" width="420" height="236" loading="lazy">'
            f'<div class="bt"><span class="eyebrow">{p["tag"]}</span><h3>{p["title"]}</h3><p>{p["excerpt"]}</p>'
            f'<span class="fine">{fmt_date(p["date"] if "date" in p else POST_DATE)} &middot; {p["mins"]} min read</span><span class="more">Read article <span aria-hidden="true">→</span></span></div></a>')

def body_blog():
    return (head('Blog', 'Driving Lesson <span class="gr">Tips &amp; Guides</span>', 'Friendly, practical advice from AZ Driving School for learners in Gloucester, Stroud, Tewkesbury and Cheltenham.', 'blog')
      + f'<section class="w"><div class="grid blog">{"".join(post_card(p) for p in POSTS)}</div></section>' + '<section class="w"><div id="soro-blog"></div><script src="https://app.trysoro.com/api/embed/78b2f95c-2568-4097-a261-055306c9f531" defer></script></section>' + CTA())

def latest_posts():
    return (f'<section class="w">{sec_head("From the blog", "Tips and <span class=gr>guides</span> for learners", "Straight answers on lessons, tests and costs.")}'
            f'<div class="grid blog">{"".join(post_card(p) for p in POSTS[:3])}</div><p class="rv" style="margin-top:22px"><a class="more" href="/blog/">Read all articles <span aria-hidden="true">→</span></a></p></section>')


# ----------------------------------------------------------------- QUICK BOOKING FORM + AREA PAGES
def qinp(i, l, t='text', ac='', ph='', req=True):
    return (f'<div class="fld"><label for="{i}">{l}</label><input id="{i}" name="{i}" type="{t}"{" required" if req else ""}'
            f'{(" autocomplete=%s" % ac) if ac else ""}{(" placeholder=%s" % chr(34) + ph + chr(34)) if ph else ""}><div class="er" aria-live="polite"></div></div>')
def qsel(i, l, opts, sel_=None):
    return f'<div class="fld"><label for="{i}">{l}</label><select id="{i}" name="{i}">' + ''.join(f'<option{" selected" if o == sel_ else ""}>{o}</option>' for o in opts) + '</select></div>'

def quick_form(src='home', area=None, h2='Book your first <span class=gr>lesson</span>'):
    where = f' in {area}' if area else ''
    return (f'<section class="w" id="book">{sec_head("Book online", h2, "Tell us a few details and we will call or message you back. First two lessons (2 hours): [[intro_p]].")}'
      f'<form class="gl rv qf" id="qf" data-src="{esc(src)}" novalidate><h3 style="font-size:1.4rem;margin:0 0 4px">Request your first lesson{where}</h3>'
      f'<p class="fine" style="margin:0 0 6px">Takes about 30 seconds. No email needed.</p>'
      f'<div class="fr">{qinp("qn","Full Name","text","name")}{qinp("qp","Phone Number","tel","tel")}</div>'
      f'<div class="fr">{qinp("qc","Your Postcode","text","postal-code","e.g. GL1 4LR")}{qsel("ql","Area",AREAS,area)}</div>'
      f'<div class="fr">{qsel("qt","Lesson type",["Manual","Automatic","Not sure yet"])}{qsel("qw","Best times",["Weekday daytime","Weekday evenings","Weekends","Flexible"])}</div>'
      '<div class="hp" aria-hidden="true"><label for="qweb">Leave this field empty</label><input id="qweb" name="qweb" type="text" tabindex="-1" autocomplete="off"></div>'
      f'<p id="qst" role="status" class="fine"></p><button class="btn p gold wide" type="submit">Request My First Lesson</button>'
      f'<p class="fine" style="text-align:center;margin-top:12px">Prefer to talk? Call <a href="tel:{PHONE_D}">{PHONE}</a> or <a href="{WA}" target="_blank" rel="noopener">message us on WhatsApp</a>.</p></form></section>')

AREA_INFO = {
 'Stroud': {
  'lead': 'AZ Driving School teaches manual and automatic lessons in Stroud and the surrounding area. Whether you are starting from scratch, switching instructor or rebuilding confidence after a break, every lesson is planned around you.',
  'points': [('Hills, bends and country lanes', 'Stroud and its valleys mean plenty of hills and narrow lanes. They are excellent practice for hill starts, clutch control and judging road width, and your instructor builds these skills up step by step.'),
             ('Manual or automatic', 'Learn in a manual car for a licence that covers both types, or choose automatic and focus on the road. Your instructor can talk you through which suits you.'),
             ('Lessons that fit your week', 'Tell us when you are free and we will plan lessons around work, study and family life.')],
  'faq': [('Do you teach driving lessons in Stroud?', 'Yes. AZ Driving School teaches manual and automatic driving lessons in Stroud, as well as Gloucester, Tewkesbury and Cheltenham.'),
          ('How much are driving lessons in Stroud?', 'A standard one-hour lesson is [[std_p]]. Your first two lessons (2 hours) are [[intro_p]]. The same prices apply in every area we cover.'),
          ('Can I learn in an automatic car in Stroud?', 'Yes, automatic and manual lessons are both available. Ask us about availability when you enquire.')]},
 'Tewkesbury': {
  'lead': 'AZ Driving School teaches manual and automatic lessons in Tewkesbury and the surrounding area. Friendly, patient instruction for complete beginners, returning drivers and anyone who wants to feel more confident behind the wheel.',
  'points': [('Town streets to faster roads', 'Tewkesbury has narrow town-centre streets as well as busier main roads, and the M5 is close by. That gives you a good mix of conditions to learn in, at a pace you are comfortable with.'),
             ('Motorway lessons available', 'Once you are ready, motorway lessons teach you to join, lane-change and exit calmly. They are also popular with newly qualified drivers.'),
             ('Flexible lesson times', 'Tell us what suits you and we will plan your lessons around your week.')],
  'faq': [('Do you teach driving lessons in Tewkesbury?', 'Yes. AZ Driving School teaches manual and automatic driving lessons in Tewkesbury, as well as Gloucester, Stroud and Cheltenham.'),
          ('How much are driving lessons in Tewkesbury?', 'A standard one-hour lesson is [[std_p]]. Your first two lessons (2 hours) are [[intro_p]]. The same prices apply in every area we cover.'),
          ('Do you offer motorway lessons near Tewkesbury?', 'Yes. Motorway lessons are available, so you can build confidence on faster roads with your instructor beside you.')]},
 'Cheltenham': {
  'lead': 'AZ Driving School teaches manual and automatic lessons in Cheltenham and the surrounding area, with friendly, patient instructors. From your very first lesson to a refresher after you pass, we plan every lesson around you.',
  'points': [('A busy town to learn in', 'Cheltenham has busy town-centre traffic, roundabouts and plenty of pedestrians. Your instructor builds up gradually, starting on quieter roads until you are ready for more.'),
             ('Manual, automatic and intensive', 'Choose manual or automatic, and ask about intensive lessons if you have a deadline. Your instructor will advise on what suits you.'),
             ('Lessons that fit your week', 'Tell us when you are free and we will plan lessons around work, study and family life.')],
  'faq': [('Do you teach driving lessons in Cheltenham?', 'Yes. AZ Driving School teaches manual and automatic driving lessons in Cheltenham, as well as Gloucester, Stroud and Tewkesbury.'),
          ('How much are driving lessons in Cheltenham?', 'A standard one-hour lesson is [[std_p]]. Your first two lessons (2 hours) are [[intro_p]]. The same prices apply in every area we cover.'),
          ('Do you offer intensive driving lessons in Cheltenham?', 'Intensive lessons are available for learners with a deadline. Please ask about availability when you enquire.')]},
}

def body_area(area):
    k = AREA_PAGE[area]; I = AREA_INFO[area]
    others = [x for x in AREAS if x != area]
    oth = ''.join(f'<a class="gl pe rv area" href="{L(AREA_PAGE[x]) if x in AREA_PAGE else "/driving-courses/"}">{PE}<span class="ico3d"><img src="/assets/areas/{ICON3D[x]}.webp" alt="" width="288" height="288" loading="lazy" decoding="async"></span><h3>Driving lessons in {x}</h3><p>Manual and automatic lessons from &pound;[[from]] per hour.</p><span class="more">{"See " + x + " lessons" if x in AREA_PAGE else "See our courses"} <span aria-hidden="true">&rarr;</span></span></a>' for x in others)
    faq = ''.join(f'<details class="gl rv"><summary>{q}</summary><p>{an}</p></details>' for q, an in I['faq'])
    strip = ('<section class="w rv"><div class="gl stats" style="text-align:center"><div class="st"><div class="big">&pound;[[from]]</div><span>Lessons from, per hour</span></div>'
             '<div class="st"><div class="big">2 hours</div><span>First two lessons: [[intro_p]]</span></div>'
             '<div class="st"><div class="big">15+</div><span>Years of experience</span></div></div></section>')
    return (head('Driving lessons', f'Driving Lessons in <span class="gr">{area}</span>', f'Manual and automatic lessons with friendly, patient instructors in {area}.', k)
      + f'<section class="w rv"><div class="gl prose"><p>{I["lead"]}</p><p>Our first two lessons (2 hours) are [[intro_p]], so you can meet your instructor and see how you get on before committing. Prices are the same in every area we cover: see the <a href="/pricing/">pricing page</a> for every rate.</p></div></section>'
      + strip
      + f'<section class="w">{sec_head("Learning in " + area, f"Why learners in {area} <span class=gr>choose us</span>")}<div class="grid">{info(I["points"])}</div></section>'
      + f'<section class="w">{sec_head("Our lessons", f"Lessons available in <span class=gr>{area}</span>", "Choose the course that suits you. All of these can be booked in " + area + ".")}<div class="grid">{"".join(card(i) for i in (0, 1, 2))}</div><p class="rv" style="margin-top:22px"><a class="more" href="/driving-courses/">View all driving courses <span aria-hidden="true">&rarr;</span></a></p></section>'
      + quick_form('area-' + area.lower(), area)
      + reviews_block()
      + f'<section class="w">{sec_head("Questions", f"Driving lessons in <span class=gr>{area}</span>: quick answers")}<div class="faq">{faq}</div></section>'
      + f'<section class="w">{sec_head("Other areas", "We also teach in <span class=gr>these areas</span>")}<div class="grid">{oth}</div></section>'
      + CTA(f'Ready to start driving in {area}?', 'Call, WhatsApp or send an enquiry and we will help you choose the right lessons.'))

BODIES = {'your-driving-journey': lambda: JOURNEY.body_journey(PHONE, PHONE_D, WA, quote), 'videos': body_videos, 'best-driving-school-gloucester': body_best, 'privacy-policy': body_privacy, 'blog': body_blog, 'index': body_index, 'about-us': body_about, 'driving-courses': body_courses, 'driving-theory-test': body_theory,
          'success-stories': body_success, 'pricing': body_pricing, 'faqs': body_faqs, 'contact': body_contact,
          'driving-lessons-stroud': lambda: body_area('Stroud'), 'driving-lessons-tewkesbury': lambda: body_area('Tewkesbury'), 'driving-lessons-cheltenham': lambda: body_area('Cheltenham')}

# ----------------------------------------------------------------- SCHEMA
BIZ = {"@type": ["EducationalOrganization", "LocalBusiness"], "@id": BASE + "/#business", "name": "AZ Driving School", "alternateName": "AZ Driving",
 "description": "Manual and automatic driving lessons in Gloucester, Stroud, Tewkesbury and Cheltenham.", "url": BASE + "/", "telephone": PHONE_D, "email": EMAIL,
 "logo": {"@type": "ImageObject", "url": BASE + "/assets/icon-512.png", "width": 512, "height": 512}, "image": BASE + "/assets/og-image.jpg", "hasMap": MAPS, "priceRange": "[[range]] per hour",
 "address": {"@type": "PostalAddress", "streetAddress": "Diamond Jubilee Close", "addressLocality": "Gloucester", "postalCode": "GL1 4LR", "addressCountry": "GB"},
 "contactPoint": {"@type": "ContactPoint", "telephone": PHONE_D, "email": EMAIL, "contactType": "customer service"},
 "areaServed": [{"@type": "City", "name": a} for a in AREAS],
 "availableLanguage": "English", "currenciesAccepted": "GBP", "slogan": "Learn to Drive. Drive with Confidence.", "knowsAbout": ["Driving lessons", "Manual driving lessons", "Automatic driving lessons", "Pass Plus", "Motorway driving", "Driving theory test"]}

def ld(k, t, d):
    g = [BIZ]
    if k == 'index':
        g.append({"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/", "name": "AZ Driving School", "alternateName": ["AZ Driving", "AZ Driving School Gloucester"], "publisher": {"@id": BASE + "/#business"}, "inLanguage": "en-GB"})
        g.append({"@type": "ItemList", "@id": BASE + "/#navigation", "name": "Main navigation", "itemListElement": [{"@type": "SiteNavigationElement", "position": i + 1, "name": n, "url": U(u)} for i, (u, n) in enumerate(NAV)]})
        g[-2]["hasPart"] = None; g[-2].pop("hasPart")
    ty = {'about-us': 'AboutPage', 'contact': 'ContactPage', 'faqs': 'FAQPage', 'blog': 'CollectionPage'}.get(k, 'WebPage')
    if k == 'videos':
        g.append({"@type": "VideoObject", "@id": U(k) + "#video", "name": "AZ Driving School: Learn to Drive. Drive with Confidence.",
          "description": "A 30-second video about AZ Driving School: manual and automatic driving lessons, instructor training and test preparation in Gloucester, Stroud, Tewkesbury and Cheltenham.",
          "thumbnailUrl": [BASE + PROMO_POSTER], "uploadDate": TODAY + "T09:00:00+00:00", "duration": "PT30S", "contentUrl": BASE + PROMO,
          "inLanguage": "en-GB", "isFamilyFriendly": True, "publisher": {"@id": BASE + "/#business"}, "about": {"@id": BASE + "/#business"},
          "transcript": " ".join(t + " " + d for t, d in TRANSCRIPT)})
    pg = {"@type": ty, "@id": U(k) + "#page", "url": U(k), "name": t, "description": d, "inLanguage": "en-GB", "dateModified": TODAY, "isPartOf": {"@id": BASE + "/#website"}, "about": {"@id": BASE + "/#business"}, "publisher": {"@id": BASE + "/#business"}}
    if k == 'videos': pg["primaryImageOfPage"] = {"@type": "ImageObject", "url": BASE + PROMO_POSTER}; pg["video"] = {"@id": U(k) + "#video"}
    if k != 'index': pg["breadcrumb"] = {"@id": U(k) + "#breadcrumb"}
    if k in PAGE_IMAGES: pg["primaryImageOfPage"] = {"@type": "ImageObject", "url": BASE + PAGE_IMAGES[k][0]}
    if k == 'faqs':
        pg["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, qs in FAQ for q, a in qs]
    g.append(pg)
    if k in AREA_KEYS:
        _ar = [x for x, y in AREA_PAGE.items() if y == k][0]
        g.append({"@type": "Service", "@id": U(k) + "#service", "name": _ar + " driving lessons", "serviceType": "Driving lessons", "provider": {"@id": BASE + "/#business"}, "areaServed": {"@type": "City", "name": _ar}, "url": U(k)})
        g.append({"@type": "FAQPage", "@id": U(k) + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": an}} for q, an in AREA_INFO[_ar]['faq']]})
    if k != 'index':
        g.append({"@type": "BreadcrumbList", "@id": U(k) + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"}, {"@type": "ListItem", "position": 2, "name": NAMES[k], "item": U(k)}]})
    if k == 'blog':
        g.append({"@type": "Blog", "@id": U('blog') + "#blog", "url": U('blog'), "name": "AZ Driving School Blog", "inLanguage": "en-GB", "publisher": {"@id": BASE + "/#business"},
          "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": BASE + "/blog/" + p['slug'] + "/", "datePublished": p.get('date', POST_DATE), "image": BASE + p['img']} for p in POSTS]})
    if k == 'pricing':
        for key, (area, std, items) in PRICES.items():
            g.append({"@type": "Service", "name": area + " driving lessons", "serviceType": "Driving lessons", "provider": {"@id": BASE + "/#business"},
              "areaServed": [{"@type": "City", "name": a} for a in AREAS],
              "hasOfferCatalog": {"@type": "OfferCatalog", "name": area + " driving lesson prices",
                "itemListElement": [{"@type": "Offer", "name": n, "price": str(p), "priceCurrency": "GBP", "description": h, "url": U('pricing'), "availability": "https://schema.org/InStock", "priceValidUntil": "2027-12-31", "seller": {"@id": BASE + "/#business"}, "itemOffered": {"@type": "Service", "name": n, "serviceType": "Driving lessons", "provider": {"@id": BASE + "/#business"}}} for n, p, h in items]}})
    if k == 'driving-courses':
        g.append({"@type": "ItemList", "name": "AZ Driving School courses", "itemListElement": [
          {"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": n, "description": dsc, "serviceType": "Driving lessons", "provider": {"@id": BASE + "/#business"}, "url": U('driving-courses') + '#' + slug(n)}}
          for i, (n, dsc, _) in enumerate(COURSES)]})
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

# ----------------------------------------------------------------- LAYOUT
def _css_min(c):
    c = re.sub(r'/\*.*?\*/', '', c, flags=re.S)
    return re.sub(r'\s*\n\s*', '', c).strip()
# CSS and JS are built into every page, so the site never depends on /style.css or /app.js loading
CSS_INLINE = _css_min(open('style.css', encoding='utf-8').read())
JS_INLINE = open('app.js', encoding='utf-8').read()
AZ_JS = 'window.AZ=' + json.dumps({'wa': WA_DIGITS, 'phone': PHONE, 'phoneD': PHONE_D, 'email': EMAIL}, separators=(',', ':')) + ';'

import base64
FAV32 = 'data:image/png;base64,' + base64.b64encode(open('assets/icon-32.png', 'rb').read()).decode()
def banner():
    b = CT['banner']
    if not b['enabled']: return ''
    link = ''
    if b['link_url'] and b['link_text']:
        ext = b['link_url'].startswith('https://') and not b['link_url'].startswith(BASE)
        link = f'<a class="ann-a" href="{esc(b["link_url"])}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{esc(b["link_text"])} <span aria-hidden="true">→</span></a>'
    return f'<aside class="w ann" role="note" aria-label="Announcement"><div class="ann-in"><i class="ann-dot" aria-hidden="true"></i><p>{esc(b["text"])}</p>{link}</div></aside>'

def page(k, t, d, body, robots='index,follow,max-image-preview:large,max-snippet:-1', canon=True, schema='', img='/assets/og-image.jpg', otype='website'):
    t, d = esc(t), esc(d)
    nv = ''.join(f'<a href="{L(u)}"{" class=on aria-current=page" if u == k else ""}>{n}</a>' for u, n in [('index', 'Home')] + NAV)
    nv += f'<div class="mc"><a class="btn" href="tel:{PHONE_D}">Call</a><a class="btn p" href="/contact/">Book Your Lesson</a></div>'
    ft = ''.join(f'<a href="{L(u)}">{n}</a>' for u, n in [('index', 'Home')] + NAV + EXTRA)
    ogdim = '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">' if img == '/assets/og-image.jpg' else ''
    og = (f'<meta property="og:type" content="{otype}"><meta property="og:site_name" content="AZ Driving School"><meta property="og:locale" content="en_GB">'
          f'<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{U(k)}">'
          f'<meta property="og:image" content="{BASE}{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
          f'<meta property="og:image:alt" content="AZ Driving School logo"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}">'
          f'<meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{BASE}{img}">') if canon else ''
    cn = f'<link rel="canonical" href="{U(k)}"><link rel="alternate" hreflang="en-GB" href="{U(k)}"><link rel="alternate" hreflang="x-default" href="{U(k)}">' if canon else ''
    sc = f'<script type="application/ld+json">{schema}</script>' if schema else ''
    pre = '<link rel="preload" as="image" href="/assets/logo-poster.webp" fetchpriority="high">' if k == 'index' else ''
    areas = ''.join(f'<a href="{L(AREA_PAGE[x]) if x in AREA_PAGE else "/driving-courses/"}">{x}</a>' for x in AREAS)
    wa_widget = ('<div class="wa" id="wa"><div class="wp" id="wp" role="dialog" aria-label="Chat with AZ Driving School on WhatsApp" hidden>'
      '<div class="wh"><img src="/assets/favicon.png" alt="" width="44" height="44" loading="lazy"><div><b>AZ Driving School</b><small>Chat on WhatsApp</small></div>'
      '<button class="wx" id="wx" aria-label="Close chat panel" type="button">×</button></div>'
      '<div class="wbd"><p class="wm">Hello! 👋 How can we help you with your driving lessons?</p><p class="wl">Choose a question to start:</p>'
      + ''.join(f'<a class="wq" href="{WA}?text={quote(m)}" target="_blank" rel="noopener">{q}<span aria-hidden="true">→</span></a>' for q, m in FOOT_Q) +
      f'<a class="wgo" href="{WA}?text={quote("Hi AZ Driving School, I would like to ask about driving lessons.")}" target="_blank" rel="noopener">{WA_ICON}<span>Start chat on WhatsApp</span></a></div></div>'
      '<button class="wf" id="wf" type="button" aria-expanded="false" aria-controls="wp" aria-label="Chat with us on WhatsApp">' + WA_ICON + '<span class="wt">Chat with us</span></button></div>')
    return f'''<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><script>(function(d){{var h=d.documentElement,u=navigator.userAgent,c="js";try{{if(/iP(hone|ad|od)/.test(u)||/^((?!chrome|android|crios|fxios|edg).)*safari/i.test(u))c+=" nomix";if(!sessionStorage.getItem("azi")&&!matchMedia("(prefers-reduced-motion:reduce)").matches&&!/bot|crawl|spider|lighthouse/i.test(u)){{c+=" intro";setTimeout(function(){{h.classList.remove("intro")}},9000)}}}}catch(e){{}}h.className=c}})(document);</script>
<title>{t}</title><meta name="description" content="{d}"><meta name="robots" content="{robots}">{cn}<meta name="theme-color" content="#0b1f4d"><meta name="author" content="AZ Driving School"><meta name="geo.region" content="GB-GLS"><meta name="geo.placename" content="Gloucester"><link rel="manifest" href="/site.webmanifest"><link rel="sitemap" type="application/xml" title="Sitemap" href="/sitemap.xml"><meta name="format-detection" content="telephone=no"><meta name="googlebot" content="index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1"><meta name="bingbot" content="index,follow,max-snippet:-1,max-image-preview:large"><meta name="color-scheme" content="light"><meta name="application-name" content="AZ Driving School"><meta name="apple-mobile-web-app-title" content="AZ Driving"><meta name="msapplication-TileColor" content="#0b1f4d"><link rel="alternate" type="text/plain" title="LLMs" href="/llms.txt">{og}
<link rel="icon" type="image/png" sizes="48x48" href="/assets/icon-48.png?v={V}"><link rel="icon" href="/favicon.ico?v={V}" sizes="any"><link rel="shortcut icon" href="/favicon.ico?v={V}"><link rel="icon" type="image/png" sizes="32x32" href="{FAV32}"><link rel="icon" type="image/png" sizes="96x96" href="/assets/icon-96.png?v={V}"><link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png?v={V}"><link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v={V}">{pre}<style>{CSS_INLINE}</style>
<!-- Google Search Console: add google-site-verification meta tag here --><!-- Bing Webmaster: add msvalidate.01 meta tag here --><!-- Google Analytics 4: add your gtag snippet (G-XXXXXXXXXX) here -->{sc}</head>
<body><div id="intro"><div class="ib" aria-hidden="true"><video id="iv" muted playsinline preload="auto" poster="/assets/logo-poster.webp" width="720" height="428"></video><i class="ibar"></i></div><button class="is" type="button">Skip</button></div><script>/iP(hone|ad|od)/.test(navigator.userAgent)&&document.documentElement.classList.remove("intro");setTimeout(document.documentElement.classList.remove.bind(document.documentElement.classList,"intro"),5000);if(document.documentElement.classList.contains("intro")){{var iv=document.getElementById("iv");iv.muted=true;iv.defaultMuted=true;iv.src=iv.canPlayType("video/mp4")?"/assets/logo-animated.mp4":"/assets/logo-animated.webm";var ip=iv.play();if(ip&&ip.catch)ip.catch(function(){{}})}}</script><svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="lg" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="2" seed="7" result="n"/><feGaussianBlur in="n" stdDeviation="1.2" result="nb"/><feDisplacementMap in="SourceGraphic" in2="nb" scale="14" xChannelSelector="R" yChannelSelector="G"/></filter></svg><a class="skip" href="#main">Skip to content</a><div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div><canvas id="sp" aria-hidden="true"></canvas><div id="pb" aria-hidden="true"></div>
<header class="top"><nav id="nav" aria-label="Main"><a class="lg" href="/" aria-label="AZ Driving School home"><img src="/assets/logo.webp" alt="AZ Driving School" width="67" height="34"></a><div class="ln" id="ln">{nv}</div><a class="btn p nb" href="/contact/">Book Your Lesson</a><button class="bg" id="bg" aria-label="Menu" aria-expanded="false" aria-controls="ln"><span></span><span></span></button></nav></header>
<main id="main">{banner()}{body}</main>
<footer><div class="w fg"><div><img class="fl" src="/assets/logo.webp" alt="" width="120" height="61" loading="lazy"><p>Friendly, professional driving lessons in Gloucester, Stroud, Tewkesbury and Cheltenham. Manual and automatic, beginner to refresher.</p><div class="fcta"><a class="btn p fb1" href="/contact/">Book Your First Lesson</a><a class="btn fb2" href="tel:{PHONE_D}">Call us</a></div></div>
<div><h3>Quick links</h3><div class="fqk">{ft}</div></div><div><h3>Areas</h3>{areas}<a class="fpr" href="/pricing/">Lesson prices →</a></div>
<div><h3>Contact</h3><a class="fc" href="tel:{PHONE_D}">{ico("phone")}<span>{PHONE}</span></a><a class="fc" href="{WA}" target="_blank" rel="noopener">{ico("wa")}<span>WhatsApp</span></a><a class="fc" href="mailto:{EMAIL}">{ico("mail")}<span>{EMAIL}</span></a><a class="fc" href="{MAPS}" target="_blank" rel="noopener">{ico("pin")}<span>{ADDR}</span></a></div></div>
<div class="w fb"><span>© 2026 AZ Driving School. All rights reserved.</span><span class="fr"><a class="sm" href="/privacy-policy/">Privacy</a><a class="sm" href="/sitemap/">Sitemap</a><a class="pw" href="https://usamabuilds.com/" target="_blank" rel="noopener">Powered by <b>usamabuilds.com</b><span aria-hidden="true">↗</span></a><a class="tp" href="#main" aria-label="Back to top">↑</a></span></div></footer>
{wa_widget}
<div class="dock" aria-label="Quick contact"><a href="tel:{PHONE_D}">Call</a><a class="bk" href="/contact/">Book Your Lesson</a></div>
<script>{AZ_JS}{JS_INLINE}</script></body></html>'''

import re as _re
_ASSET_VER = {}
def _av(m):
    p = m.group(1)
    if p not in _ASSET_VER:
        _ASSET_VER[p] = _hl.md5(open('.' + p, 'rb').read() + SALT).hexdigest()[:8] if os.path.exists('.' + p) else ''
    return p + ('?v=' + _ASSET_VER[p] if _ASSET_VER[p] else '')
def version_assets(s):
    # every quoted /assets/... URL gets ?v=<content hash>, so a replaced file is never served from a stale 1-year cache
    return _re.sub(r'(?<=["\'(=])(/assets/[\w./-]+\.(?:webp|png|jpe?g|mp4|webm|svg|gif))(?![\w?])', _av, s)

def write(path, s):
    s = fill(s)
    if path.endswith('.html'):
        s = re.sub(r'<img (?![^>]*decoding=)', '<img decoding="async" ', s)
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    if path.endswith('.html'): s = version_assets(s)
    open(path, 'w', encoding='utf-8').write(s)

# ----------------------------------------------------------------- BUILD
for old in glob.glob('*.html'):
    if old.startswith('google'): continue  # keep Google Search Console verification file
    os.remove(old)
OFFICIAL = [('https://www.gov.uk/apply-first-provisional-driving-licence', 'Apply for a provisional licence'),
            ('https://www.gov.uk/book-theory-test', 'Book your theory test'),
            ('https://www.gov.uk/book-driving-test', 'Book your practical test'),
            ('https://www.gov.uk/change-driving-test', 'Change or cancel a test'),
            ('https://www.gov.uk/guidance/the-highway-code', 'The Highway Code')]
OFFICIAL_ON = {'driving-theory-test', 'faqs', 'pricing', 'blog', 'driving-courses'}  # pages that show the official GOV.UK links
def official():
    return ('<section class="w rv"><div class="rel"><b>Official GOV.UK links:</b> '
            + ''.join(f'<a href="{u}" target="_blank" rel="noopener">{lbl}</a>' for u, lbl in OFFICIAL) + '</div></section>')
for k, (t, d) in PAGES.items():
    b = BODIES[k]()
    if k in OFFICIAL_ON: b += official()
    if k in RELATED:
        b += ('<section class="w rv"><div class="rel"><b>Related:</b> ' + ''.join(f'<a href="{L(x)}">{lbl}</a>' for x, lbl in RELATED[k]) + '</div>'
              + (f'<p class="fine">Page last updated: {TODAY_H}.</p>' if k in UPDATED else '') + '</section>')
    write('index.html' if k == 'index' else f'{k}/index.html', page(k, t, d, b, schema=ld(k, t, d), **({'img': PROMO_POSTER, 'otype': 'video.other'} if k == 'videos' else {})))
# ---- blog posts
def wc(h): return len(re.sub(r'<[^>]+>', ' ', h).split())
def post_ld(p, t, d):
    u = f"{BASE}/blog/{p['slug']}/"; dt = p.get('date', POST_DATE)
    g = [BIZ, {"@type": "BlogPosting", "@id": u + "#article", "headline": p['title'], "description": d, "url": u, "mainEntityOfPage": {"@type": "WebPage", "@id": u},
      "image": [BASE + p['img']], "datePublished": dt, "dateModified": dt, "inLanguage": "en-GB", "articleSection": p['tag'], "wordCount": wc(p['body']),
      "author": {"@id": BASE + "/#business"}, "publisher": {"@id": BASE + "/#business"}, "isPartOf": {"@id": U('blog') + "#blog"},
      "about": {"@id": BASE + "/#business"}},
      {"@type": "BreadcrumbList", "@id": u + "#breadcrumb", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": U('blog')}, {"@type": "ListItem", "position": 3, "name": p['title'], "item": u}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
BYSLUG = {p['slug']: p for p in POSTS}
for p in POSTS:
    p.setdefault('date', POST_DATE)
    key = 'blog/' + p['slug']
    NAMES[key] = p['title']
    rel = ''.join(f'<a class="rl" href="/blog/{x}/">{BYSLUG[x]["title"]}</a>' for x in p['related'])
    body = (f'<nav class="cr w" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Blog</a></li><li aria-current="page">{esc(p["title"])}</li></ol></nav>'
      f'<article class="w post"><header class="ph"><span class="eyebrow">{p["tag"]}</span><h1>{p["title"]}</h1>'
      f'<p class="fine">By AZ Driving School &middot; <time datetime="{p["date"]}">{fmt_date(p["date"])}</time> &middot; {p["mins"]} min read</p></header>'
      f'<img class="hero-img" src="{p["img"]}" alt="{esc(p["title"])}" width="420" height="236" fetchpriority="high">'
      f'<div class="gl prose">{p["body"]}</div></article>'
      f'<section class="w rv"><div class="sh"><span class="eyebrow">Keep reading</span><h2>More <span class="gr">guides</span></h2></div><div class="relposts">{rel}</div></section>'
      + CTA('Ready to Start Driving?', 'Call, WhatsApp or send an enquiry and we will help you choose the right lessons in Gloucester, Stroud, Tewkesbury or Cheltenham.'))
    write(f'blog/{p["slug"]}/index.html', page(key, p['seo'], p['desc'], body, schema=post_ld(p, p['seo'], p['desc']), img=p['img'], otype='article'))
write('404.html', page('404', 'Page not found | AZ Driving School', 'Sorry, we could not find that page.',
  '<section class="w" style="padding:110px 20px;text-align:center"><div class="gl cta"><h1>404</h1><p>Sorry, we could not find that page.</p><div class="row c"><a class="btn p" href="/">Back to home</a><a class="btn" href="/contact/">Contact us</a></div></div></section>',
  robots='noindex,follow', canon=False))

def sm_img(k):
    imgs = PAGE_IMAGES.get(k, [])
    if k.startswith('blog/'): imgs = [BYSLUG[k[5:]]['img']]
    return ''.join(f'<image:image><image:loc>{BASE}{u}</image:loc></image:image>' for u in imgs)
NAMES['sitemap'] = 'Sitemap'
SM_T, SM_D = 'Sitemap | AZ Driving School Gloucester', 'Every page on the AZ Driving School website: courses, prices, theory test help, FAQs and contact details for Gloucester, Stroud, Tewkesbury and Cheltenham.'
sm_body = ('<section class="w"><div class="gl"><span class="eyebrow">Sitemap</span><h1>Site<span class="gr">map</span></h1><p class="lead">Every page on our website in one place.</p><ul class="al smp">'
  + ''.join(f'<li><a href="{L(k)}"><b>{NAMES[k]}</b></a> <span class="fine">- {PAGES[k][1]}</span></li>' for k in PAGES) + ''.join(f'<li><a href="/blog/{p["slug"]}/"><b>{p["title"]}</b></a> <span class="fine">- {p["desc"]}</span></li>' for p in POSTS) + '</ul></div></section>')
write('sitemap/index.html', page('sitemap', SM_T, SM_D, sm_body, schema=ld('sitemap', SM_T, SM_D)))
ALL = list(PAGES) + ['blog/' + p['slug'] for p in POSTS] + ['sitemap']
def sm_vid(k):
    if k != 'videos': return ''
    return (f'<video:video><video:thumbnail_loc>{BASE}{PROMO_POSTER}</video:thumbnail_loc><video:title>AZ Driving School: Learn to Drive. Drive with Confidence.</video:title>'
            f'<video:description>A 30-second video about AZ Driving School: manual and automatic driving lessons, instructor training and test preparation in Gloucester, Stroud, Tewkesbury and Cheltenham.</video:description>'
            f'<video:content_loc>{BASE}{PROMO}</video:content_loc><video:duration>30</video:duration><video:publication_date>{TODAY}</video:publication_date><video:family_friendly>yes</video:family_friendly></video:video>')
def sm_alt(k): return f'<xhtml:link rel="alternate" hreflang="en-GB" href="{U(k)}"/><xhtml:link rel="alternate" hreflang="x-default" href="{U(k)}"/>'
def pri(k): return "1.0" if k == "index" else ("0.8" if k in ("blog", "videos", "best-driving-school-gloucester") or k.startswith("blog/") else "0.9" if k in ("driving-courses", "pricing", "contact") else ("0.2" if k in ("sitemap", "privacy-policy") else "0.7"))
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?><?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">'
  + ''.join(f'<url><loc>{U(k)}</loc>{sm_alt(k)}<lastmod>{TODAY}</lastmod><changefreq>{"weekly" if k in ("index","pricing") else "monthly"}</changefreq><priority>{pri(k)}</priority>{sm_img(k)}{sm_vid(k)}</url>' for k in ALL) + '</urlset>')
write('sitemap.xsl', '<?xml version="1.0" encoding="UTF-8"?><xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9"><xsl:output method="html" encoding="UTF-8"/><xsl:template match="/"><html lang="en-GB"><head><meta charset="utf-8"/><meta name="robots" content="noindex"/><title>XML Sitemap | AZ Driving School</title><style>body{font:16px/1.6 -apple-system,Segoe UI,Arial,sans-serif;background:#f5f3ec;color:#0a1a40;margin:0;padding:32px}main{max-width:860px;margin:auto;background:#fff;border-radius:20px;padding:28px;box-shadow:0 20px 50px -20px rgba(11,31,77,.3)}h1{color:#0b1f4d;margin-top:0}a{color:#1f4fb5}li{padding:6px 0;border-bottom:1px solid #eee}small{color:#667}</style></head><body><main><h1>AZ Driving School - XML Sitemap</h1><p>This sitemap helps search engines find every page.</p><ul><xsl:for-each select="s:urlset/s:url"><li><a href="{s:loc}"><xsl:value-of select="s:loc"/></a> <small>updated <xsl:value-of select="s:lastmod"/></small></li></xsl:for-each></ul></main></body></html></xsl:template></xsl:stylesheet>')
write('robots.txt', f"""# AZ Driving School
User-agent: *
Allow: /
Disallow: /404.html
Disallow: /api/

# AI / answer-engine crawlers are welcome to read the public pages
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /

Sitemap: {BASE}/sitemap.xml
""")
write('site.webmanifest', json.dumps({"name": "AZ Driving School", "short_name": "AZ Driving", "description": "Manual and automatic driving lessons in Gloucester, Stroud, Tewkesbury and Cheltenham.", "start_url": "/", "scope": "/", "display": "browser", "lang": "en-GB", "background_color": "#f5f3ec", "theme_color": "#0b1f4d", "icons": [{"src": "/assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"}, {"src": "/assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"}, {"src": "/assets/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=1))
write('llms.txt', f"""# AZ Driving School
> Friendly, professional manual and automatic driving lessons in Gloucester, Stroud, Tewkesbury and Cheltenham (UK). Beginner, intensive, refresher, motorway, Pass Plus and eco driving courses. First two lessons (2 hours): [[intro_p]].

Contact: {PHONE} (call or WhatsApp) | {EMAIL} | {ADDR}

## Pages
""" + ''.join(f'- [{NAMES[k]}]({U(k)}): {PAGES[k][1]}\n' for k in PAGES) + '\n## Blog\n' + ''.join(f'- [{p["title"]}]({BASE}/blog/{p["slug"]}/): {p["desc"]}\n' for p in POSTS) + f"""
## Sitemap
- [XML sitemap]({BASE}/sitemap.xml)
- [HTML sitemap]({BASE}/sitemap/)
""")
write('.well-known/security.txt', f'Contact: mailto:{EMAIL}\nExpires: 2027-11-09T00:00:00.000Z\nPreferred-Languages: en\nCanonical: {BASE}/.well-known/security.txt\n')
write('content-version.json', json.dumps({'rev': CONTENT_REV, 'updated': TODAY}))
IKEY = 'a7c3e91d5b2f48e6a0d4c8f1b3e57290'
write(IKEY + '.txt', IKEY)
write('humans.txt', '/* TEAM */\nSchool: AZ Driving School, Gloucester, UK\nContact: ' + EMAIL + '\n\n/* SITE */\nLanguage: English (UK)\nBuilt as a fast static site with clean URLs.\n')
write('_redirects', '\n'.join([f'/{k}.html /{k}/ 301' for k in PAGES if k != 'index'] + ['/index.html / 301', '/home / 301', '/home/ / 301']) + '\n')
write('_headers', '/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()\n  Strict-Transport-Security: max-age=31536000; includeSubDomains; preload\n  Cross-Origin-Opener-Policy: same-origin-allow-popups\n  Cache-Control: public, max-age=0, must-revalidate\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/style.css\n  Cache-Control: public, max-age=31536000, immutable\n/app.js\n  Cache-Control: public, max-age=31536000, immutable\n/sitemap.xml\n  Content-Type: application/xml; charset=utf-8\n  Cache-Control: public, max-age=3600\n/robots.txt\n  Cache-Control: public, max-age=3600\n/llms.txt\n  Content-Type: text/plain; charset=utf-8\n/site.webmanifest\n  Content-Type: application/manifest+json\n')
# ---- Vercel ----
_sec = [{"key": "X-Content-Type-Options", "value": "nosniff"}, {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"}, {"key": "X-Frame-Options", "value": "SAMEORIGIN"},
        {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), interest-cohort=()"}, {"key": "Strict-Transport-Security", "value": "max-age=31536000; includeSubDomains; preload"},
        {"key": "Cross-Origin-Opener-Policy", "value": "same-origin-allow-popups"}]
_imm = [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]
_vc = {"$schema": "https://openapi.vercel.sh/vercel.json", "cleanUrls": True, "trailingSlash": True,
  "outputDirectory": ".", "buildCommand": "python3 build.py && rm -rf build.py blog_data.py dev-server.js README.txt _headers _redirects __pycache__",
  "rewrites": [{"source": "/api/contact/", "destination": "/api/contact"}, {"source": "/api/admin/", "destination": "/api/admin"}],
  "redirects": [{"source": "/:path*", "has": [{"type": "host", "value": "www.azdriving.co.uk"}], "destination": "https://azdriving.co.uk/:path*", "permanent": True}] + [{"source": f"/{k}.html", "destination": f"/{k}/", "permanent": True} for k in PAGES if k != 'index']
    + [{"source": "/index.html", "destination": "/", "permanent": True}, {"source": "/home", "destination": "/", "permanent": True}, {"source": "/home/", "destination": "/", "permanent": True}],
  "headers": [{"source": "/(.*)", "headers": _sec},
    {"source": "/" + ADMIN_DIR + "/(.*)", "headers": [{"key": "Cache-Control", "value": "no-store"}, {"key": "X-Robots-Tag", "value": "noindex, nofollow, noarchive"}, {"key": "Referrer-Policy", "value": "no-referrer"},
      {"key": "Content-Security-Policy", "value": "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"}]},
    {"source": "/content-version.json", "headers": [{"key": "Cache-Control", "value": "no-store"}, {"key": "X-Robots-Tag", "value": "noindex"}]},
    {"source": "/content.json", "headers": [{"key": "Cache-Control", "value": "no-store"}, {"key": "X-Robots-Tag", "value": "noindex"}]},
    {"source": "/assets/(.*)", "headers": _imm},
    {"source": "/assets/video/(.*)", "headers": [{"key": "Accept-Ranges", "value": "bytes"}, {"key": "Cache-Control", "value": "public, max-age=86400, must-revalidate"}]},
    {"source": "/style.css", "headers": _imm}, {"source": "/app.js", "headers": _imm},
    {"source": "/sitemap.xml", "headers": [{"key": "Content-Type", "value": "application/xml; charset=utf-8"}, {"key": "Cache-Control", "value": "public, max-age=3600"}]},
    {"source": "/sitemap.xsl", "headers": [{"key": "Content-Type", "value": "application/xslt+xml; charset=utf-8"}]},
    {"source": "/favicon.ico", "headers": [{"key": "Cache-Control", "value": "public, max-age=86400"}]}, {"source": "/robots.txt", "headers": [{"key": "Cache-Control", "value": "public, max-age=3600"}]},
    {"source": "/llms.txt", "headers": [{"key": "Content-Type", "value": "text/plain; charset=utf-8"}]},
    {"source": "/site.webmanifest", "headers": [{"key": "Content-Type", "value": "application/manifest+json; charset=utf-8"}]}]}
write('vercel.json', json.dumps(_vc, indent=2) + '\n')
write('.vercelignore', '.env.local\n__pycache__\n*.zip\n.DS_Store\n')
write('.gitattributes', '*.mp4 binary\n*.webm binary\n*.webp binary\n*.png binary\n*.jpg binary\n*.ico binary\n')
write('.gitignore', '__pycache__/\n.DS_Store\n.vercel\n.env.local\n')
print('built', len(PAGES) + 2, 'pages')

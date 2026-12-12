# -*- coding: utf-8 -*-
"""Blog content for AZ Driving School. Edit here, then run: python3 build.py
Each post: slug, title (h1), seo (title tag), desc (meta description), img, date, mins, excerpt, tag, body (HTML), related (slugs).
Facts are taken from GOV.UK / DVSA guidance and the school's own price list. Fees can change, so posts point readers to GOV.UK."""

DATE = '2026-11-12'

POSTS = [
 dict(
  slug='how-many-driving-lessons-do-you-need',
  title='How Many Driving Lessons Do You Need to Pass?',
  seo='How Many Driving Lessons Do You Need to Pass? ([[year]])',
  desc='How many driving lessons will you need to pass your test? What the DVSA average means, what changes it, and how to plan your lessons in Gloucester.',
  img='/assets/courses/course-4.webp', tag='Learning to drive', mins=5,
  excerpt='The honest answer to the question every learner asks, and what actually changes the number.',
  related=['cost-of-learning-to-drive', 'nervous-learner-driver-tips', 'driving-test-day-what-to-expect'],
  body='''<p>It is the first question almost every new learner asks, and the honest answer is: it depends. Nobody can promise an exact number before you have sat behind the wheel, but there are useful guidelines and a few things that genuinely change how many lessons you will need.</p>
<h2>What the DVSA says</h2>
<p>The DVSA, the government agency that runs the driving test, has said that learners need around 45 hours of lessons with a professional instructor, plus about 22 hours of practice with family or friends. That is an average across many learners. Some pass with far fewer hours, and others need more. Treat it as a planning figure, not a target.</p>
<h2>What changes the number of lessons</h2>
<ul>
<li><b>Your starting point.</b> A complete beginner has more to learn than someone who has driven abroad or is returning after a break. If you have driven before, a <a href="/driving-courses/">refresher course</a> may be a better fit.</li>
<li><b>How often you have lessons.</b> One lesson a week works well for many people, but long gaps mean you spend the start of each lesson remembering what you did last time. Two shorter lessons a week can build skills faster.</li>
<li><b>Private practice.</b> Extra practice between lessons, in a car you are insured to drive, makes a big difference. Ask your instructor what to practise next.</li>
<li><b>Confidence.</b> Nerves are normal. Calm, steady progress beats rushing. Our guide on <a href="/blog/nervous-learner-driver-tips/">feeling calmer behind the wheel</a> may help.</li>
<li><b>Where you drive.</b> Busy junctions, roundabouts and dual carriageways take practice. Learning in the area where you will take your test helps.</li>
<li><b>Manual or automatic.</b> Many learners find automatics easier at first because there is no clutch to master. See <a href="/blog/manual-or-automatic-driving-lessons/">manual or automatic: which should you choose?</a></li>
</ul>
<h2>How do you know you are ready for the test?</h2>
<p>Your instructor will tell you honestly. Signs you are close include driving without prompts from your instructor, handling unfamiliar roads calmly, making good decisions at junctions and roundabouts, and carrying out your reversing manoeuvres smoothly. If you are making the same mistakes every lesson, a little more practice is better than booking a test too early.</p>
<h2>Plan, but stay flexible</h2>
<p>A good way to plan is to book a first block, check your progress with your instructor after a few lessons, then decide the next steps together. Our <a href="/pricing/">block bookings</a> can save money compared with paying lesson by lesson, and you can book your <a href="/driving-theory-test/">theory test</a> early so it is out of the way.</p>
<p>Not sure where to start? <a href="/contact/">Send us an enquiry</a> and we will recommend a sensible plan for your situation.</p>'''),

 dict(
  slug='manual-or-automatic-driving-lessons',
  title='Manual or Automatic Driving Lessons: Which Should You Choose?',
  seo='Manual or Automatic Lessons? Pros, Cons & Costs Compared',
  desc='Manual or automatic driving lessons? Compare the licence you earn, learning curve, cost and who each suits, then choose with confidence in Gloucester.',
  img='/assets/courses/course-2.webp', tag='Choosing lessons', mins=5,
  excerpt='A plain comparison of manual and automatic lessons, and the licence rules that matter.',
  related=['how-many-driving-lessons-do-you-need', 'cost-of-learning-to-drive', 'motorway-lessons-and-pass-plus'],
  body='''<p>One of the first decisions you will make is whether to learn in a manual or an automatic car. Both are good routes to a full licence. The difference is mainly about the licence you end up with and how you want to drive in future.</p>
<h2>The licence rule that matters</h2>
<p>If you pass your test in a <b>manual</b> car, you get a full licence that lets you drive both manual and automatic cars. If you pass in an <b>automatic</b> car, your licence is for automatic cars only. You can take a manual test later to remove that restriction.</p>
<h2>Manual lessons</h2>
<p>You will learn to use a clutch and gears as well as steering, braking and observation. That is more to coordinate at first, but it gives you the most flexibility afterwards, including borrowing or buying any type of car and often a wider choice of used cars.</p>
<ul>
<li>Best if you want the widest choice of cars and the most flexible licence.</li>
<li>Often takes more lessons for the first few weeks while you learn clutch control.</li>
</ul>
<h2>Automatic lessons</h2>
<p>With no clutch or gears to change, you can focus on road positioning, hazards and junctions from the start. Many nervous learners find this less stressful. Electric and hybrid cars are automatic, and automatics are increasingly common.</p>
<ul>
<li>Best if you want to concentrate on road skills, or you expect to drive automatic or electric cars.</li>
<li>Your licence will be limited to automatic cars unless you later pass a manual test.</li>
</ul>
<h2>Which is quicker or cheaper?</h2>
<p>Learners often find automatics easier to pick up, which can reduce the number of lessons, but everyone is different and we do not promise a set number. Lesson prices may differ by course and area, so check our <a href="/pricing/">pricing page</a>.</p>
<h2>How to decide</h2>
<ol>
<li>Think about the car you expect to drive after you pass.</li>
<li>Consider how confident you feel. If you are very nervous, an automatic can be a calmer start.</li>
<li>Ask about trying a lesson in each. Our <a href="/driving-courses/">manual and automatic courses</a> both suit complete beginners.</li>
</ol>
<p>Still unsure? <a href="/contact/">Contact us</a> and we will talk it through with no pressure. See also <a href="/faqs/">our FAQs</a>.</p>'''),

 dict(
  slug='driving-test-day-what-to-expect',
  title='Practical Driving Test: What to Expect on the Day',
  seo='Driving Test Day: What Happens, Step by Step ([[year]])',
  desc='What happens in the UK practical driving test: eyesight check, show me tell me, independent driving, manoeuvres, faults and what to bring on test day.',
  img='/assets/courses/course-5.webp', tag='Test day', mins=6,
  excerpt='From the eyesight check to the result, a clear walk-through of the car driving test.',
  related=['theory-test-tips', 'how-many-driving-lessons-do-you-need', 'nervous-learner-driver-tips'],
  body='''<p>Knowing what will happen on test day takes away a lot of the fear. Here is a plain guide to the UK car practical test, based on GOV.UK guidance. Always check the latest details on GOV.UK before your test.</p>
<h2>Before you set off</h2>
<p>Bring your photocard driving licence. The examiner will check your details and ask you to read a number plate from a distance of 20 metres (for a new-style plate). If you cannot read it, you will not be able to take the test.</p>
<h2>Show me, tell me</h2>
<p>You will be asked two vehicle safety questions. For the &ldquo;tell me&rdquo; question you explain how you would check something, such as the tyres or the brake lights. For the &ldquo;show me&rdquo; question you demonstrate it, usually while driving, for example how to clear the windscreen. A wrong answer is one minor fault, not an automatic fail, but your instructor can help you learn the answers well.</p>
<h2>The driving</h2>
<p>The test usually lasts about 40 minutes and includes general driving on a mix of roads. Expect:</p>
<ul>
<li><b>Independent driving</b> for around 20 minutes, where you follow directions from a sat nav or traffic signs.</li>
<li><b>One reversing manoeuvre</b>, such as parallel parking at the roadside, parking in a bay, or pulling up on the right and reversing for two car lengths.</li>
<li><b>An emergency stop</b>, which is asked on some tests.</li>
</ul>
<p>You are allowed to ask the examiner to repeat or clarify an instruction. Take your time, and do not worry if you make a small mistake; carry on calmly.</p>
<h2>How the test is marked</h2>
<p>You can make up to 15 driving faults (minors) and still pass. You will fail if you make 16 or more, or if you make a serious or dangerous fault. Examiners are looking for safe, confident driving, not perfection.</p>
<h2>How to prepare</h2>
<ul>
<li>Practise the roads and junction types used around your test centre with your instructor.</li>
<li>Do a mock test so the format feels familiar.</li>
<li>Get a good night&rsquo;s sleep and arrive early.</li>
<li>Have a warm-up lesson before the test if you can.</li>
</ul>
<p>If nerves are the main worry, read our tips on <a href="/blog/nervous-learner-driver-tips/">feeling calmer behind the wheel</a>. Ready to book lessons? See our <a href="/driving-courses/">courses</a> or <a href="/contact/">get in touch</a>.</p>'''),

 dict(
  slug='theory-test-tips',
  title='Theory Test Tips: How to Pass First Time',
  seo='Theory Test Tips: How to Pass First Time ([[year]] Guide)',
  desc='Practical UK car theory test tips: format, pass marks, hazard perception, how to revise, and why you should only book through GOV.UK.',
  img='/assets/courses/course-6.webp', tag='Theory test', mins=5,
  excerpt='The format, the pass marks and a revision plan that works, plus the booking trap to avoid.',
  related=['driving-test-day-what-to-expect', 'provisional-licence-guide', 'how-many-driving-lessons-do-you-need'],
  body='''<p>The theory test is the first big hurdle on the way to your licence, and it is very passable with a bit of steady preparation. Here is what it involves and how to get ready.</p>
<h2>The format</h2>
<p>The car theory test has two parts, taken in one sitting:</p>
<ul>
<li><b>Multiple choice:</b> 50 questions in 57 minutes. You need 43 out of 50 to pass. It includes a short case study with five questions.</li>
<li><b>Hazard perception:</b> 14 video clips with a pass mark of 44 out of 75.</li>
</ul>
<p>You must pass both parts in the same sitting. Your pass is valid for two years, so you need to pass your practical test within that time.</p>
<h2>Tips that work</h2>
<ol>
<li><b>Read the Highway Code.</b> It is free on GOV.UK and the questions are based on it. Little and often beats a last-minute cram.</li>
<li><b>Practise daily.</b> Ten or fifteen minutes a day helps answers stick. Try our free <a href="/driving-theory-test/">practice quiz</a> and use the official practice resources on GOV.UK.</li>
<li><b>Learn the road signs by shape and colour.</b> Triangles warn, circles give orders, rectangles inform.</li>
<li><b>Read each question twice.</b> Many marks are lost to rushing, and some questions ask what you should <em>not</em> do.</li>
<li><b>Use your lessons.</b> Noticing real hazards from the passenger seat or behind the wheel helps with hazard perception.</li>
<li><b>Practise the hazard clips.</b> You score for spotting a developing hazard early, so click when you see it start to develop. Do not click constantly, as that can score zero for the clip.</li>
<li><b>Take a mock test.</b> Time yourself so the real thing feels familiar.</li>
</ol>
<h2>Booking: use GOV.UK only</h2>
<p>The theory test is booked on the official GOV.UK service. At the time of writing the fee is &pound;[[fee_theory]]. Some unofficial websites add extra charges for the same booking, so always start from <a href="https://www.gov.uk/book-theory-test" target="_blank" rel="noopener">the official GOV.UK page</a>. If you do not pass, you can rebook after a short wait, so do not be discouraged.</p>
<p>Once your theory test is behind you, you can focus on the road. Browse our <a href="/driving-courses/">driving courses</a> or <a href="/contact/">book your first lesson</a>. Need a provisional licence first? See our <a href="/blog/provisional-licence-guide/">provisional licence guide</a>.</p>'''),

 dict(
  slug='cost-of-learning-to-drive',
  title='How Much Does It Cost to Learn to Drive in Gloucester?',
  seo='Cost of Learning to Drive in [[year]]: Full UK Price Breakdown',
  desc='What learning to drive costs in Gloucester: lessons from £[[from]] an hour, block discounts, provisional licence, theory and practical test fees explained.',
  img='/assets/courses/course-8.webp', tag='Costs', mins=5,
  excerpt='Lessons, block bookings and government fees, added up in plain English.',
  related=['how-many-driving-lessons-do-you-need', 'manual-or-automatic-driving-lessons', 'provisional-licence-guide'],
  body='''<p>Learning to drive is an investment, so it helps to know where the money goes. The total is made up of your lessons plus a small number of government fees. Here is how it adds up.</p>
<h2>1. Driving lessons</h2>
<p>Lessons are the biggest part of the cost, and the number you need varies from learner to learner (see <a href="/blog/how-many-driving-lessons-do-you-need/">how many lessons do you need?</a>). Our current prices are:</p>
<ul>
<li><b>Manual lessons:</b> from &pound;[[std_m]] an hour.</li>
<li><b>Automatic lessons:</b> from &pound;[[std_a]] an hour.</li>
<li><b>First two lessons (2 hours):</b> [[intro_p]], so you can meet your instructor and get started.</li>
<li><b>Block bookings:</b> buying lessons in blocks of 5 or 10 costs less than paying one lesson at a time.</li>
</ul>
<p>Always check our <a href="/pricing/">pricing page</a> for the latest rates, including Pass Plus, motorway and refresher lessons.</p>
<h2>2. Government fees</h2>
<p>At the time of writing, GOV.UK lists these fees:</p>
<ul>
<li><b>Provisional licence:</b> &pound;[[fee_prov]] online.</li>
<li><b>Theory test:</b> &pound;[[fee_theory]].</li>
<li><b>Practical test:</b> &pound;[[fee_wd]] on weekdays, &pound;[[fee_ev]] evenings, weekends and bank holidays.</li>
</ul>
<p>That is &pound;[[fee_total]] for a weekday practical test if everything goes first time. Fees can change, so confirm them on GOV.UK. Re-taking a test means paying the fee again.</p>
<h2>3. Extras to budget for</h2>
<ul>
<li>Using your instructor&rsquo;s car for the test, if charged.</li>
<li>Private practice insurance, if you practise in a family car.</li>
<li>Theory revision materials, though many good resources are free.</li>
</ul>
<h2>A simple way to estimate</h2>
<p>Multiply your expected number of lessons by the hourly rate, then add the government fees. As an example only, 30 hours of manual lessons at &pound;[[std_m]] is &pound;[[ex30]], plus &pound;[[fee_total]] in fees. Your own number will depend on your progress, so treat it as a rough guide.</p>
<h2>Ways to keep costs down</h2>
<ul>
<li>Choose block bookings for a lower price per hour.</li>
<li>Practise privately between lessons if you can.</li>
<li>Pass your theory test early and revise properly to avoid paying twice.</li>
<li>Only book your practical test when your instructor says you are ready.</li>
</ul>
<p>Want a clear quote for your situation? <a href="/contact/">Contact us</a> and we will explain the options.</p>'''),

 dict(
  slug='nervous-learner-driver-tips',
  title='Nervous About Driving? 7 Ways to Feel Calmer Behind the Wheel',
  seo='Nervous Learner Driver? 7 Tips to Feel Calmer | AZ Driving',
  desc='Feeling anxious about driving lessons or your test? Seven practical, supportive tips for nervous learner drivers, from pacing to breathing.',
  img='/assets/courses/course-1.webp', tag='Confidence', mins=4,
  excerpt='Feeling nervous is normal. These seven steps help you build confidence at your own pace.',
  related=['how-many-driving-lessons-do-you-need', 'manual-or-automatic-driving-lessons', 'driving-test-day-what-to-expect'],
  body='''<p>If the thought of driving makes your stomach flip, you are in good company. Many learners feel nervous, and many go on to become calm, confident drivers. These tips can help.</p>
<h2>1. Tell your instructor how you feel</h2>
<p>A good instructor adjusts the lesson to you. Say what worries you, whether it is junctions, roundabouts or other traffic, and agree a pace that feels manageable. You are always allowed to say &ldquo;I need a moment&rdquo;.</p>
<h2>2. Start in quiet places</h2>
<p>Quiet roads let you get used to the controls without pressure. Build up to busier roads step by step as your confidence grows.</p>
<h2>3. Consider an automatic</h2>
<p>With no clutch to manage, some nervous learners find an automatic car calmer to begin with. Read our comparison of <a href="/blog/manual-or-automatic-driving-lessons/">manual and automatic lessons</a>.</p>
<h2>4. Break skills into small steps</h2>
<p>Practise one thing at a time, such as moving off smoothly, then mirrors, then a roundabout. Small wins add up quickly.</p>
<h2>5. Slow your breathing</h2>
<p>Before you set off, take a few slow breaths in through the nose and out through the mouth. If you feel tense while driving, relax your grip on the wheel and drop your shoulders.</p>
<h2>6. Prepare, but do not over-rehearse</h2>
<p>Knowing the route type and what the test involves reduces fear of the unknown. Our guide to <a href="/blog/driving-test-day-what-to-expect/">what to expect on test day</a> explains each part. Get a good night&rsquo;s sleep and eat before lessons and tests.</p>
<h2>7. Be kind to yourself</h2>
<p>A stalled engine or a missed gear is part of learning, not a sign you cannot drive. Everyone makes mistakes, and every lesson builds experience.</p>
<p>If anxiety feels overwhelming or affects your daily life, it is worth speaking to your GP as well. When you are ready, <a href="/contact/">get in touch</a> and tell us what would help, or look at our <a href="/driving-courses/">beginner lessons</a>.</p>'''),

 dict(
  slug='provisional-licence-guide',
  title='How to Get Your Provisional Driving Licence',
  seo='How to Get a Provisional Licence in [[year]]: Step by Step',
  desc='Step by step guide to applying for your first UK provisional driving licence: age rules, what you need, the fee and what to do next.',
  img='/assets/courses/course-3.webp', tag='Getting started', mins=4,
  excerpt='Age rules, what you need and how to apply, so you can book your first lesson.',
  related=['theory-test-tips', 'cost-of-learning-to-drive', 'how-many-driving-lessons-do-you-need'],
  body='''<p>Before you can drive on the road, you need a provisional driving licence. It is simple to get if you have the right details ready. This guide follows GOV.UK; always apply through the official site.</p>
<h2>When can you apply?</h2>
<p>You can apply for a provisional licence from 15 years and 9 months old. You can usually start driving a car on your 17th birthday. If you receive the enhanced rate of the mobility part of Personal Independence Payment (PIP), you can drive from 16.</p>
<h2>What you need</h2>
<ul>
<li>Proof of identity, such as a valid passport.</li>
<li>Your National Insurance number, if you know it.</li>
<li>Your addresses for the last three years.</li>
<li>A way to pay the fee. At the time of writing it is &pound;[[fee_prov]] online.</li>
</ul>
<h2>How to apply</h2>
<ol>
<li>Go to the official GOV.UK page to apply for your first provisional driving licence.</li>
<li>Fill in your details and upload or confirm your identity.</li>
<li>Pay the fee and submit your application.</li>
<li>Wait for your photocard licence to arrive by post. Allow a couple of weeks and apply in good time.</li>
</ol>
<p>Be careful to use the official GOV.UK service. Unofficial sites may charge extra for the same application.</p>
<h2>Check your eyesight</h2>
<p>You must be able to read a number plate from 20 metres, with glasses or contact lenses if you wear them. You will also need to meet the legal medical requirements for driving, and you must tell the DVLA about any condition that could affect your driving.</p>
<h2>What to do next</h2>
<ol>
<li>Start your <a href="/driving-theory-test/">theory test</a> revision. You need your licence number to book it.</li>
<li>Book your <a href="/contact/">first lessons</a>. Our first two lessons (2 hours) are [[intro_p]], so you can meet your instructor.</li>
<li>Read our tips on <a href="/blog/theory-test-tips/">passing the theory test first time</a>.</li>
</ol>
<p>You must have your provisional licence with you whenever you drive as a learner. Questions? Check our <a href="/faqs/">FAQs</a> or <a href="/contact/">contact us</a>.</p>'''),

 dict(
  slug='motorway-lessons-and-pass-plus',
  title='Motorway Lessons and Pass Plus: Are They Worth It?',
  seo='Pass Plus & Motorway Lessons: Are They Worth It? ([[year]])',
  desc='Motorway lessons and Pass Plus explained: who they suit, what you learn, and how they build confidence after you pass your driving test.',
  img='/assets/courses/course-7.webp', tag='After you pass', mins=5,
  excerpt='Why many new drivers add motorway practice or Pass Plus once they have their licence.',
  related=['nervous-learner-driver-tips', 'cost-of-learning-to-drive', 'manual-or-automatic-driving-lessons'],
  body='''<p>Passing your test is a big achievement, but it is only the start of real-world driving. Many new drivers feel unsure about motorways, night driving or bad weather. Two options can help: motorway lessons and Pass Plus.</p>
<h2>Motorway lessons</h2>
<p>Learner drivers in England, Scotland and Wales can have lessons on motorways, but only with an approved driving instructor in a car fitted with dual controls. Motorway driving is not part of the standard driving test, so many people pass without ever having driven on one.</p>
<p>A motorway lesson typically covers joining and leaving safely, lane discipline, overtaking, keeping a safe following distance, reading the signs and signals, and what to do if something goes wrong. It is also useful as a <a href="/driving-courses/">refresher</a> if you passed a while ago and have avoided motorways since.</p>
<h2>Pass Plus</h2>
<p>Pass Plus is a practical training course for newly qualified drivers, run by approved instructors. It covers six modules: town driving, all-weather driving, out-of-town driving, night driving, dual carriageways and motorways. It is not a test, but you are assessed through the modules and receive a certificate on completion.</p>
<h2>Is it worth it?</h2>
<ul>
<li><b>Confidence:</b> structured practice in situations you may not have met before.</li>
<li><b>Safety:</b> new drivers benefit from extra supervised experience in challenging conditions.</li>
<li><b>Insurance:</b> some insurers may offer a discount to drivers who hold a Pass Plus certificate, but this varies and is not guaranteed. Ask your insurer before deciding.</li>
</ul>
<p>It may not be necessary for everyone, but if you feel unsure about driving alone in certain conditions, the extra training can be good value.</p>
<h2>Prices at AZ Driving School</h2>
<p>We offer Pass Plus and motorway and refresher lessons. See the current prices on our <a href="/pricing/">pricing page</a>, and read more about <a href="/driving-courses/">our courses</a>.</p>
<p>Not sure which suits you? <a href="/contact/">Send us an enquiry</a> and we will recommend the best option. If nerves are the issue, see <a href="/blog/nervous-learner-driver-tips/">our tips for feeling calmer behind the wheel</a>.</p>'''),

 dict(
  slug='how-to-book-your-driving-test',
  title='How to Book Your Driving Test: Step-by-Step Guide',
  seo='How to Book Your Driving Test in [[year]] (and Avoid Scams)',
  desc='How to book your practical driving test on GOV.UK: what you need, what it costs, how to avoid scam sites and when to book. A simple guide for UK learners.',
  img='/assets/courses/course-5.webp', tag='Test day', mins=5, date='2026-11-30',
  excerpt='Everything you need before you book, how much it costs and how to avoid paying too much.',
  related=['driving-test-day-what-to-expect', 'what-to-do-if-you-fail-your-driving-test', 'theory-test-tips'],
  body='''<p>Booking your practical driving test is exciting, but it is easy to get wrong if you do not know the rules. Here is how it works in Great Britain, step by step.</p>
<h2>What you need before you book</h2>
<ul>
<li>A valid <b>provisional driving licence</b> (see our <a href="/blog/provisional-licence-guide/">provisional licence guide</a>).</li>
<li>A <b>pass certificate for your theory test</b>. You must pass the <a href="/driving-theory-test/">theory test</a> first, and it is valid for two years. If it runs out, you have to take it again.</li>
<li>Your driving licence number and a payment card.</li>
<li>If you are using your instructor&rsquo;s car, the details they give you, so the test centre and car are right.</li>
</ul>
<h2>Book on GOV.UK only</h2>
<p>The only official place to book is the GOV.UK website. Some unofficial sites charge extra for the same booking, and some resell slots. Always check the web address ends in <b>gov.uk</b>. The test fee is &pound;[[fee_wd]] on a weekday and &pound;[[fee_ev]] on evenings, weekends and bank holidays, at the time of writing. Fees can change, so check GOV.UK before you pay.</p>
<h2>When should you book?</h2>
<p>Waiting times for tests can be long in some areas, so many learners book while they are still having lessons. The trick is to book a date you can realistically reach. Ask your instructor how many more lessons you need before you pick one. Booking too early can leave you rushed, and booking too late can mean a long wait once you are ready.</p>
<h2>Choosing a test centre</h2>
<p>You can choose the centre that suits you, but it helps to take your test where you have practised. Learning on the roads around your test centre means the junctions and roundabouts will feel familiar. We teach learners in <a href="/best-driving-school-gloucester/">Gloucester</a>, <a href="/driving-lessons-stroud/">Stroud</a>, <a href="/driving-lessons-tewkesbury/">Tewkesbury</a> and <a href="/driving-lessons-cheltenham/">Cheltenham</a>, and we can talk through the routes with you.</p>
<h2>Changing or cancelling</h2>
<p>If you need to move or cancel your test, you normally have to give at least 10 working days&rsquo; notice or you may lose your fee. GOV.UK also sets limits on how often a booking can be changed, so read the current rules before you rearrange.</p>
<h2>Check your nerves, not just your calendar</h2>
<p>Before test day, make sure you know what to expect. Our guide to <a href="/blog/driving-test-day-what-to-expect/">test day</a> explains the format. If you want an honest view of whether you are ready, <a href="/contact/">ask us</a> and we will tell you straight.</p>'''),

 dict(
  slug='driving-test-faults-and-fail-reasons',
  title='Driving Test Faults: The Most Common Reasons People Fail',
  seo='How Many Minors Can You Get? Driving Test Faults Explained',
  desc='How driving test faults work, how many you can make and the most common reasons learners fail, with practical tips to avoid them. UK practical test guide.',
  img='/assets/courses/course-3.webp', tag='Test day', mins=6, date='2026-11-30',
  excerpt='How faults are marked, how many you are allowed and the mistakes examiners see most often.',
  related=['driving-test-day-what-to-expect', 'show-me-tell-me-questions', 'what-to-do-if-you-fail-your-driving-test'],
  body='''<p>Nobody drives a perfect test. Understanding how the examiner marks you takes some of the fear away and shows you where to focus your practice.</p>
<h2>The three types of fault</h2>
<ul>
<li><b>Driving fault (minor):</b> not dangerous, but not correct. You can make some of these and still pass.</li>
<li><b>Serious fault:</b> something potentially dangerous.</li>
<li><b>Dangerous fault:</b> something that puts you, the examiner, the public or property in actual danger.</li>
</ul>
<h2>How many can you make?</h2>
<p>You pass if you have <b>15 or fewer driving faults</b> and <b>no serious or dangerous faults</b>. Sixteen or more driving faults is a fail, and so is a single serious or dangerous fault. Repeating the same minor fault can be marked as a serious one if it shows a habit.</p>
<h2>The mistakes examiners see most often</h2>
<ul>
<li><b>Observation at junctions.</b> Pulling out without looking properly both ways, especially at T-junctions and roundabouts.</li>
<li><b>Mirrors.</b> Not checking mirrors before signalling, changing speed or changing direction.</li>
<li><b>Positioning and lane discipline.</b> Drifting, or choosing the wrong lane at roundabouts.</li>
<li><b>Steering.</b> Turning too early or too late, or cutting corners.</li>
<li><b>Reverse parking.</b> Poor control or all-round observation during manoeuvres. See our <a href="/blog/driving-test-manoeuvres-guide/">manoeuvres guide</a>.</li>
<li><b>Speed.</b> Driving too fast for the road, or too slowly so you hold traffic up without reason.</li>
</ul>
<h2>How to reduce your faults</h2>
<ol>
<li>Practise junctions and roundabouts until you do them without prompts. Our <a href="/blog/roundabout-driving-tips/">roundabout tips</a> help.</li>
<li>Build the habit of <b>mirror, signal, manoeuvre</b> every time, not just when you think someone is watching.</li>
<li>Talk through what you see with your instructor so you start spotting hazards early.</li>
<li>Do mock tests in your test area so the routes feel familiar.</li>
</ol>
<h2>One mistake is not the end</h2>
<p>If you make a small error, forget it and keep driving. Examiners mark each moment on its own, and many learners pass with a few minor faults. If you do not pass first time, read <a href="/blog/what-to-do-if-you-fail-your-driving-test/">what to do next</a>. Want a mock test to see where you stand? <a href="/contact/">Get in touch</a>.</p>'''),

 dict(
  slug='show-me-tell-me-questions',
  title='Show Me Tell Me Questions: How They Work and How to Prepare',
  seo='Show Me Tell Me Questions ([[year]]): Easy Driving Test Guide',
  desc='How the show me tell me questions work on the UK driving test, what happens if you get one wrong and simple ways to learn the answers before test day.',
  img='/assets/courses/course-1.webp', tag='Test day', mins=4, date='2026-11-30',
  excerpt='Two short vehicle safety questions on every test. Here is how they work and how to learn them.',
  related=['driving-test-day-what-to-expect', 'driving-test-faults-and-fail-reasons', 'driving-test-manoeuvres-guide'],
  body='''<p>Every practical driving test includes vehicle safety questions, often called &ldquo;show me, tell me&rdquo; questions. They are not designed to trick you, and with a little revision they are some of the easiest marks of the test.</p>
<h2>How they work</h2>
<p>The examiner asks you <b>two questions</b>:</p>
<ul>
<li>One <b>&ldquo;tell me&rdquo;</b> question at the start, before you drive off. You answer it out loud.</li>
<li>One <b>&ldquo;show me&rdquo;</b> question while you are driving, such as showing how to use a control safely.</li>
</ul>
<p>A wrong answer to either one is normally marked as a single driving fault, which is far from a fail. The exception is if you lose control of the car while answering a show me question, which can be marked as a serious fault. That is why you should only do a show me task when it is safe.</p>
<h2>Examples of the type of question</h2>
<p>The full list of questions is published on GOV.UK. The sort of thing you may be asked includes:</p>
<ul>
<li>How you would check that the brakes are working before you set off.</li>
<li>How you would check the tyres have enough tread and are safe to use. The legal minimum tread depth for a car is 1.6mm.</li>
<li>Where you would find the recommended tyre pressures for your car.</li>
<li>How you would check the engine oil or coolant level.</li>
<li>How to use the demisters, wipers and washers to keep your windows clear.</li>
</ul>
<h2>How to prepare</h2>
<ol>
<li>Read through the full official list. It is short.</li>
<li>Practise with your instructor in the actual car you will use, so you know where each control is.</li>
<li>Say your answers out loud. Speaking them makes them stick.</li>
<li>Learn the &ldquo;show&rdquo; controls too: wipers, demisters, headlights and so on.</li>
</ol>
<p>We cover these in lessons as part of test preparation. Learn more about <a href="/driving-courses/">our courses</a>, or <a href="/contact/">contact us</a> to book.</p>'''),

 dict(
  slug='driving-test-manoeuvres-guide',
  title='Driving Test Manoeuvres: Parking, Reversing and Emergency Stops',
  seo='Driving Test Manoeuvres: Easy Parking & Reversing Guide',
  desc='A clear guide to the manoeuvres on the UK driving test: parallel park, bay park, pull up on the right and the emergency stop, with tips for each.',
  img='/assets/courses/course-8.webp', tag='Test skills', mins=6, date='2026-11-30',
  excerpt='The manoeuvres you can be asked to do, plus simple tips so they feel calm and controlled.',
  related=['driving-test-faults-and-fail-reasons', 'how-many-driving-lessons-do-you-need', 'driving-test-day-what-to-expect'],
  body='''<p>Manoeuvres worry many learners more than the open road. The good news is that they are slow, controlled skills, and they get easier with repetition. This guide explains what can come up on the test.</p>
<h2>What the examiner asks for</h2>
<p>On the test you will be asked to do <b>one</b> of these reversing manoeuvres:</p>
<ul>
<li><b>Parallel park at the side of the road</b>, reversing into a space behind a parked car.</li>
<li><b>Park in a bay</b>, either driving in and reversing out, or reversing in and driving out. This is usually done in a car park.</li>
<li><b>Pull up on the right, reverse for about two car lengths</b>, then rejoin the traffic.</li>
</ul>
<p>You may also be asked to do a <b>controlled (emergency) stop</b>. This is on around one in three tests, so you should always be ready for it.</p>
<h2>Tips that apply to all of them</h2>
<ul>
<li><b>Go slowly.</b> Use clutch or brake control to keep the car at walking pace. Speed makes mistakes bigger.</li>
<li><b>All-round observation.</b> Check all mirrors and your blind spots before and during the move, and be ready to stop for anyone approaching.</li>
<li><b>Stop and start again.</b> A short pause to think is fine. A hurried guess is not.</li>
<li><b>Use reference points.</b> Your instructor will show you where to look in your own car so you stop guessing.</li>
</ul>
<h2>Parallel parking</h2>
<p>Pull up level beside the car in front, check around, then reverse back with steering in stages. Aim to finish close to the kerb and straight in the space. Do not worry about being perfect, you only need to be safe and under control.</p>
<h2>Bay parking</h2>
<p>Choose your bay early, line the car up and take your time with steering. If you drive in, you will reverse out later, so keep checking for people walking behind you.</p>
<h2>The emergency stop</h2>
<p>When the examiner asks, check your mirrors, then brake firmly and promptly while keeping control and stopping safely. Remember to keep both hands on the wheel as far as possible, and wait for the examiner&rsquo;s instruction before moving off again.</p>
<h2>Practise little and often</h2>
<p>Short, regular manoeuvre practice with a good instructor beats long, tiring sessions. If this is a weak area, tell us and we will build it into your lessons. See <a href="/pricing/">our prices</a> or <a href="/contact/">get in touch</a>.</p>'''),

 dict(
  slug='roundabout-driving-tips',
  title='How to Drive Roundabouts: Lanes, Signals and Mini Roundabouts',
  seo='How to Drive Roundabouts: Lanes, Signals & Easy Tips',
  desc='How to approach and exit UK roundabouts with confidence: which lane to use, when to signal, giving way, mini roundabouts and common learner mistakes.',
  img='/assets/courses/course-4.webp', tag='Test skills', mins=5, date='2026-11-30',
  excerpt='A plain guide to lane choice, signalling and giving way, including mini roundabouts.',
  related=['driving-test-faults-and-fail-reasons', 'nervous-learner-driver-tips', 'how-many-driving-lessons-do-you-need'],
  body='''<p>Roundabouts keep traffic moving, but they confuse many learners because the right lane and signal change from one to the next. The rules are simple once you know them. The Highway Code covers them in rules 184 to 190.</p>
<h2>The basic rules</h2>
<ul>
<li><b>Give way to traffic coming from your right</b> unless signs or road markings say otherwise.</li>
<li>Look well ahead as you approach and choose your lane early.</li>
<li>Check your mirrors and adjust your speed before you reach the line.</li>
<li>Enter when there is a safe gap, not when you are hoping the other driver will wait.</li>
</ul>
<h2>Which lane?</h2>
<ul>
<li><b>Turning left:</b> approach in the left-hand lane, signal left, and stay in the left lane.</li>
<li><b>Going straight ahead:</b> normally use the left-hand lane, unless road markings or a queue tell you otherwise. Signal left after you pass the exit before yours.</li>
<li><b>Turning right (or going full circle):</b> approach in the right-hand lane, signal right, then signal left after you pass the exit before the one you want.</li>
</ul>
<p>Always follow the road markings and signs, because some larger roundabouts have their own lane layout.</p>
<h2>Mini roundabouts</h2>
<p>These have a small painted circle in the centre. The same rules apply: give way to traffic from the right and signal as you would on a larger roundabout. Pass round the central marking where you can, but larger vehicles may have to drive over it.</p>
<h2>Common learner mistakes</h2>
<ol>
<li>Entering too slowly and hesitating when there is a gap, or too fast and having to brake hard.</li>
<li>Choosing the wrong lane late and then cutting across.</li>
<li>Forgetting to signal on the way out.</li>
<li>Not watching the lane to the right when you are the one approaching.</li>
</ol>
<h2>Build confidence step by step</h2>
<p>Start with quiet, simple roundabouts and move on to busier ones as you improve. If they still feel stressful, read our tips on <a href="/blog/nervous-learner-driver-tips/">feeling calmer behind the wheel</a>. We teach in areas with a good variety of roundabouts, so you can practise on the type you will meet on test. <a href="/contact/">Contact us</a> to start lessons.</p>'''),

 dict(
  slug='first-driving-lesson-what-to-expect',
  title='Your First Driving Lesson: What to Expect and What to Bring',
  seo='First Driving Lesson: What to Expect (and What to Bring)',
  desc='Nervous about your first driving lesson? Here is what to bring, what you will do and how to get the most from it. Friendly guide from AZ Driving School.',
  img='/assets/courses/course-6.webp', tag='Getting started', mins=4, date='2026-11-30',
  excerpt='What to bring, what happens in the car and how to feel at ease from minute one.',
  related=['provisional-licence-guide', 'nervous-learner-driver-tips', 'how-many-driving-lessons-do-you-need'],
  body='''<p>The first lesson is the one that worries people most, and it is usually much calmer than they expect. Your instructor knows you are new, and the car has dual controls so they can help at any time.</p>
<h2>What to bring</h2>
<ul>
<li>Your <b>provisional driving licence</b> (the photocard). Your instructor needs to see it.</li>
<li>Glasses or contact lenses if you need them to drive.</li>
<li>Flat, comfortable shoes. Thick soles or heels make pedal control harder.</li>
<li>A drink of water, and something to eat beforehand so you are not hungry.</li>
</ul>
<h2>What happens in the lesson</h2>
<ol>
<li><b>A short chat.</b> Your instructor will ask about your experience, nerves and goals.</li>
<li><b>Meeting the car.</b> You will learn the controls: pedals, steering, gears (or none in an automatic), mirrors, handbrake and lights.</li>
<li><b>The cockpit drill.</b> This is the safety checks you do each time before you move off: doors, seat, steering, seat belt and mirrors.</li>
<li><b>Moving off and stopping.</b> Usually on a quiet road or car park, at your own pace.</li>
<li><b>Gentle steering and road use.</b> Many people are surprised at how soon they are driving down a quiet street.</li>
</ol>
<h2>Do not worry about mistakes</h2>
<p>Stalling, going too slowly or being unsure which pedal is which is completely normal on day one. Good instructors expect it and keep things calm.</p>
<h2>Tips for a good first lesson</h2>
<ul>
<li>Say if something feels fast or confusing. Your instructor can slow down.</li>
<li>Ask questions. There are no silly ones.</li>
<li>Try to book your next lesson soon, because regular lessons help you remember what you learned.</li>
</ul>
<h2>Our first lessons</h2>
<p>Our first two lessons (two hours) cost [[intro_p]], so you can meet your instructor and see how you get on. See <a href="/pricing/">full pricing</a>, or <a href="/contact/">send us an enquiry</a> to book. Choosing between gears and no gears? Read <a href="/blog/manual-or-automatic-driving-lessons/">manual or automatic?</a></p>'''),

 dict(
  slug='learn-to-drive-at-17-and-over',
  title='How Old Do You Have to Be to Learn to Drive in the UK?',
  seo='What Age Can You Start Learning to Drive in the UK?',
  desc='How old you have to be to start learning to drive in the UK, when you can apply for a provisional licence and what to do at 17 or at any age as an adult.',
  img='/assets/courses/course-7.webp', tag='Getting started', mins=4, date='2026-11-30',
  excerpt='The minimum ages, the licence timeline and why it is never too late to start.',
  related=['provisional-licence-guide', 'how-many-driving-lessons-do-you-need', 'cost-of-learning-to-drive'],
  body='''<p>People ask about the minimum age all the time, and there is also a growing number of adults learning later in life. Here is what the rules say in Great Britain.</p>
<h2>Minimum ages</h2>
<ul>
<li>You can apply for a <b>provisional licence</b> from <b>15 years and 9 months</b>, but you cannot drive a car on the road until you are older.</li>
<li>You can <b>start driving a car at 17</b>.</li>
<li>If you receive the enhanced rate of the mobility component of Personal Independence Payment (PIP), you can start driving at <b>16</b>.</li>
</ul>
<p>Rules can change, so check GOV.UK for the latest. See our <a href="/blog/provisional-licence-guide/">provisional licence guide</a> for how to apply.</p>
<h2>Timeline for a 17-year-old</h2>
<ol>
<li>Apply for your provisional licence from 15 years and 9 months.</li>
<li>Start lessons once you are old enough to drive (17, or 16 with enhanced PIP mobility).</li>
<li>Take your <a href="/blog/theory-test-tips/">theory test</a> and pass it before booking the practical test.</li>
<li>Take the practical test when your instructor says you are ready.</li>
</ol>
<h2>Learning as an adult</h2>
<p>There is no upper age limit for learning. Adults often bring good road sense from years as passengers and pedestrians. Some are nervous or have spent years avoiding driving, which is perfectly normal. If you passed years ago but lost confidence, a <a href="/driving-courses/">refresher course</a> may suit you better than starting again.</p>
<h2>Does age change how many lessons you need?</h2>
<p>Not in a fixed way. Younger learners can pick things up quickly, and older learners may take a more careful, steady approach. What matters most is how often you practise. Read <a href="/blog/how-many-driving-lessons-do-you-need/">how many lessons you need</a> for more detail.</p>
<h2>Start when you are ready</h2>
<p>Whatever your age, the first step is the same: a quick chat about where you are. <a href="/contact/">Contact us</a> and we will suggest the right course.</p>'''),

 dict(
  slug='intensive-or-weekly-driving-lessons',
  title='Intensive or Weekly Driving Lessons: Which Is Better for You?',
  seo='Intensive vs Weekly Driving Lessons: Which Is Better?',
  desc='Intensive driving courses or weekly lessons? Compare how each works, who they suit, the pros and cons, and how to choose the right way to learn to drive.',
  img='/assets/courses/course-2.webp', tag='Choosing lessons', mins=5, date='2026-11-30',
  excerpt='Fast, concentrated learning against steady weekly progress, and who each approach suits.',
  related=['how-many-driving-lessons-do-you-need', 'cost-of-learning-to-drive', 'manual-or-automatic-driving-lessons'],
  body='''<p>Two popular ways to learn are an intensive course, where you have many hours in a short time, and weekly lessons spread over several weeks or months. Neither is better for everyone. The right choice depends on your time, budget and learning style.</p>
<h2>Intensive lessons</h2>
<p>Intensive learning packs a lot of driving into a few days or weeks. It suits people with a deadline, such as a new job, a move, or a holiday break from study.</p>
<ul>
<li><b>Pros:</b> skills stay fresh from one lesson to the next, you can progress quickly and you may be test-ready sooner.</li>
<li><b>Cons:</b> long days of concentration can be tiring, there is less time to practise privately between lessons, and you still need a theory pass and a test date.</li>
</ul>
<h2>Weekly lessons</h2>
<p>Most learners take one or two lessons a week. This gives time to digest what you learned, practise with family if you can and spread the cost.</p>
<ul>
<li><b>Pros:</b> a steady pace, time to build confidence, and easier on the budget month by month.</li>
<li><b>Cons:</b> gaps between lessons can mean some recap each time, and the whole process takes longer.</li>
</ul>
<h2>Which suits you?</h2>
<ul>
<li><b>Choose intensive</b> if you have a fixed deadline and can focus for long periods.</li>
<li><b>Choose weekly</b> if you want to learn gradually, or you are nervous and prefer time to settle in.</li>
<li><b>A mix works too.</b> Some learners start weekly, then book a short intensive block just before the test.</li>
</ul>
<h2>Test dates and the theory test</h2>
<p>Whichever route you pick, you cannot book your practical test until you have passed the theory test. See <a href="/blog/how-to-book-your-driving-test/">how to book your driving test</a>. Test slots may not be available right when you are ready, so plan some flexibility.</p>
<h2>Costs</h2>
<p>Lessons start from &pound;[[std_m]] an hour for manual and &pound;[[std_a]] for automatic, with cheaper block bookings of 5 or 10 lessons. See <a href="/pricing/">our pricing</a>. Interested in intensive learning? Ask us about availability on our <a href="/driving-courses/">courses page</a> or <a href="/contact/">send an enquiry</a>.</p>'''),

 dict(
  slug='what-to-do-if-you-fail-your-driving-test',
  title='Failed Your Driving Test? What to Do Next',
  seo='Failed Your Driving Test? What to Do Next & When to Rebook',
  desc='Failed your practical driving test? Here is what happens next, how soon you can rebook, how to use your feedback and how to pass next time. Friendly advice.',
  img='/assets/courses/course-1.webp', tag='Test day', mins=4, date='2026-11-30',
  excerpt='Failing is common and fixable. Here is how to bounce back and plan your next attempt.',
  related=['driving-test-faults-and-fail-reasons', 'how-to-book-your-driving-test', 'nervous-learner-driver-tips'],
  body='''<p>Failing your driving test is disappointing, but it is common, and plenty of good drivers needed more than one go. What matters is what you do next.</p>
<h2>Listen to the feedback</h2>
<p>At the end of the test the examiner will explain the result and go through where you made faults. You will also receive a feedback sheet showing the areas marked. Take this seriously, because it tells you exactly what to practise. If you can, share it with your instructor straight away.</p>
<h2>How long until you can retake?</h2>
<p>You must wait at least <b>10 working days</b> before your next attempt, and you have to pay the test fee again (&pound;[[fee_wd]] on a weekday, &pound;[[fee_ev]] evenings and weekends, at the time of writing). Test slots can be limited, so booking sooner than you think you will be ready may be wise, as long as you can change the date if needed. See <a href="/blog/how-to-book-your-driving-test/">how to book your test</a>.</p>
<h2>Work out what went wrong</h2>
<ul>
<li><b>Was it a skill?</b> For example, junction observation or a manoeuvre. Plan lessons to target it.</li>
<li><b>Was it nerves?</b> Many fails come from stress rather than ability. Our <a href="/blog/nervous-learner-driver-tips/">calm driving tips</a> may help.</li>
<li><b>Was it a one-off?</b> One bad moment does not mean you need to start over.</li>
</ul>
<h2>Tips for next time</h2>
<ol>
<li>Book extra lessons that focus on the faults on your sheet.</li>
<li>Do a mock test in your test area to see how you handle full routes.</li>
<li>Get a good night&rsquo;s sleep, eat well and arrive early.</li>
<li>Remember that a few minor faults are allowed. Read <a href="/blog/driving-test-faults-and-fail-reasons/">how faults are marked</a>.</li>
</ol>
<h2>Do not rush</h2>
<p>Retaking quickly is fine if you and your instructor agree you are ready. If not, take a bit longer. We would rather you pass with confidence than pass quickly. <a href="/contact/">Contact us</a> and we will build a plan to get you through.</p>'''),

 dict(
  slug='new-driver-rules-after-passing',
  title='Just Passed Your Test? New Driver Rules You Need to Know',
  seo='New Driver Rules: 6 Points and Your First 2 Years (UK)',
  desc='What happens after you pass your driving test: the two-year new driver rule, six points, P plates, insurance tips and building confidence early on.',
  img='/assets/courses/course-7.webp', tag='After you pass', mins=5, date='2026-11-30',
  excerpt='The six-point rule, P plates, insurance and how to build confidence in your first months.',
  related=['motorway-lessons-and-pass-plus', 'cost-of-learning-to-drive', 'nervous-learner-driver-tips'],
  body='''<p>Passing is a brilliant moment. Before you drive off alone, it helps to know the rules that apply to newly qualified drivers in Great Britain.</p>
<h2>The two-year new driver rule</h2>
<p>If you get <b>six or more penalty points</b> on your licence within <b>two years</b> of passing your first car test, your licence is <b>revoked</b>. To drive again you must apply for a provisional licence and pass both the theory and practical tests again. It is a strong reason to take speed limits, mobile phone rules and traffic signals seriously from day one.</p>
<h2>P plates</h2>
<p>Green P plates are <b>optional</b> in England, Scotland and Wales. They tell other road users you are new, which can make some drivers more patient. You can use them for as long as you like. Rules are different in Northern Ireland, so check if you drive there.</p>
<h2>Insurance</h2>
<p>New drivers, especially younger ones, often pay more for car insurance. Ways people reduce the cost include comparing quotes, choosing a smaller engine and considering telematics (&ldquo;black box&rdquo;) policies. Some insurers may offer a discount for Pass Plus, but it is not guaranteed, so ask before you rely on it.</p>
<h2>Before you drive alone</h2>
<ul>
<li>Make sure the car is <b>taxed, insured and has a valid MOT</b> if needed.</li>
<li>Update your licence details if your address or name has changed.</li>
<li>Start with short, familiar journeys in daylight and build up.</li>
</ul>
<h2>Build experience safely</h2>
<p>The first year is when new drivers face situations they did not meet on test, such as motorways, night driving and bad weather. Extra training can help. Read about <a href="/blog/motorway-lessons-and-pass-plus/">motorway lessons and Pass Plus</a>, or ask us about our <a href="/driving-courses/">post-test courses</a>.</p>
<h2>If you feel rusty</h2>
<p>Many new drivers feel unsure once they are on their own. A short refresher lesson can help, and so can practising with someone confident beside you. <a href="/contact/">Contact us</a> if you would like support.</p>'''),

 dict(
  slug='hazard-perception-test-tips',
  title='Hazard Perception Test: How It Works and How to Score Higher',
  seo='Hazard Perception Test Tips: How to Score Higher and Pass',
  desc='How the UK hazard perception test is scored, what a developing hazard is, the pass mark and practical tips to improve your clicking before your theory test.',
  img='/assets/courses/course-6.webp', tag='Theory test', mins=5, date='2026-11-30',
  excerpt='How scoring works, what to click on and the mistakes that cost points.',
  related=['theory-test-tips', 'how-to-book-your-driving-test', 'driving-test-faults-and-fail-reasons'],
  body='''<p>The theory test has two parts: multiple choice questions and the hazard perception test. Many people find the second part trickier, because it tests timing, not just knowledge. Here is how it works.</p>
<h2>The format</h2>
<ul>
<li>The multiple choice section has <b>50 questions</b> and you have 57 minutes. You need <b>43 or more</b> to pass.</li>
<li>The hazard perception section has <b>14 video clips</b> with one developing hazard each, plus one with two hazards (15 clips in all). You can score up to 5 on each hazard, and the pass mark is <b>44 out of 75</b>.</li>
<li>You need to pass <b>both parts</b> in the same sitting to get your theory pass certificate.</li>
</ul>
<h2>What is a &ldquo;developing hazard&rdquo;?</h2>
<p>It is something that may force you to change speed or direction, such as a car pulling out, a pedestrian stepping off the pavement or a cyclist moving into the road. A parked car is not a hazard on its own. It becomes one when something starts to happen.</p>
<h2>How scoring works</h2>
<p>You score more the <b>earlier</b> you click after the hazard starts to develop. Click too early or too late and you score nothing. Clicking constantly or in a pattern can trigger a zero for that clip, so do not &ldquo;spam&rdquo; the mouse.</p>
<h2>Tips to score higher</h2>
<ol>
<li>Look well ahead, not just at the car in front.</li>
<li>Click when you see the hazard start to develop, then click once more if it develops further.</li>
<li>Practise with official-style apps or clips so you get a feel for timing.</li>
<li>Think about what you would do as a driver, such as slowing down or changing lane.</li>
<li>Stay calm. You cannot go back to a clip once it has played.</li>
</ol>
<h2>Booking and costs</h2>
<p>The theory test costs &pound;[[fee_theory]] at the time of writing and the pass certificate lasts two years. Fees can change, so check GOV.UK. For more help, see our <a href="/blog/theory-test-tips/">general theory test tips</a> and our <a href="/driving-theory-test/">theory test page</a> with a revision checklist.</p>
<p>Once you have passed, you can <a href="/blog/how-to-book-your-driving-test/">book your practical test</a>.</p>'''),

 dict(
  slug='stopping-distances-explained',
  title='Stopping Distances Explained: Thinking and Braking Distance',
  seo='Stopping Distances 20-70mph Explained (Highway Code)',
  desc='How far does a car need to stop? Thinking distance and braking distance at 20 to 70mph from the Highway Code, and what makes stopping take longer.',
  img='/assets/courses/course-3.webp', tag='Road safety', mins=4, date='2026-11-30',
  excerpt='The Highway Code stopping distances at each speed and what makes them longer.',
  related=['theory-test-tips', 'hazard-perception-test-tips', 'new-driver-rules-after-passing'],
  body='''<p>Stopping distances come up on the theory test, and they matter every time you drive. Your total stopping distance is the <b>thinking distance</b> plus the <b>braking distance</b>.</p>
<h2>Thinking and braking distance</h2>
<ul>
<li><b>Thinking distance:</b> how far you travel while you notice a hazard and react.</li>
<li><b>Braking distance:</b> how far the car travels after you press the brake until it stops.</li>
</ul>
<h2>Highway Code stopping distances</h2>
<p>These figures are for a typical car in good conditions:</p>
<ul>
<li><b>20mph:</b> 12 metres (40 feet)</li>
<li><b>30mph:</b> 23 metres (75 feet)</li>
<li><b>40mph:</b> 36 metres (118 feet)</li>
<li><b>50mph:</b> 53 metres (175 feet)</li>
<li><b>60mph:</b> 73 metres (240 feet)</li>
<li><b>70mph:</b> 96 metres (315 feet)</li>
</ul>
<p>Notice how the distance grows faster than the speed. Going from 30mph to 60mph does not double the distance, it more than triples it.</p>
<h2>What makes stopping take longer</h2>
<ul>
<li><b>Wet or icy roads.</b> Braking distances can be at least double on wet roads and many times longer on ice.</li>
<li><b>Worn tyres or brakes.</b> Poorly maintained cars need more room.</li>
<li><b>Tiredness, distraction or alcohol.</b> They lengthen your thinking distance.</li>
<li><b>A heavy load or driving downhill.</b></li>
</ul>
<h2>The two-second rule</h2>
<p>A simple way to keep a safe gap on a dry road is to stay at least <b>two seconds</b> behind the vehicle in front. Choose a fixed object, then check that you pass it at least two seconds after the car ahead. In the wet, leave at least double that. These gaps give you time to react, and they are something we practise in lessons.</p>
<h2>Why it matters on test</h2>
<p>Examiners watch whether you keep a safe distance and adjust your speed to the conditions. For more theory help, see our <a href="/blog/theory-test-tips/">theory test tips</a>, or <a href="/contact/">book a lesson</a> to practise it on real roads.</p>'''),

 dict(
  slug='highway-code-hierarchy-of-road-users',
  title='The Highway Code Hierarchy of Road Users Explained',
  seo='Highway Code Hierarchy of Road Users: What Learners Need',
  desc='What the Highway Code hierarchy of road users means for learner drivers: giving way to pedestrians and cyclists, passing distances and the Dutch reach.',
  img='/assets/courses/course-5.webp', tag='Road safety', mins=5, date='2026-11-30',
  excerpt='What changed in 2022 and how it affects the way you drive around pedestrians and cyclists.',
  related=['roundabout-driving-tips', 'theory-test-tips', 'new-driver-rules-after-passing'],
  body='''<p>In January 2022, the Highway Code was updated to introduce a &ldquo;hierarchy of road users&rdquo;. It affects how you drive around people on foot, bikes and horses, and it can come up on both the theory and practical tests.</p>
<h2>What is the hierarchy?</h2>
<p>The idea is that road users who can cause the <b>greatest harm</b> have the <b>greatest responsibility</b> to reduce the danger they pose to others. In order of potential to cause harm, that means large goods and passenger vehicles, then vans and minibuses, cars and taxis, motorcycles, horse riders, cyclists and finally pedestrians. It does not remove anyone&rsquo;s responsibility to take care.</p>
<h2>Key rules for drivers</h2>
<ul>
<li><b>Pedestrians at junctions.</b> When you are turning into or out of a junction, give way to people who are crossing or waiting to cross the road you are turning into.</li>
<li><b>Cyclists going straight on.</b> Do not cut across a cyclist going ahead when you turn. Give way to them, including at roundabouts.</li>
<li><b>Passing cyclists.</b> Leave at least 1.5 metres when passing at speeds up to 30mph, and more at higher speeds. Allow extra room for horses and be ready to slow right down.</li>
<li><b>Zebra and parallel crossings.</b> Give way to people waiting to cross as well as those already on the crossing.</li>
</ul>
<h2>The Dutch reach</h2>
<p>When you leave your car, the Highway Code suggests opening the door with your far hand. This turns your body so you look over your shoulder, which helps you spot cyclists and motorcyclists coming up behind.</p>
<h2>How it applies in lessons and on test</h2>
<p>Your examiner will expect you to look and plan well ahead, and to give way when it is clearly right. Good observation also helps at <a href="/blog/roundabout-driving-tips/">roundabouts</a> and junctions. These questions also appear in the <a href="/blog/theory-test-tips/">theory test</a>, so it is worth reading the latest Highway Code on GOV.UK.</p>
<h2>Practise in real traffic</h2>
<p>Seeing how pedestrians and cyclists behave is the best way to learn. We teach in busy towns and quieter roads across <a href="/best-driving-school-gloucester/">Gloucester</a>, <a href="/driving-lessons-cheltenham/">Cheltenham</a>, <a href="/driving-lessons-stroud/">Stroud</a> and <a href="/driving-lessons-tewkesbury/">Tewkesbury</a>. <a href="/contact/">Get in touch</a> to start.</p>'''),

 dict(
  slug='how-to-choose-a-driving-instructor',
  title='How to Choose a Driving Instructor in Gloucestershire',
  seo='How to Choose a Good Driving Instructor: What to Check',
  desc='How to choose a good driving instructor: check the green ADI badge, ask the right questions, compare prices and learn what makes a lesson worth paying for.',
  img='/assets/courses/course-2.webp', tag='Choosing lessons', mins=5, date='2026-11-30',
  excerpt='The badge to check, the questions to ask and the signs of a good instructor and driving school.',
  related=['cost-of-learning-to-drive', 'first-driving-lesson-what-to-expect', 'manual-or-automatic-driving-lessons'],
  body='''<p>Your instructor makes a huge difference to how quickly and happily you learn. Prices matter, but they should not be the only thing you compare. Here is what to look for if you are choosing a driving school in Gloucester, Stroud, Tewkesbury or Cheltenham.</p>
<h2>1. Check they are qualified</h2>
<p>In Great Britain, anyone who charges to teach driving must be registered with the DVSA. A fully qualified Approved Driving Instructor (ADI) displays a <b>green badge</b> in the windscreen. A trainee instructor displays a <b>pink badge</b>. Both are legal, but you should know which one you are getting. Do not be afraid to ask to see it.</p>
<h2>2. Ask the right questions</h2>
<ul>
<li>Do you teach manual, automatic or both?</li>
<li>How long is a lesson, and what is the price? Are there discounts for blocks?</li>
<li>Do you cover my area and the roads near my test centre?</li>
<li>What happens if I need to cancel or move a lesson?</li>
<li>Can I use your car for the test, and is there a charge?</li>
</ul>
<h2>3. Compare value, not just price</h2>
<p>A cheap lesson that does not teach you much is poor value, and a slightly dearer one that gets you ready sooner can cost less overall. Look at block prices, the length of lessons and how your progress is tracked. See our <a href="/pricing/">pricing</a> and our guide to the <a href="/blog/cost-of-learning-to-drive/">cost of learning to drive</a>.</p>
<h2>4. Look for a good fit</h2>
<p>You will spend many hours in the car with this person. A patient, clear, friendly instructor who explains why, not just what, helps you learn faster, especially if you are nervous. Many schools offer a short first lesson so you can see how you get on.</p>
<h2>5. Read real reviews</h2>
<p>Look at independent reviews, such as on Google, and see what learners say about punctuality, patience and results. Be careful of promises such as &ldquo;pass in 10 lessons&rdquo;, because nobody can guarantee that.</p>
<h2>Meet us first</h2>
<p>You can find out more <a href="/about-us/">about AZ Driving School</a>, read our <a href="/success-stories/">success stories</a> or <a href="/contact/">contact us</a> with questions. Our first two lessons cost [[intro_p]], so you can try us out.</p>'''),
]

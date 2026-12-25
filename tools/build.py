import os, re, html

SCR = os.path.dirname(os.path.abspath(__file__))
OUT = r"C:/Users/nikha/Downloads/uniquehighschool-site"
urls = [l.strip() for l in open(os.path.join(SCR, "src", "dl.txt"), encoding="utf-8") if l.strip()]
have = set(os.listdir(os.path.join(OUT, "images")))

SKIP = {"latestnewsimg1.jpg", "latestnewsimg2.jpg", "latestnewsimg3.jpg", "About-2-Hero.jpg",
        "Image-Contact-1.jpg", "footer-bg.png", "footer-logo.png", "footer-logo1.png", "footer-logo2.png",
        "logo-1.png", "uhslogo.png", "slide21.png", "slides2.png",
        "IMG_20221224_113759-1-scaled.jpg", "20221014_102117-scaled-e1722061399738.jpg"}

cats = {"childrens-day": [], "republic-day": [], "results": [], "campus": []}
for u in urls:
    f = u.rsplit("/", 1)[1]
    if f not in have or f in SKIP:
        continue
    if "RESULTS" in f:
        cats["results"].append(f)
    elif "/2026/02/" in u:
        cats["republic-day"].append(f)
    elif "/2025/11/" in u:
        cats["childrens-day"].append(f)
    else:
        cats["campus"].append(f)
for k in cats:
    cats[k].sort()
CAT_NAMES = {"childrens-day": "Children's Day 2025", "republic-day": "Republic Day 2026",
             "results": "SSC Results 2025-26", "campus": "Campus & Events"}

NAV = [("index.html", "Home"), ("about.html", "About"), ("academics.html", "Academics"),
       ("activities.html", "Activities"), ("gallery.html", "Gallery"), ("contact.html", "Contact")]
SECTIONS = [("pre-primary.html", "Pre-Primary (Nursery – UKG)"), ("primary.html", "Primary (Class 1 – 5)"),
            ("high-school.html", "High School (Class 6 – 10)")]
MORE = [("facilities.html", "Facilities"), ("management.html", "Management"), ("rules.html", "Rules & Regulations"),
        ("dress-code.html", "Dress Code")]

ADDR = "Suryanagar, IDPL, Quthbullapur Mandal, Medchal District, Telangana, India – 500037"
PHONE1, PHONE2 = "040 23080613", "+91 83338 49481"
MAIL1, MAIL2 = "uniquehighschool100@gmail.com", "uniqueforqualityeducation@gmail.com"

ICON = {
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-7.2 7-12.5A7 7 0 0 0 5 9.5C5 14.8 12 22 12 22z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 5 5L20 7"/></svg>',
}


_words = "".join(
    f'<span class="w"><span style="--i:{i}">{w}</span></span>' for i, w in enumerate("Unique High School".split()))
SPLASH = f"""<div class="splash" id="splash" role="presentation" aria-hidden="true">
  <div class="splash-in">
    <div class="splash-logo">
      <svg class="ring" viewBox="0 0 120 120"><circle cx="60" cy="60" r="57"/></svg>
      <div class="disc"><img src="images/uhslogo.png" alt="" width="150" height="150"></div>
    </div>
    <h1 class="splash-name">{_words}</h1>
    <div class="splash-rule"></div>
    <p class="splash-sub">Unique Educational Society</p>
    <p class="splash-est">Since 1989</p>
  </div>
  <button class="splash-skip" type="button" tabindex="-1">Skip</button>
</div>"""


def page(fname, title, body, hero=None, sub=None, extra_js=""):
    def link(h, t):
        cur = ' aria-current="page"' if h == fname else ""
        return f'<a href="{h}"{cur}>{t}</a>'
    def drop(label, items):
        cur = " cur" if any(h == fname for h, _ in items) else ""
        inner = "".join(link(h, t) for h, t in items)
        return f'<div class="more{cur}"><button type="button" aria-expanded="false">{label} ▾</button><div class="drop">{inner}</div></div>'
    nav = "".join(link(h, t) for h, t in NAV[:2])
    nav += "".join(link(h, t.split(" (")[0]) for h, t in SECTIONS)
    nav += link("academics.html", "Academics") + drop("More", MORE) + link(*NAV[-1])
    banner = ""
    if hero:
        banner = f'''<section class="pagehead" style="--hero:url('/images/{hero}')">
  <div class="wrap"><h1>{title}</h1>{f"<p>{sub}</p>" if sub else ""}
  </div></section>'''
    ql = "".join(f'<li><a href="{h}">{t.split(" (")[0]}</a></li>' for h, t in NAV + SECTIONS + MORE)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Unique High School</title>
<meta name="description" content="Unique High School, Suryanagar IDPL, Hyderabad – quality English-medium education from Nursery to Class X since 1989.">
<link rel="icon" href="images/logo-1.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<link rel="preload" as="image" href="images/uhslogo.png">
<script>try{{if(sessionStorage.getItem('uhs_intro'))document.documentElement.classList.add('nosplash')}}catch(e){{}}</script>
</head>
<body>
{SPLASH}
<div class="topbar"><div class="wrap">
  <span>{ICON["phone"]} <a href="tel:04023080613">{PHONE1}</a> · <a href="tel:+918333849481">{PHONE2}</a></span>
  <span>{ICON["mail"]} <a href="mailto:{MAIL1}">{MAIL1}</a></span>
  <span class="hide-sm">{ICON["clock"]} Mon–Sat · 8:30 AM – 3:30 PM</span>
</div></div>
<header class="site"><div class="wrap">
  <a class="brand" href="index.html"><img src="images/uhslogo.png" alt="Unique High School logo" width="56" height="56">
    <span><strong>Unique High School</strong><small>Unique Educational Society · Est. 1989</small></span></a>
  <button class="burger" type="button" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="main">{nav}</nav>
</div></header>
<main>
{banner}
{body}
</main>
<footer class="site">
  <div class="wrap cols">
    <div><img src="images/footer-logo2.png" alt="" width="84" height="84" class="flogo">
      <p class="motto">“Vidhye Amrutham – Vande Matharam”</p>
      <p class="muted">Quality education from Nursery to Class X, Suryanagar, IDPL, Hyderabad.</p></div>
    <div><h4>Contact</h4>
      <p>{ICON["pin"]} {ADDR}</p>
      <p>{ICON["phone"]} <a href="tel:04023080613">{PHONE1}</a>, <a href="tel:+918333849481">{PHONE2}</a></p>
      <p>{ICON["mail"]} <a href="mailto:{MAIL1}">{MAIL1}</a><br><a href="mailto:{MAIL2}">{MAIL2}</a></p>
      <p>{ICON["clock"]} School: 8:30 AM – 3:30 PM<br>Study hours: 3:30 PM – 5:30 PM (Mon–Sat)</p></div>
    <div><h4>Quick Links</h4><ul class="ql">{ql}</ul></div>
  </div>
  <div class="copy wrap">© {2026} Unique High School. All rights reserved.</div>
</footer>
<button class="totop" type="button" aria-label="Back to top">↑</button>
<script src="js/splash.js"></script><script src="js/main.js"></script>{extra_js}
</body>
</html>'''


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{ICON['check']}<span>{i}</span></li>" for i in items) + "</ul>"


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def fig(f, alt="", cls=""):
    return f'<img src="thumbs/{f}" data-full="images/{f}" alt="{html.escape(alt)}" loading="lazy" class="{cls}">'


# ---------------- HOME ----------------
slides = ["slide1.png", "slide3.png", "slide2.png", "slide4.png", "slide5.png"]
slide_html = "".join(
    f'<div class="slide{" on" if i == 0 else ""}"><img src="images/{s}" alt="" {"" if i == 0 else "loading=lazy"}></div>'
    for i, s in enumerate(slides))
dots = "".join(f'<button type="button" aria-label="Slide {i+1}"{" class=on" if i == 0 else ""}></button>' for i in range(len(slides)))
cd = cats["childrens-day"][:4]
rd = cats["republic-day"][:4]
strip = cats["republic-day"][4:8] + cats["childrens-day"][4:8]
home = f'''
<section class="hero">
  <div class="slides">{slide_html}</div>
  <button class="sl prev" type="button" aria-label="Previous">‹</button>
  <button class="sl next" type="button" aria-label="Next">›</button>
  <div class="dots">{dots}</div>
</section>

<section class="intro wrap">
  <div class="intro-text">
    <p class="eyebrow">Welcome to Unique Educational Society</p>
    <h1>A safe, stimulating place for every child to grow.</h1>
    <p>We at Unique High School value every child, providing a safe and secure, stimulating, calm, orderly, rich environment and a unique educational experience — giving children the confidence and support to pursue and reach their goals and dreams.</p>
    <div class="btns"><a class="btn" href="about.html">About the school</a><a class="btn ghost" href="contact.html">Admissions enquiry</a></div>
  </div>
  <div class="intro-img"><img src="images/003.jpg" alt="Unique High School building"><img class="badge" src="images/001.jpg" alt="Celebrating 30 years, 1989–2020"></div>
</section>

<section class="stats"><div class="wrap">
  <div><b>1989</b><span>Established</span></div>
  <div><b>Nursery – X</b><span>Classes</span></div>
  <div><b>English</b><span>Medium · State syllabus</span></div>
  <div><b>16+</b><span>Courses &amp; activities</span></div>
</div></section>

<section class="wrap">
  <div class="sechead"><div><p class="eyebrow">Our sections</p><h2>From first steps to Class X</h2></div></div>
  <div class="cards" id="home-sections">
    <a class="card" href="pre-primary.html"><img src="thumbs/{cats["childrens-day"][5]}" alt="" loading="lazy"><div><h3>Pre-Primary</h3><p>Nursery · LKG · UKG</p></div></a>
    <a class="card" href="primary.html"><img src="thumbs/{cats["republic-day"][6]}" alt="" loading="lazy"><div><h3>Primary</h3><p>Class 1 to 5</p></div></a>
    <a class="card" href="high-school.html"><img src="thumbs/{cats["results"][1]}" alt="" loading="lazy"><div><h3>High School</h3><p>Class 6 to 10</p></div></a>
  </div>
</section>

<section class="wrap feature">
  <div class="cards">
    <a class="card" href="academics.html"><img src="thumbs/{cats["results"][0]}" alt="" loading="lazy"><div><h3>Academics</h3><p>State syllabus with CCE methodology and outstanding SSC results every year.</p></div></a>
    <a class="card" href="activities.html"><img src="thumbs/{cd[0]}" alt="" loading="lazy"><div><h3>Activities</h3><p>IIT foundation, abacus, karate, music, dance, yoga, scouts &amp; guides and much more.</p></div></a>
    <a class="card" href="facilities.html"><img src="thumbs/002.jpg" alt="" loading="lazy"><div><h3>Facilities</h3><p>A supportive management and a well-equipped campus with a family atmosphere.</p></div></a>
  </div>
</section>

<section class="band">
  <div class="wrap split">
    <div><p class="eyebrow light">Our motto</p>
      <h2>Vidhye Amrutham – Vande Matharam</h2>
      <p class="tel">విధ్యే అమృతం – వందేమాతరం</p>
      <p>Founded in 1989 by Sri. P. Shivaiah and Sri. Nagabhushana, Unique High School combines quality education with moral values and a commitment to social service — celebrating every culture under the principle of <em>Unity in Diversity</em>.</p>
      <a class="btn light" href="management.html">Meet the management</a></div>
    <img src="thumbs/slide2.png" data-full="images/slide2.png" alt="Founders addressing the annual day" class="zoom">
  </div>
</section>

<section class="wrap">
  <div class="sechead"><div><p class="eyebrow">Moments</p><h2>Life at Unique</h2></div><a class="more-link" href="gallery.html">View full gallery →</a></div>
  <div class="mosaic">{"".join(fig(f, "School event photo", "zoom") for f in rd[:2] + cd[:2] + strip[:4])}</div>
</section>

<section class="wrap cta">
  <div><h2>Visit us at Suryanagar, IDPL</h2><p>School timings 8:30 AM – 3:30 PM, study hours 3:30 PM – 5:30 PM, Monday to Saturday.</p></div>
  <a class="btn" href="contact.html">Get in touch</a>
</section>
'''
write("index.html", page("index.html", "Home", home, extra_js='<script src="js/sections.js"></script>'))

# ---------------- ABOUT ----------------
facts = [("Name of the School", "Unique Educational Society"), ("Medium", "English"), ("Established in", "1989"),
         ("Founders", "Sri. P. Shivaiah and Sri. Naga Bhushana"), ("Classes", "Nursery to Class X"),
         ("Contact No", PHONE1), ("Address", ADDR),
         ("Our Motto", "Vidhye Amrutham – Vande Matharam (విధ్యే అమృతం – వందేమాతరం)")]
about = f'''
<section class="wrap split fit">
  <div class="prose">
    <p class="eyebrow">Since 1989</p>
    <h2>Quality education, rooted in values</h2>
    <p><strong>Unique English Medium High School</strong> was established in 1989 by <strong>Sri. P. Shivaiah</strong>, the correspondent, and <strong>Sri. Nagabhushana</strong>, the principal, at Suryanagar, IDPL, in Quthbullapur, Hyderabad, Telangana.</p>
    <p>We are a school that specializes in <strong>quality education</strong> from Pre-School to Class X with well-qualified teachers. The school excels in achieving outstanding results in SSC every year at Mandal and District level in Hyderabad.</p>
    <p>We are a school with unequivocal commitment to social service, unique in imbibing moral values to develop social relationships. Teaching here is an innovative approach for students to develop ideas and thoughts to become one of the nation builders.</p>
    <p>The school also provides many opportunities for students to show their hidden talents, and adopts and celebrates various cultures and traditions following the principle of <em>‘Unity in Diversity’</em>.</p>
  </div>
  <div class="about-pics">
    <img src="images/hd-about-toppers.jpg" data-full="images/hd-about-toppers.jpg" alt="Unique High School – celebrating academic excellence and student achievements" class="round zoom wide" style="aspect-ratio:1170/896">
    <img src="images/hd-school-buildings.jpg" data-full="images/hd-school-buildings.jpg" alt="Unique High School buildings" class="round zoom wide" style="aspect-ratio:800/275">
  </div>
</section>
<section class="wrap">
  <dl class="facts">{"".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in facts)}</dl>
</section>
'''
write("about.html", page("about.html", "About Us", about, "slide3.png", "Unique Educational Society · Est. 1989"))

# ---------------- ACADEMICS ----------------
def duo_img(f):
    from PIL import Image
    w, h = Image.open(os.path.join(OUT, "images", f)).size
    return f'<img src="thumbs/{f}" data-full="images/{f}" alt="SSC results" loading="lazy" class="round zoom" style="flex:{w / h:.3f}">'


acad = f'''
<section class="wrap split fit">
  <div class="prose"><p class="eyebrow">Curriculum</p><h2>State syllabus &amp; CCE methodology</h2>
  <p>The school follows the state syllabus and the Continuous and Comprehensive Evaluation (CCE) methodology. Our purpose is:</p>
  {ticks(["To promote academic, social, physical, and personal growth.", "To develop the ability to think and communicate.",
          "To foster a healthy sense of self-esteem and self-awareness.", "To encourage mutual respect and compassion for others.",
          "To encourage creative, varied and flexible teaching methods.", "To keep special focus on slow performers for improvement.",
          "To create a suitable ambience for effective English learning."])}</div>
  <div class="stack"><img src="images/2026RESULTS4-web.jpg" data-full="images/2026RESULTS4.png" alt="SSC Results 2025-26 toppers" class="round zoom" style="object-position:50% 40%"></div>
</section>
<section class="wrap"><div class="sechead"><div><p class="eyebrow">Achievements</p><h2>SSC Results 2025-26</h2></div></div>
  <div class="mosaic">{"".join(fig(f, "SSC results 2025-26", "zoom") for f in cats["results"])}</div></section>
'''
write("academics.html", page("academics.html", "Academics", acad, "academics-header.jpg", "Learning that builds confident thinkers").replace('<section class="pagehead"', '<section class="pagehead full"', 1))

# ---------------- ACTIVITIES ----------------
courses = ["IIT Foundation programme", "Abacus Classes", "Vedic Maths", "Arts", "Music", "Karate", "Hand-writing Classes",
           "Spell Bee Classes", "Bharath Scouts (NCC)", "Singing", "Dance Classes", "Yoga & Meditation", "Spoken English",
           "Physical Education", "Computer Education", "Reasoning Classes", "Scouts & Guides", "and much more…"]
comps = ["Olympiad Examinations (SOF: NCO / IEO / IMO / NSO)", "Science Talent Tests", "Drawing", "Singing", "Handwriting",
         "Debates", "Essay Writing", "Elocutions", "Spell Bee", "Games and Sports", "Exhibition of Science Projects"]
act = f'''
<section class="wrap"><blockquote class="pull">“Light your inner fire with opportunities created by us.”</blockquote></section>
<section class="wrap two">
  <div class="panel"><h2>Courses &amp; training programmes</h2><p>Career guidance and counselling is provided through various courses offered for students.</p>
    <div class="chips">{"".join(f"<span>{html.escape(c)}</span>" for c in courses)}</div></div>
  <div class="panel"><h2>Competitions to expose hidden talents</h2>{ticks([html.escape(c) for c in comps])}</div>
</section>
<section class="wrap three">
  <div class="panel"><h3>Educational trips &amp; tours</h3><p>The school provides <strong>stress-free education</strong>, taking students on educational trips, picnics, tours and social service, with numerous academic programmes and visits to other schools to learn more and showcase the school’s creative and innovative projects.</p></div>
  <div class="panel"><h3>Group activities</h3><p>Students are divided into <strong>4 houses</strong> with a sports dress code, to bring out their potential and develop discipline. The houses are always ready for academic activities, awareness programmes and cultural events.</p></div>
  <div class="panel"><h3>Club activities</h3><p>Subject-wise clubs widen subject knowledge and strengthen team spirit, leadership qualities, positive attitude and competitive skills.</p></div>
</section>
<section class="wrap"><div class="sechead"><div><p class="eyebrow">In action</p><h2>Celebrations &amp; events</h2></div><a class="more-link" href="gallery.html">All photos →</a></div>
  <div class="mosaic">{"".join(fig(f, "Activity photo", "zoom") for f in cats["childrens-day"][8:16])}</div></section>
'''
write("activities.html", page("activities.html", "Activities", act, cats["childrens-day"][0], "Beyond the classroom"))

# ---------------- MANAGEMENT & FACILITIES ----------------
mgmt_text = '''<p>The school has an efficient and effective management with a vision for improving quality and learning outcomes. The management — <strong>Sri. P. Shivaiah</strong>, the correspondent, and <strong>Sri. Nagabhushana</strong>, the principal — positively contributes to school effectiveness and uses extensive leadership knowledge to solve complex school-based problems, building trust through working relationships with school staff, parents, students, and the community.</p>
<p>The management is very supportive to all and brings a family atmosphere to the school. It sets all establishments right and provides good facilities to avoid distractions.</p>'''
mg = f'''
<section class="wrap split fit"><div class="prose"><p class="eyebrow">Leadership</p><h2>Guided by our founders</h2>{mgmt_text}</div>
<div class="stack"><img src="thumbs/RAMU8213-scaled-e1722026967187.jpg" data-full="images/RAMU8213-scaled-e1722026967187.jpg" alt="Annual day stage" class="round zoom">
<img src="thumbs/20221014_102117-1-scaled.jpg" data-full="images/20221014_102117-1-scaled.jpg" alt="Inauguration ceremony" class="round zoom"></div></section>
<section class="wrap people">
  <div class="person"><div class="ini">PS</div><h3>Sri. P. Shivaiah</h3><p>Founder &amp; Correspondent</p></div>
  <div class="person"><div class="ini">NB</div><h3>Sri. Nagabhushana</h3><p>Founder &amp; Principal</p></div>
</section>'''
write("management.html", page("management.html", "Management", mg, "slide2.png", "Leadership with a vision"))

fac = f'''
<section class="wrap split fit"><div class="prose"><p class="eyebrow">Campus</p><h2>A campus built for focus</h2>{mgmt_text}</div>
<div class="stack"><img src="images/003.jpg" alt="School building" class="round"><img src="images/002.jpg" alt="School building" class="round"></div></section>
<section class="wrap three">
  <div class="panel"><h3>Study hours</h3><p>Supervised study hours from 3:30 PM to 5:30 PM, Monday to Saturday.</p></div>
  <div class="panel"><h3>Computer education</h3><p>Computer education and reasoning classes are part of the programme.</p></div>
  <div class="panel"><h3>Sports &amp; yoga</h3><p>Physical education, karate, games, and yoga &amp; meditation for wellbeing.</p></div>
</section>
<section class="wrap"><div class="mosaic">{"".join(fig(f, "Campus photo", "zoom") for f in ["IMG_20221224_113759-scaled.jpg", "20221014_102117-1-scaled.jpg"] + cats["republic-day"][8:14])}</div></section>'''
write("facilities.html", page("facilities.html", "Facilities", fac, "slide1.png", "Our campus at Suryanagar, IDPL"))

# ---------------- RULES ----------------
rules = {
    "Attendance": ["Students are asked to be regular to school in time and attend the morning assembly.",
                   "Absentees are asked to produce a leave application along with the parent’s signature.",
                   "Students should approach the principal and request further leave only for a valid reason.",
                   "In case of long illness, the student is asked to submit a medical certificate.",
                   "Students are not allowed to exit school without the permission of the principal.",
                   "No examination is conducted again for absentees.",
                   "Attendance is compulsory after holidays, on every reopening day.",
                   "75% attendance is essential for the final examination of the academic year.",
                   "Students must be present along with a parent and diary at every parent–teacher meet.",
                   "Attendance is counted on parent–teacher meet days. It is not a holiday."],
    "Late comers": ["Students are asked to be in the school premises in time, i.e. 8:25 AM.",
                    "The school gate is closed at 8:30 AM for assembly to avoid interruptions & distractions.",
                    "A student who comes late more than 3 times in a month is treated as indiscipline and sent home thereafter.",
                    "Parents are asked to check the student’s diary for the late-coming record."],
    "Uniform": ["All students must be present in clean, neat and well-pressed prescribed school uniform.",
                "Students must come wearing well-washed socks and polished shoes.",
                "Students who repeatedly come with improper or shabby uniform are asked to leave for home.",
                "Students are asked to maintain dignity, self-respect and discipline with the dress code.",
                "Students are strictly warned not to have fashioned hair styles, bangles and rings.",
                "Parents are requested not to send their child with gold ornaments."],
    "Fee": ["Fee should be paid term-wise in the prescribed month, without fail, during school time on working days.",
            "The fee must be paid in cash / cheque only."],
    "Instructions": ["Students are strictly warned not to bring mobile phones to school.",
                     "Students who disturb fellow students or use abusive words must apologise in the presence of parents and the principal.",
                     "Students must be careful in using the things and property of the school.",
                     "Students who write on walls or damage school property are treated as indiscipline and face stringent action in the presence of parents and the principal.",
                     "Students must be obedient to teachers and respect all elders.",
                     "Students are warned not to run in the corridors; stringent action will be taken for misbehaviour.",
                     "Parents and students may use the complaint box for any suggestions."],
}
ru = f'''
<section class="wrap timebox"><div><b>School timings</b><span>8:30 AM – 3:30 PM · Monday to Saturday</span></div>
<div><b>Study hours</b><span>3:30 PM – 5:30 PM · Monday to Saturday</span></div></section>
<section class="wrap rules">{"".join(f'<details {"open" if i == 0 else ""}><summary>{k}</summary>{ticks(v)}</details>' for i, (k, v) in enumerate(rules.items()))}</section>'''
write("rules.html", page("rules.html", "Rules & Regulations", ru, "slide4.png", "Discipline that builds character"))

# ---------------- DRESS CODE ----------------
dress = [("Nursery to UKG", "Red – black striped short trousers and white shirt", "Red – black striped frock and white shirt", "Black shoes and black socks", "#b3262d"),
         ("Class I to V", "Sky blue short trousers and white-blue striped shirt", "Sky blue skirt and white-blue striped shirt", "Black shoes and blue socks", "#4a90c8"),
         ("Class VI to X", "Sky blue short trousers and white-blue striped shirt", "Sky blue skirt and white-blue striped shirt", "Black shoes and blue socks", "#1f4e86")]
wa = [f for f in cats["campus"] if f.startswith("WhatsApp")]
dc = f'''
<section class="wrap"><p class="lead">All students are strictly asked to be in the proper uniform allotted by the school, representing the school and its integrity.</p>
<div class="dress">{"".join(f'<div class="panel" style="--c:{c}"><h3>{g}</h3><dl><dt>Boys</dt><dd>{b}</dd><dt>Girls</dt><dd>{gi}</dd><dt>Footwear</dt><dd>{fw}</dd></dl></div>' for g, b, gi, fw, c in dress)}</div>
<p class="note"><strong>Note:</strong> Sports uniform is allotted according to the house the student belongs to. For further details, contact the school office.</p></section>
<section class="wrap"><div class="mosaic three-up">{"".join(fig(f, "Students in uniform", "zoom") for f in wa)}</div></section>'''
write("dress-code.html", page("dress-code.html", "School Dress Code", dc, wa[0] if wa else "slide1.png", "Neat, uniform, proud"))

# ---------------- GALLERY ----------------
tabs = '<button class="on" data-f="all">All</button>' + "".join(
    f'<button data-f="{k}">{CAT_NAMES[k]} <small>{len(v)}</small></button>' for k, v in cats.items())
items = "".join(f'<figure data-c="{k}">{fig(f, CAT_NAMES[k], "zoom")}</figure>' for k, v in cats.items() for f in v)
gal = f'''<section class="wrap"><div class="tabs" role="tablist">{tabs}</div><div class="grid">{items}</div></section>'''
write("gallery.html", page("gallery.html", "Photo Gallery", gal, cats["republic-day"][0],
                            f"{sum(len(v) for v in cats.values())} photos from school life"))

# ---------------- CONTACT ----------------
ct = f'''
<section class="wrap two top">
  <div class="cinfo">
    <div>{ICON["pin"]}<div><h3>Address</h3><p>UNIQUE EDUCATIONAL SOCIETY,<br>{ADDR}</p></div></div>
    <div>{ICON["phone"]}<div><h3>Phone</h3><p><a href="tel:04023080613">{PHONE1}</a><br><a href="tel:+918333849481">{PHONE2}</a></p></div></div>
    <div>{ICON["mail"]}<div><h3>Email</h3><p><a href="mailto:{MAIL1}">{MAIL1}</a><br><a href="mailto:{MAIL2}">{MAIL2}</a></p></div></div>
    <div>{ICON["clock"]}<div><h3>Working hours</h3><p>School: 8:30 AM – 3:30 PM (Mon–Sat)<br>Study hours: 3:30 PM – 5:30 PM (Mon–Sat)</p></div></div>
  </div>
  <form class="panel cform" id="cform">
    <h2>Send us a message</h2>
    <label>Name<input name="name" required></label>
    <label>Phone<input name="phone" type="tel"></label>
    <label>Message<textarea name="msg" rows="5" required></textarea></label>
    <button class="btn" type="submit">Send via email</button>
    <p class="muted small">Opens your email app addressed to the school.</p>
  </form>
</section>
<section class="wrap"><iframe class="map" title="Map" loading="lazy" src="https://www.google.com/maps?q=Unique+High+School+Suryanagar+IDPL+Hyderabad&output=embed"></iframe></section>'''
write("contact.html", page("contact.html", "Contact", ct, "IMG_20221224_113759-scaled.jpg", "We'd love to hear from you"))

# ---------------- SECTION PAGES (content loaded from data/sections.json) ----------------
SEC_HERO = {"pre-primary": "pp-header-2.jpg", "primary": "pr-header-4.jpg", "high-school": "hs-header.jpg"}
for (h, t), key in zip(SECTIONS, ["pre-primary", "primary", "high-school"]):
    body = f'''<div id="section" data-key="{key}"><section class="wrap"><p class="muted">Loading…</p></section></div>'''
    write(h, page(h, t.split(" (")[0], body, SEC_HERO[key], t.split("(")[1].rstrip(")"), extra_js='<script src="js/sections.js"></script>').replace('<section class="pagehead"', {"pre-primary": '<section class="pagehead full pp"', "primary": '<section class="pagehead photo kg pr"', "high-school": '<section class="pagehead full hs"'}.get(key, '<section class="pagehead plain"'), 1))

print({k: len(v) for k, v in cats.items()})

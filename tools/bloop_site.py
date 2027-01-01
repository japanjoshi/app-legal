"""Builds Bloop's website (poop_logger/): the home page, the gut guides, and the support, privacy and terms pages
in one design, with the search basics every page needs (title, description, canonical, Open Graph, structured
data) and a sitemap. Run: python3 tools/bloop_site.py  (no dependencies). Guide text lives in bloop_guides.py."""
import html, json, re, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "poop_logger"
BASE = "https://japanjoshi.github.io/app-legal/poop_logger/"
APP = "https://apps.apple.com/app/bloop-poop-tracker-ibs-log/id6826648632"
APP_ID = "6826648632"
NAME = "Bloop: Poop Tracker & IBS Log"
# The date content last changed. Set it by hand when guide text changes, so dateModified stays honest.
TODAY = "2027-01-01"
PUBLISHED = "2026-12-27"
EMAIL = "japanjoshi1234@gmail.com"
e = html.escape

APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.37 12.6c-.02-2.2 1.8-3.26 1.88-3.31'
         '-1.03-1.5-2.62-1.7-3.18-1.72-1.35-.14-2.64.8-3.33.8-.69 0-1.74-.78-2.86-.76-1.47.02-2.83.86-3.59 2.17-1.53 2.65-.39 '
         '6.57 1.1 8.72.73 1.05 1.6 2.23 2.73 2.19 1.1-.04 1.51-.71 2.84-.71 1.32 0 1.7.71 2.86.69 1.18-.02 1.93-1.07 2.65-2.13'
         '.84-1.22 1.18-2.4 1.2-2.46-.03-.01-2.3-.88-2.32-3.49zM14.2 6.13c.6-.73 1.01-1.75.9-2.76-.87.04-1.92.58-2.54 1.31-.56'
         '.65-1.05 1.69-.92 2.68.97.08 1.96-.49 2.56-1.23z"/></svg>')
CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" '
         'stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" opacity=".18" fill="currentColor" '
         'stroke="none"/><path d="M7.5 12.5l3 3 6-7"/></svg>')


def badge(where: str) -> str:
    return (f'<a class="appstore" href="{APP}" data-where="{where}">{APPLE}'
            '<span><small>Download on the</small> <b>App Store</b></span></a>')


# ---------------------------------------------------------------------------------------------------------- Bristol
P, PL, PD = "#8A5A33", "#A9764A", "#5E3B1F"
BRISTOL = [
    # (type, app name, looks like, what it suggests, zone, svg body)
    (1, "Hard lumps", "Separate hard lumps, like nuts", "Spent a long time in the bowel. Often goes with constipation.", "hard",
     f'<g fill="{P}" stroke="{PD}" stroke-width="2"><circle cx="20" cy="38" r="9"/><circle cx="42" cy="30" r="8"/>'
     f'<circle cx="63" cy="39" r="10"/><circle cx="85" cy="30" r="8"/><circle cx="104" cy="39" r="7"/></g>'),
    (2, "Lumpy log", "Sausage-shaped but lumpy", "Still slow and hard to pass. Also often goes with constipation.", "hard",
     f'<g fill="{P}" stroke="{PD}" stroke-width="2"><circle cx="24" cy="34" r="12"/><circle cx="44" cy="31" r="13"/>'
     f'<circle cx="64" cy="35" r="12"/><circle cx="83" cy="31" r="13"/><circle cx="100" cy="34" r="11"/></g>'
     f'<path d="M24 30h76" stroke="{PL}" stroke-width="5" stroke-linecap="round" opacity=".6"/>'),
    (3, "Cracked log", "A sausage with cracks on the surface", "Easy to pass. One of the two types doctors call ideal.", "ideal",
     f'<rect x="12" y="20" width="96" height="28" rx="14" fill="{P}" stroke="{PD}" stroke-width="2"/>'
     f'<path d="M34 21l3 8M52 47l2-7M66 21l-2 9M84 47l3-8M96 22l-3 6" stroke="{PD}" stroke-width="2.4" stroke-linecap="round"/>'
     f'<path d="M24 27h70" stroke="{PL}" stroke-width="4" stroke-linecap="round" opacity=".55"/>'),
    (4, "Smooth log", "Smooth and soft, like a snake", "The easiest to pass. A common type.", "ideal",
     f'<path d="M14 42C34 18 56 50 78 30s26 4 30 0" fill="none" stroke="{PD}" stroke-width="24" stroke-linecap="round"/>'
     f'<path d="M14 42C34 18 56 50 78 30s26 4 30 0" fill="none" stroke="{P}" stroke-width="20" stroke-linecap="round"/>'
     f'<path d="M20 36C36 20 54 44 76 26" fill="none" stroke="{PL}" stroke-width="5" stroke-linecap="round" opacity=".6"/>'),
    (5, "Soft blobs", "Soft blobs with clear-cut edges", "Passes easily. Common now and then; lots of them leans loose.", "loose",
     f'<g fill="{PL}" stroke="{P}" stroke-width="2"><ellipse cx="25" cy="38" rx="15" ry="11"/>'
     f'<ellipse cx="60" cy="32" rx="16" ry="12"/><ellipse cx="95" cy="39" rx="14" ry="10"/></g>'),
    (6, "Mushy", "Fluffy pieces with ragged edges", "Moving through quickly. Often part of diarrhea.", "loose",
     f'<path d="M14 40c2-9 10-8 13-13 5-7 13-3 17-6 6-4 13 0 17-2 7-3 13 2 18 0 8-2 13 4 18 6 6 2 9 8 8 13-1 6-8 '
     f'8-14 8-6 0-9 3-16 2-7-1-10 2-17 1-8-1-11 2-18 0-7-1-11 1-17-1-6-2-10-3-9-8z" fill="{PL}" stroke="{P}" '
     f'stroke-width="2" stroke-dasharray="4 3"/>'),
    (7, "Liquid", "Watery, with no solid pieces", "Often goes with diarrhea. Drink fluids; see a doctor if it lasts over a week.", "loose",
     f'<ellipse cx="60" cy="40" rx="50" ry="13" fill="#C49A6C" opacity=".75"/><ellipse cx="60" cy="40" rx="50" ry="13" '
     f'fill="none" stroke="{P}" stroke-width="2"/><path d="M30 38c8-3 16-3 24 0M66 42c8-3 16-3 24 0" stroke="#E2C29C" '
     f'stroke-width="3" stroke-linecap="round" fill="none"/>'),
]


def bristol_svg(t: int, label: bool = False) -> str:
    body = BRISTOL[t - 1][5]
    aria = f'role="img" aria-label="Bristol type {t}: {e(BRISTOL[t - 1][2])}"' if label else 'aria-hidden="true"'
    return f'<svg viewBox="0 0 120 64" {aria}>{body}</svg>'


ZONE_PILL = {"hard": ("hard", "Hard"), "ideal": ("ideal", "Ideal"), "loose": ("loose", "Loose")}


def bristol_chart() -> str:
    rows = []
    for t, nm, looks, means, zone, _ in BRISTOL:
        cls, word = ZONE_PILL[zone]
        rows.append(f'<div class="t">{bristol_svg(t, True)}<div><b>Type {t}: {e(nm)}'
                    f'<span class="pill {cls}">{word}</span></b><span>{e(looks)}. {e(means)}</span></div></div>')
    return '<div class="chart">' + "".join(rows) + "</div>"


COLORS = [
    ("Brown, any shade", "#7B4A26", "ideal", "Normal", "Bile and digestion give poop its color. Light to dark brown is all usual."),
    ("Green", "#5F7A2C", "food", "Usually food", "Leafy greens, green coloring, or food moving through quickly."),
    ("Yellow and greasy", "#CFAE3E", "doctor", "Worth a check", "Can mean fat isn't being absorbed. Tell a doctor if it keeps happening."),
    ("Black", "#211C18", "doctor", "Check the cause", "Iron tablets, bismuth and licorice can darken it. Black and tarry with no reason: get seen the same day."),
    ("Red or maroon", "#A8342A", "doctor", "Check the cause", "Beets and red coloring can tint it. Blood is always worth telling a doctor about."),
    ("Pale, white or clay", "#DCCFB4", "doctor", "Worth a check", "Can mean bile isn't reaching the gut. With yellow skin or eyes, get seen the same day."),
]


def bristol_printable(up: str = "../") -> str:
    """The printable chart: an image search engines can show, and the PDFs (built by bloop_printables.py)."""
    p = f"{up}printables/bristol-stool-chart"
    return (f'<figure class="printable"><a href="{p}-letter.pdf"><img src="{p}.webp" width="1224" height="1584" loading="lazy" '
            'alt="Printable Bristol stool chart: the 7 types of poop from type 1, separate hard lumps, to type 7, watery, '
            'with when to see a doctor."></a><figcaption><b>Printable Bristol stool chart</b>One page to keep by the loo or '
            f'take to an appointment. <a href="{p}-letter.pdf">US Letter PDF</a> · <a href="{p}-a4.pdf">A4 PDF</a>. '
            'Free, no email needed.</figcaption></figure>')


def color_chart() -> str:
    out = []
    for name, hexv, cls, word, text in COLORS:
        out.append(f'<div class="sw"><i style="background:{hexv}"></i><b>{e(name)}</b> <span class="pill {cls}">{word}</span>'
                   f'<span>{e(text)}</span></div>')
    return '<div class="swatches">' + "".join(out) + "</div>"


# ------------------------------------------------------------------------------------------------------- page shell
def head(title, desc, path, image="img/og.png", ld=(), kind="website", noindex=False) -> str:
    url = BASE + path
    img = BASE + image
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, separators=(",", ":"))}</script>'
                  for x in ld)
    depth = path.count("/")
    up = "../" * depth
    robots = '<meta name="robots" content="noindex">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{robots}
<meta name="theme-color" content="#F4FAF2">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="Bloop">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="icon" href="{up}img/favicon.png">
<link rel="apple-touch-icon" href="{up}img/apple-touch-icon.png">
<link rel="preload" href="{up}assets/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/site.css">
<script src="{up}assets/analytics.js"></script>
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(up: str, active: str = "") -> str:
    def a(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{up}{href}"{cur}>{label}</a>'
    return f"""<header class="bar"><div class="wrap">
<a class="brand" href="{up}./"><img src="{up}img/icon-72.webp" alt="" width="36" height="36">Bloop</a>
<nav aria-label="Main">{a("./#how", "How it works", "how")}{a("guides/", "Gut guides", "guides")}{a("printables/", "Printables", "printables")}{a("./#pricing", "Pricing", "pricing")}{a("support.html", "Help", "help")}
<details class="menu"><summary>Menu</summary><div>{a("./#how", "How it works", "m-how")}{a("guides/", "Gut guides", "m-guides")}{a("printables/", "Printables", "m-printables")}{a("./#pricing", "Pricing", "m-pricing")}{a("support.html", "Help", "m-help")}</div></details>
<a class="btn gold" href="{APP}" data-where="header">Get the app</a></nav>
</div></header>
"""


def footer(up: str, guides) -> str:
    links = "".join(f'<li><a href="{up}guides/{g["slug"]}.html">{e(g["h1"] if len(g["h1"]) < 44 else g["short"])}</a></li>'
                    for g in guides[:7])
    return f"""<footer><div class="wrap">
<div class="cols">
<div><a class="brand" href="{up}./"><img src="{up}img/icon-72.webp" alt="" width="36" height="36">Bloop</a>
<p style="margin:0;max-width:30em">A private poop tracker and bowel movement log for iPhone. One tap to log, your normal at a glance,
and a report your doctor can read. No ads, no account.</p></div>
<div><h2 class="fh">Gut guides</h2><ul>{links}<li><a href="{up}guides/">All guides</a></li><li><a href="{up}guides/how-we-write.html">How we write them</a></li></ul></div>
<div><h2 class="fh">Free printables</h2><ul><li><a href="{up}printables/food-and-symptom-diary.html">Food and symptom diary</a></li>
<li><a href="{up}printables/bowel-movement-log.html">Bowel movement log</a></li>
<li><a href="{up}guides/bristol-stool-chart.html#the-7-types-at-a-glance">Bristol stool chart</a></li></ul></div>
<div><h2 class="fh">Bloop</h2><ul><li><a href="{APP}">Download on the App Store</a></li><li><a href="{up}support.html">Help and support</a></li>
<li><a href="{up}privacy.html">Privacy policy</a></li><li><a href="{up}terms.html">Terms of use</a></li>
<li><a href="mailto:{EMAIL}?subject=Bloop">Email us</a></li></ul></div>
</div>
<p class="note">© 2026 1213 Studios. Bloop is a record-keeping tool. It isn't a medical device and doesn't give medical advice.
If you notice blood, ongoing pain or a lasting change in your bowel habits, talk to your doctor.</p>
</div></footer>
<script src="{up}assets/site.js" defer></script>
</body>
</html>
"""


ORG = {"@type": "Organization", "@id": BASE + "#org", "name": "1213 Studios", "url": BASE,
       "logo": BASE + "img/icon.png", "email": EMAIL}
APP_LD = {
    "@context": "https://schema.org", "@type": "MobileApplication", "@id": BASE + "#app", "name": NAME,
    "alternateName": "Bloop", "operatingSystem": "iOS", "applicationCategory": "HealthApplication",
    "applicationSubCategory": "Poop tracker", "url": BASE, "downloadUrl": APP, "installUrl": APP,
    "image": BASE + "img/icon.png", "screenshot": [BASE + f"img/screens/{n}.webp" for n in
                                                     ("01-today", "02-your-normal", "03-log-details", "05-insights", "08-doctor-report")],
    "description": "A private poop tracker and bowel movement log. Log in one tap, see how long it's been against your "
                   "own usual, track Bristol stool type, color, food, water, sleep and stress, and share a PDF report "
                   "with your doctor. No ads, no account.",
    "featureList": ["One-tap bowel movement logging", "Bristol stool scale types", "Stool color and symptom flags",
                    "Your usual gap between movements", "Daily check-in: water, food, sleep, stress, medicines",
                    "Insights and food patterns", "Doctor report PDF", "Home Screen and Lock Screen widgets",
                    "No account, data stays on iPhone"],
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "description": "Free download with a free week; in-app purchases"},
    "publisher": ORG, "inLanguage": "en",
}


def crumbs_ld(items) -> dict:
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (n, p) in enumerate(items)]}


def faq_ld(faqs) -> dict:
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}}
        for q, a in faqs]}


# ------------------------------------------------------------------------------------------------------------- home
HOME_FAQ = [
    ("What is the best app to track bowel movements?",
     "Look for one that's quick enough to use every time, records the Bristol type, and keeps your data private. Bloop "
     "logs in one tap, learns your usual gap, adds Bristol type, color and symptoms if you want them, and makes a PDF "
     "for your doctor. It has no ads and no account."),
    ("How much does Bloop cost?",
     "Bloop starts with a free week of every feature: it's the weekly plan's free trial, and Bloop reminds you the "
     "day before it ends. After that it's the weekly plan, or a one-time unlock you pay for once. In the US that's "
     "$4.99 a week or $14.99 once. Prices are shown in your own currency before you buy and are lower in "
     "many countries. Cancel any time in Settings → your name → Subscriptions."),
    ("Is my poop log private?",
     "Yes. There's no account and no sign-in, and your log is stored on your iPhone, not on our servers. Nothing is "
     "shared unless you export a CSV or send a doctor report yourself. Reminder texts never mention bowel movements."),
    ("Can Bloop help with IBS or constipation?",
     "People use Bloop to track IBS, IBD, constipation, diarrhea or a new medicine. The daily check-in records food, "
     "water, sleep and stress next to your logs, and Insights shows what tends to go with your good and bad days. Bloop "
     "keeps the record; it doesn't diagnose or give medical advice."),
    ("Is Bloop on Android?",
     "Not yet. Bloop is for iPhone and iPad for now."),
    ("Does Bloop use the Bristol stool chart?",
     "Yes. After each log you can pick a Bristol type from 1 to 7 (up to two per visit), with simple pictures and names, "
     "plus color, amount, time on the toilet and flags such as blood, mucus, pain or urgency."),
    ("What happens to my log if I stop paying?",
     "It stays on your phone. You can always export it as a backup file or a spreadsheet, or delete it."),
    ("Who is Milo?",
     "Milo is Bloop's gut buddy. He explains what's normal when you start, reads your log back to you in plain words and "
     "offers short gut guides. He runs entirely on your phone; there's no AI chat and nothing you log leaves your iPhone."),
]


WORRIES = [  # (emoji, what brought them, guide slug)
    ("🎨", "My poop changed color", "poop-color-chart"),
    ("🧱", "I'm constipated", "constipation-relief"),
    ("💧", "I have diarrhea", "diarrhea-what-to-do"),
    ("🍽️", "Finding my IBS triggers", "ibs-food-diary"),
    ("😬", "Stress goes to my gut", "stress-and-your-gut"),
    ("🩺", "I'm seeing a doctor soon", "gastroenterologist-appointment"),
]


def home(guides) -> str:
    up = ""
    ld = [APP_LD, {"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "#site", "name": "Bloop", "url": BASE,
                   "publisher": ORG}, faq_ld(HOME_FAQ)]
    by = {g["slug"]: g for g in guides}
    worries = "".join(f'<a class="worry" href="guides/{slug}.html"><span aria-hidden="true">{icon}</span><b>{e(text)}</b>'
                      f'<small>{e(by[slug]["short"])}</small></a>' for icon, text, slug in WORRIES)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in HOME_FAQ)
    return head("Bloop: Poop Tracker App & Bowel Movement Log for iPhone",
                "The private poop tracker that spots what's changed. Log in one tap, track Bristol type, color and IBS "
                "symptoms, and share a report with your doctor. No account, no ads.", "", ld=ld) + header(up) + f"""
<main id="main">
<section class="hero">
  <div class="wrap">
    <div>
      <p class="kicker">Poop tracker and bowel movement log for iPhone</p>
      <h1>The private poop tracker that spots what's changed.</h1>
      <p class="lead">One tap when you go. Bloop learns your usual, tells you when something's different, and turns weeks
      of logs into a one-page report for your doctor.</p>
      <div class="cta-row">{badge("hero")}<span class="cta-note">Free for a week. No account, no ads.</span></div>
    </div>
    <div class="stage">
      <div class="phone"><img src="img/screens/01-today.webp" width="720" height="1564" fetchpriority="high"
        alt="Bloop's Today screen: 10 hours 48 minutes since the last movement, you usually go about once a day, and a Log a movement button."></div>
      <img class="milo" src="img/milo/happy.webp" alt="" width="480" height="480">
      <div class="bubble"><small>Milo</small>Right on your usual. Nice and regular.</div>
    </div>
  </div>
  <div class="wrap"><ul class="trust">
    <li>{CHECK}Stays on your iPhone</li><li>{CHECK}No account</li><li>{CHECK}No ads, ever</li><li>{CHECK}A report for your doctor</li>
  </ul></div>
</section>

<section id="how">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">How it works</p><h2>One tap, then Bloop does the noticing.</h2></div>
    <div class="steps">
      <div class="step"><h3>Log it</h3><p>One tap saves the time. Add the Bristol type, color and how it felt only if you want to.</p>
        <div class="crop"><img src="img/screens/03-log-details.webp" alt="Picking Bristol type 4, smooth log, after logging." width="720" height="1564" loading="lazy"></div></div>
      <div class="step"><h3>See your normal</h3><p>After a few logs Bloop knows your usual gap, time of day and type, and shows what's shifted.</p>
        <div class="crop"><img src="img/screens/02-your-normal.webp" alt="Your normal: you usually go about once a day, mostly in the morning, mostly type 4." width="720" height="1564" loading="lazy"></div></div>
      <div class="step"><h3>Share it</h3><p>Make a PDF for any date range: frequency, types, colors, flags and every entry.</p>
        <div class="crop"><img src="img/screens/08-doctor-report.webp" alt="The doctor report: 34 movements logged in 30 days, a PDF preview and a Make PDF report button." width="720" height="1564" loading="lazy"></div></div>
    </div>
  </div>
</section>

<section class="worries" id="guides">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Milo's gut guides</p><h2>What brought you here?</h2>
      <p class="lead">Short, calm guides written from NHS, US National Institutes of Health and other cited sources.</p></div>
    <div class="worry-grid">{worries}</div>
    <p class="more"><a href="guides/">All 10 guides, including the Bristol stool chart and when to see a doctor</a>
    · <a href="printables/">Free printables: food diary, bowel log and Bristol chart</a></p>
  </div>
</section>

<section class="features" id="features">
  <div class="wrap rows">
    <div class="row">
      <div>
        <p class="kicker">Insights</p>
        <h2>See what's changing, in plain words.</h2>
        <p>Every chart answers its question first. "Mostly steady, one longer gap" says more than a wall of lines.</p>
        <ul class="ticks"><li>A 10-second daily check-in: water, food, sleep, stress and medicines</li>
        <li>Patterns: what your good and bad days tend to line up with</li>
        <li>A PDF report your doctor can read in a minute</li></ul>
      </div>
      <div class="shot right"><div class="phone"><img src="img/screens/05-insights.webp" width="720" height="1564" loading="lazy"
        alt="Insights for the last 30 days: mostly steady, one longer gap, with a chart of gaps against your usual."></div>
        <img class="milo" src="img/milo/clipboard.webp" alt="" width="480" height="480" loading="lazy"></div>
    </div>
  </div>
</section>

<section class="private" id="privacy">
  <div class="wrap">
    <img class="milo-big" src="img/milo/shield.webp" alt="Milo, Bloop's gut buddy, holding a shield." width="480" height="480" loading="lazy">
    <div>
      <h2>It's your business.</h2>
      <p class="lead">Your log lives on your iPhone. No account to make, nothing sold, no ads, ever. Reminders never
      mention bowel movements, and you can export or delete everything any time.</p>
    </div>
  </div>
</section>

<section class="pricing" id="pricing">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Pricing</p><h2>Try it all free for a week.</h2>
      <p class="lead">Every feature is included, whichever you choose. Bloop is made by one independent developer, with no
      ads and no data selling.</p></div>
    <div class="plans">
      <div class="plan main"><h3>Weekly</h3>
        <p class="amount">Free <small>for 7 days</small></p><p class="then">Then $4.99 a week in the US. Bloop reminds you
        the day before your free week ends. Cancel any time.</p>
        <a class="btn gold" href="{APP}" data-where="pricing-weekly">Download and start your free week</a></div>
      <div class="plan"><h3>Pay once</h3>
        <p class="amount">$14.99 <small>once</small></p><p class="then">In the US. No subscription: it's yours for good,
        and you can restore it on a new phone.</p>
        <a class="btn line" href="{APP}" data-where="pricing-once">Download Bloop</a></div>
    </div>
    <p class="fine">You choose in the app after downloading. Prices show in your own currency before you confirm, and are
    lower in many countries. Both are shared with your family through Family Sharing. Payment is charged to your Apple ID.</p>
  </div>
</section>

<section id="faq">
  <div class="wrap">
    <div class="sec-head"><p class="kicker">Questions</p><h2>Good to know.</h2></div>
    <div class="faq-list">{faq}</div>
  </div>
</section>

<section class="closing">
  <div class="wrap">
    <img src="img/milo/wink.webp" alt="" width="480" height="480" loading="lazy">
    <h2>Know your normal by next week.</h2>
    <p>Bloop for iPhone and iPad. Free for a week, no account, no ads.</p>
    <div class="cta-row">{badge("closing")}</div>
  </div>
</section>
</main>
""" + footer(up, guides)


# ----------------------------------------------------------------------------------------------------------- guides
POSE = {"bristol-stool-chart": "clipboard", "how-often-should-you-poop": "thinking", "poop-color-chart": "surprised",
        "when-to-see-a-doctor-about-poop": "worried", "constipation-relief": "thinking", "diarrhea-what-to-do": "sad",
        "ibs-food-diary": "loving", "stress-and-your-gut": "sleepy", "gastroenterologist-appointment": "clipboard",
        "holiday-constipation": "celebrating", "kiwi-for-constipation": "happy"}
CTA = {
    "bristol-stool-chart": "Pick your Bristol type in one tap after each log, and see your usual type over weeks.",
    "how-often-should-you-poop": "Bloop learns your usual gap from a handful of logs and shows each day against it.",
    "poop-color-chart": "Note the color in one tap, so you won't have to remember it when a doctor asks.",
    "when-to-see-a-doctor-about-poop": "Bring dates, not guesses: Bloop's doctor report puts frequency, types and flags on one page.",
    "constipation-relief": "Track water, fiber and movement next to your logs, and see what tends to line up with your better days.",
    "diarrhea-what-to-do": "Log each visit and the check-in, so you know exactly how long it's lasted.",
    "ibs-food-diary": "Tag meals and foods in ten seconds a day. Insights compares the days after each one with the days without.",
    "stress-and-your-gut": "Rate stress from 1 to 5 in the daily check-in and see whether tense days tend to line up with what follows.",
    "gastroenterologist-appointment": "Log for two weeks, then make a PDF report for any date range to bring along.",
    "holiday-constipation": "Keep your log going on the road, and spot when you're drifting from your usual.",
    "kiwi-for-constipation": "Log each poop and its type for a week or two before you change what you eat, and keep going after, so you can see any change against your own usual.",
}


def guide_card(g, up) -> str:
    pose = POSE.get(g["slug"], "happy")
    return (f'<a class="card" href="{up}guides/{g["slug"]}.html"><img src="{up}img/milo/{pose}.webp" alt="" width="480" height="480" loading="lazy">'
            f'<div><b>{e(g["h1"])}</b><span>{e(g["short"])}</span><em>{g["minutes"]} min read</em></div></a>')


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]


def guide_page(g, guides) -> str:
    up = "../"
    path = f"guides/{g['slug']}.html"
    secs, toc = [], []
    for s in g["sections"]:
        body = s["html"].replace("{{bristol_chart}}", bristol_chart()).replace("{{color_chart}}", color_chart())
        body = body.replace("{{bristol_printable}}", bristol_printable())
        body = re.sub(r"(<table.*?</table>)", r'<div class="tablewrap">\1</div>', body, flags=re.S)
        if s.get("h2"):
            sid = s.get("id") or slugify(s["h2"])
            toc.append(f'<li><a href="#{sid}">{e(s["h2"])}</a></li>')
            secs.append(f'<h2 id="{sid}">{e(s["h2"])}</h2>{body}')
        else:
            secs.append(body)
    if len(secs) > 2:
        secs.insert(g.get("card_at", min(3, len(secs))), app_card(g))
    else:
        secs.append(app_card(g))
    faqs = [(f["q"], f["a"]) for f in g["faqs"]]
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    src = "".join(f'<li><a href="{e(s["url"])}" rel="noopener">{e(s["name"])}</a></li>' for s in g["sources"])
    rel = [x for x in guides if x["slug"] in g["related"]][:3]
    pose = POSE.get(g["slug"], "happy")
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": g["h1"], "description": g["description"],
           "image": [BASE + f"img/og/{g['slug']}.png"], "datePublished": PUBLISHED, "dateModified": TODAY,
           "author": {"@type": "Organization", "name": "Bloop", "url": BASE}, "publisher": ORG,
           "mainEntityOfPage": BASE + path, "isAccessibleForFree": True,
           "citation": [s["url"] for s in g["sources"]], "about": g["title"].split(":")[0]},
          crumbs_ld([("Bloop", ""), ("Gut guides", "guides/"), (g["h1"], path)]), faq_ld(faqs)]
    return head(g["title"], g["description"], path, image=f"img/og/{g['slug']}.png", ld=ld, kind="article") + header(up, "guides") + f"""
<main id="main">
<div class="art-head"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Bloop</a> › <a href="./">Gut guides</a> › {e(g["h1"])}</nav>
  <h1>{e(g["h1"])}</h1>
  <div class="meta"><img src="../img/milo/{pose}.webp" alt="" width="480" height="480"><span>By the Bloop team, from {g.get("from", "NHS, NIH and other cited sources")} · <a href="how-we-write.html">How we write</a></span>
    <span>Updated {date.fromisoformat(TODAY).strftime("%-d %B %Y")}</span><span>{g["minutes"]} min read</span></div>
  <div class="answer"><b>The short answer</b>{e(g["answer"])}</div>
  {f'<nav class="toc" aria-label="On this page"><b>On this page</b><ol>{"".join(toc)}</ol></nav>' if len(toc) > 3 else ""}
</div></div>
<article class="art"><div class="wrap">
{"".join(secs)}
<h2 id="questions">Common questions</h2>
<div class="faq-list">{faq_html}</div>
<div class="sources"><b>Sources</b><ol>{src}</ol>
<p class="disclaimer">General information, not medical advice, for adults. If something worries you, or you notice blood,
weight loss or a change that lasts three weeks or more, talk to a doctor. Black, tarry poop needs same-day advice.</p></div>
</div></article>
<section class="related"><div class="wrap"><div class="sec-head"><h2>Keep reading</h2></div>
<div class="cards">{"".join(guide_card(x, up) for x in rel)}</div></div></section>
</main>
""" + footer(up, guides)


def how_we_write(guides) -> str:
    up = "../"
    path = "guides/how-we-write.html"
    ld = [crumbs_ld([("Bloop", ""), ("Gut guides", "guides/"), ("How we write our guides", path)]),
          {"@context": "https://schema.org", "@type": "AboutPage", "name": "How we write Bloop's gut guides",
           "url": BASE + path, "publisher": ORG, "dateModified": TODAY}]
    return head("How We Write Bloop's Gut Guides: Sources and Corrections",
                "Who writes Bloop's gut guides, which sources we use, what we won't do, and how to report a mistake. "
                "The guides are not reviewed by a clinician.", path, ld=ld) + header(up, "guides") + f"""
<main id="main"><div class="plain"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="../">Bloop</a> › <a href="./">Gut guides</a> › How we write</nav>
<h1>How we write our gut guides</h1>
<p>Updated {date.fromisoformat(TODAY).strftime("%-d %B %Y")}.</p>
<h2>Who writes them</h2>
<p>Bloop is made by 1213 Studios, a one-person studio. The guides are written by the same independent developer who
makes the app. <b>They are not written or reviewed by a doctor, nurse or dietitian.</b> If a clinician ever reviews a
guide, that guide will say so, with their name. We will never invent a reviewer or a credential.</p>
<h2>Where the facts come from</h2>
<p>Every guide lists its sources at the end, and every medical claim should trace back to one of them. We use, in this
order:</p>
<ol>
<li>National health services and guideline bodies: the NHS and NICE in the UK, and the US National Institutes of
Health (NIDDK and MedlinePlus).</li>
<li>Guidelines from specialist societies, such as the British Society of Gastroenterology, the American College of
Gastroenterology, the American Gastroenterological Association and the British Dietetic Association.</li>
<li>Published research, cited with its journal and DOI, where a guideline doesn't cover the question.</li>
<li>Hospital patient pages, such as Cleveland Clinic, for plain-language explanations.</li>
</ol>
<h2>What we won't do</h2>
<ul>
<li><b>No diagnosis.</b> The guides explain what's common and when to get help. They can't tell you what's wrong.</li>
<li><b>No doses.</b> How much fiber, fluid or medicine is right for you is for you and your doctor, dietitian or
pharmacist.</li>
<li><b>Clear warning signs.</b> Every guide separates "see a doctor soon", "get seen the same day" and "call your
emergency number", and we list the warning signs before anything about the app.</li>
<li><b>No fear to sell the app.</b> Bloop is our own app, and the guides link to it. It keeps a record you can show a
doctor. It doesn't diagnose, treat or prevent anything.</li>
</ul>
<h2>Who the guides are for</h2>
<p>Adults. For babies and children, or if you're pregnant, ask your doctor, midwife or health visitor, because the
warning signs are different.</p>
<h2>Keeping them right</h2>
<p>Each guide shows the date it last changed. We recheck the guides against their sources when guidelines change, and
at least once a year. When we find or are told about a mistake, we fix it and update the date.</p>
<p><b>Spotted something wrong?</b> Email <a href="mailto:{EMAIL}?subject=Bloop%20guide%20correction">{EMAIL}</a> with
the page and what's wrong. We read every message.</p>
<p class="disclaimer">General information, not medical advice. If something worries you, talk to a doctor.</p>
</div></div></main>
""" + footer(up, guides)


def app_card(g) -> str:
    return (f'<aside class="app-card"><img src="../img/milo/proud.webp" alt="" width="480" height="480" loading="lazy">'
            f'<div><h3>Track it with Bloop</h3><p>{e(CTA.get(g["slug"], "Log in one tap and see what is normal for you."))}</p>'
            f'{badge("guide-" + g["slug"])}</div></aside>')


def guides_index(guides) -> str:
    up = "../"
    ld = [crumbs_ld([("Bloop", ""), ("Gut guides", "guides/")]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Gut guides", "url": BASE + "guides/",
           "hasPart": [{"@type": "Article", "headline": g["h1"], "url": BASE + f"guides/{g['slug']}.html"} for g in guides]}]
    return head("Gut Health Guides: Poop, Bristol Chart, IBS | Bloop",
                "Plain-English guides to poop: the Bristol stool chart, stool colors, how often to go, constipation, "
                "diarrhea, IBS food triggers and when to see a doctor.", "guides/", ld=ld) + header(up, "guides") + f"""
<main id="main">
<div class="art-head"><div class="wrap" style="width:var(--page)">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Bloop</a> › Gut guides</nav>
  <h1>Milo's gut guides</h1>
  <p class="lead">Calm, plain answers about poop and your gut, written from NHS, US National Institutes of Health and other cited sources. General information, never a diagnosis.</p>
</div></div>
<section style="padding-top:40px"><div class="wrap"><div class="cards">{"".join(guide_card(g, up) for g in guides)}</div></div></section>
</main>
""" + footer(up, guides)


# ------------------------------------------------------------------------------------------------------- printables
def downloads(slug: str, up: str, where: str) -> str:
    p = f"{up}printables/{slug}"
    return (f'<div class="dl"><a class="btn gold" href="{p}-letter.pdf" data-where="{where}-letter">Download PDF (US Letter)</a>'
            f'<a class="btn line" href="{p}-a4.pdf" data-where="{where}-a4">Download PDF (A4)</a></div>')


def printable_page(p, printables, guides) -> str:
    up = "../"
    path = f"printables/{p['slug']}.html"
    faqs = [(f["q"], f["a"]) for f in p["faqs"]]
    secs, toc = [], []
    for s in p["sections"]:
        sid = slugify(s["h2"])
        toc.append(f'<li><a href="#{sid}">{e(s["h2"])}</a></li>')
        secs.append(f'<h2 id="{sid}">{e(s["h2"])}</h2>{s["html"]}')
    card = (f'<aside class="app-card"><div class="crop-sm"><img src="../img/screens/{p["cta_shot"]}.webp" alt="{e(p["cta_alt"])}" '
            f'width="720" height="1564" loading="lazy"></div><div><h3>Rather log it on your phone?</h3><p>{e(p["cta"])}</p>'
            f'{badge("printable-" + p["slug"])}</div></aside>')
    secs.insert(2, card)  # after "how to use it", before the doctor and red-flag sections
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    src = "".join(f'<li><a href="{e(s["url"])}" rel="noopener">{e(s["name"])}</a></li>' for s in p["sources"])
    others = [x for x in printables if x["slug"] != p["slug"]]
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": p["h1"], "description": p["description"],
           "url": BASE + path, "dateModified": TODAY, "publisher": ORG, "isAccessibleForFree": True,
           "primaryImageOfPage": BASE + f"printables/{p['slug']}.webp",
           "hasPart": [{"@type": "DigitalDocument", "name": f"{p['card']} ({size})", "encodingFormat": "application/pdf",
                        "url": BASE + f"printables/{p['slug']}-{k}.pdf"} for k, size in (("letter", "US Letter"), ("a4", "A4"))],
           "citation": [s["url"] for s in p["sources"]]},
          crumbs_ld([("Bloop", ""), ("Printables", "printables/"), (p["card"], path)]), faq_ld(faqs)]
    return head(p["title"], p["description"], path, image=f"printables/{p['slug']}.webp", ld=ld) + header(up, "printables") + f"""
<main id="main">
<div class="art-head"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Bloop</a> › <a href="./">Printables</a> › {e(p["card"])}</nav>
  <h1>{e(p["h1"])}</h1>
  <div class="meta"><span>By the Bloop team · <a href="../guides/how-we-write.html">How we write</a></span>
    <span>Updated {date.fromisoformat(TODAY).strftime("%-d %B %Y")}</span><span>{e(p["pages"])} · US Letter and A4 · no email</span></div>
  {downloads(p["slug"], up, "printable-" + p["slug"] + "-top")}
  <div class="answer"><b>The short answer</b>{e(p["answer"])}</div>
  <figure class="preview"><a href="{p['slug']}-letter.pdf"><img src="{p['slug']}.webp" width="1224" height="1584" loading="lazy"
    alt="{e(p['card'])} printable, page 1: {e(p['short'])}."></a>
    <figcaption><p>Free to print and share. Print as many copies as you like.</p>{downloads(p["slug"], up, "printable-" + p["slug"])}</figcaption></figure>
</div></div>
<article class="art"><div class="wrap">
{"".join(secs)}
<h2 id="questions">Common questions</h2>
<div class="faq-list">{faq_html}</div>
<div class="sources"><b>Sources</b><ol>{src}</ol>
<p class="disclaimer">General information, not medical advice, for adults. A diary or log keeps a record; it can't diagnose
anything. If something worries you, talk to a doctor.</p></div>
</div></article>
<section class="related"><div class="wrap"><div class="sec-head"><h2>More free printables</h2></div>
<div class="cards">{"".join(printable_card(x, up) for x in others)}{bristol_card(up)}</div></div></section>
</main>
""" + footer(up, guides)


def printable_card(p, up) -> str:
    return (f'<a class="card" href="{up}printables/{p["slug"]}.html"><img src="{up}printables/{p["slug"]}.webp" alt="" '
            f'width="1224" height="1584" loading="lazy" class="sheet-thumb"><div><b>{e(p["card"])}</b><span>{e(p["short"])}</span>'
            f'<em>Free PDF</em></div></a>')


def bristol_card(up) -> str:
    return (f'<a class="card" href="{up}guides/bristol-stool-chart.html#the-7-types-at-a-glance"><img src="{up}printables/'
            'bristol-stool-chart.webp" alt="" width="1224" height="1584" loading="lazy" class="sheet-thumb"><div>'
            '<b>Bristol stool chart</b><span>The 7 types of poop on one page, with when to see a doctor</span><em>Free PDF</em></div></a>')


def printables_index(printables, guides) -> str:
    up = "../"
    path = "printables/"
    ld = [crumbs_ld([("Bloop", ""), ("Printables", path)]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free printable gut health trackers",
           "url": BASE + path, "hasPart": [{"@type": "WebPage", "name": p["h1"], "url": BASE + f"printables/{p['slug']}.html"}
                                           for p in printables]}]
    return head("Free Printable Poop, Bowel and Food Diaries (PDF) | Bloop",
                "Free printable PDFs for tracking your gut: a food and symptom diary, a bowel movement log and a Bristol "
                "stool chart. US Letter and A4, no email needed.", path, ld=ld) + header(up, "printables") + f"""
<main id="main">
<div class="art-head"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Bloop</a> › Printables</nav>
  <h1>Free printables for your gut</h1>
  <p class="lead">Paper trackers to print at home or take to an appointment. US Letter and A4 PDFs, free, with no email
  or sign-up.</p>
</div></div>
<section style="padding-top:36px"><div class="wrap">
<div class="cards">{"".join(printable_card(p, up) for p in printables)}{bristol_card(up)}</div>
<p class="fine">General information for adults, not medical advice. A paper record can't diagnose anything: take it to
your doctor or a dietitian.</p>
</div></section>
</main>
""" + footer(up, guides)


# ----------------------------------------------------------------------------------------------------- legal pages
def legal(name, title, desc, guides) -> str:
    src = (ROOT / f"{name}.html").read_text()
    body = re.search(r"<body[^>]*>(.*?)(?:<footer|</body>)", src, re.S).group(1)
    built = re.search(r'<div class="plain"><div class="wrap">\n(.*?)\n</div></div>\n</main>', src, re.S)
    if built:  # already built once: take the inner content back out
        body = built.group(1)
    body = fix_legal(name, body.strip())
    return head(title, desc, f"{name}.html") + header("", "help" if name == "support" else "") + \
        f'<main id="main"><div class="plain"><div class="wrap">\n{body}\n</div></div>\n</main>\n' + footer("", guides)


def fix_legal(name, body) -> str:
    """Bring the purchase wording up to date: everyone starts with a free week; prices vary by country."""
    if name == "support":
        body = re.sub(r"<h2>Free logging and Bloop Plus</h2>\s*<p>.*?</p>",
                      "<h2>The free week and Bloop Plus</h2>\n<p><b>Try everything free for a week.</b> After that, Bloop Plus "
                      "is a weekly plan or a one-time Lifetime unlock (in the US, $4.99 a week or $14.99 once). The app shows "
                      "the price in your own currency before you confirm, and prices are lower in many countries. Bloop "
                      "sends one note the day before a free week ends. Purchases are shared with your family through "
                      "Family Sharing. If you bought an earlier plan or the earlier one-time Bloop Plus, it stays active: "
                      "restore it from Settings on a new phone.</p>", body, flags=re.S)
        body = body.replace("The <b>Home Screen widget</b> is free:", "The <b>Home Screen widget</b>:")
    if name == "terms":
        body = re.sub(r"<h2>Free logging, Bloop Plus and purchases</h2>\s*<p>.*?</p>",
                      "<h2>Bloop Plus and purchases</h2>\n<p>Bloop Plus is sold through Apple's App Store and charged to your "
                      "Apple ID, at the price shown in the app before you confirm. Prices are set per country and shown "
                      "in your local currency.</p>", body, flags=re.S)
        body = body.replace("<li><b>Weekly plan:</b> for anyone who started it in versions 1.1 to 1.3.0, the same terms, renewing every week.</li>",
                            "<li><b>Weekly plan:</b> the same terms as the yearly plan, including the free week where it's offered, renewing every week.</li>")
        body = body.replace("If a plan ends, logging stays free and the log on your phone is never deleted",
                            "If a plan ends, the log on your phone is never deleted")
    return body


# ------------------------------------------------------------------------------------------------------- sitemap etc
def sitemap(guides, printables=()) -> str:
    urls = [("", "1.0"), ("guides/", "0.8")] + [(f"guides/{g['slug']}.html", "0.7") for g in guides] + \
           [("printables/", "0.6")] + [(f"printables/{p['slug']}.html", "0.6") for p in printables] + \
           [("guides/how-we-write.html", "0.3"), ("support.html", "0.4"), ("privacy.html", "0.2"), ("terms.html", "0.2")]
    items = "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}</urlset>\n'


def md(html: str) -> str:
    """Rough HTML -> Markdown for the guide bodies in llms-full.txt."""
    t = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',
               lambda m: f"[{m[2]}]({m[1] if m[1].startswith('http') else BASE + 'guides/' + m[1]})", html, flags=re.S)
    t = re.sub(r"</?(strong|b)>", "**", t)
    t = re.sub(r"</?(em|i)>", "_", t)
    t = re.sub(r"<li[^>]*>", "\n- ", t)
    t = re.sub(r"<h3[^>]*>", "\n\n### ", t)
    t = re.sub(r"</(p|ul|ol|h3)>", "\n", t)
    t = re.sub(r"</?(table|thead|tbody)[^>]*>", "\n", t)
    t = t.replace("{{bristol_chart}}", "\n".join(f"- Type {n} ({name}): {looks}. {means}" for n, name, looks, means, *_ in BRISTOL))
    t = t.replace("{{bristol_printable}}", f"Printable Bristol stool chart (one page, free): [US Letter PDF]({BASE}printables/bristol-stool-chart-letter.pdf), [A4 PDF]({BASE}printables/bristol-stool-chart-a4.pdf)")
    t = t.replace("{{color_chart}}", "\n".join(f"- {c}: {label}. {why}" for c, _h, _z, label, why in COLORS))
    t = re.sub(r"<tr[^>]*>\s*", "| ", t)
    t = re.sub(r"</t[dh]>\s*", " | ", t)
    t = re.sub(r"\|\s*</tr>\s*", "|\n", t)
    t = re.sub(r"(\| [^\n]*\|\n)(?=\| )", lambda m: m[1] + ("|" + " --- |" * (m[1].count("|") - 1) + "\n" if "<th" in html and "SEP" not in t else ""), t, count=1)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&nbsp;", " ").replace("&rsquo;", "’")
    t = re.sub(r"[ \t]+\n", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()


def llms_intro() -> str:
    feats = "\n".join(f"- {f}" for f in APP_LD["featureList"])
    return f"""# Bloop: Poop Tracker & IBS Log

> Bloop is a private poop tracker and bowel movement log for iPhone and iPad. You log a bowel movement in one tap, Bloop learns your usual gap between movements, and you can add Bristol stool type, color and symptoms, then share a PDF report with your doctor. No ads, no account, and the log stays on the phone.

- App Store: {APP}
- Platform: iPhone and iPad (iOS), English
- Developer: 1213 Studios, a one-person studio. Support: {EMAIL}
- Price: free download with a free week, then a weekly plan or a one-time Lifetime unlock ($4.99 a week or $14.99 once in the US; local prices are lower in many countries).
- Privacy: no account or sign-in; what you log is stored on the iPhone and is shared only when the user exports it or sends a report. The app sends anonymous usage stats (which screens and buttons are used, never what is logged), and users can turn them off.
- Milo, the in-app gut buddy, is rules-based and runs on the phone. There is no AI chat.
- Bloop keeps a record; it does not diagnose or give medical advice.

Features:
{feats}
"""


def llms_txt(guides) -> str:
    g = "\n".join(f"- [{x['title']}]({BASE}guides/{x['slug']}.html): {x['description']}" for x in guides)
    faq = "\n".join(f"- {q} {re.sub('<[^>]+>', '', a)}" for q, a in HOME_FAQ)
    return f"""{llms_intro()}
## Pages

- [Bloop home]({BASE}): what the app does, how it works, the Bristol chart, pricing and FAQ
- [Gut guides]({BASE}guides/): plain-English guides on poop, sourced from the NHS, NIDDK, MedlinePlus and others
- [Full text of every guide]({BASE}llms-full.txt): this file plus each guide in Markdown
- [Free printables]({BASE}printables/): a food and symptom diary (7 daily pages) and a bowel movement log (two weeks per page), US Letter and A4 PDF, no email

## Guides

{g}

## FAQ

{faq}

## Optional

- [Help and support]({BASE}support.html): logging, reminders, widgets, backups, restoring purchases
- [Privacy policy]({BASE}privacy.html)
- [Terms of use]({BASE}terms.html)
- [Sitemap]({BASE}sitemap.xml)
"""


def llms_full(guides) -> str:
    out = [llms_intro()]
    for x in guides:
        body = [f"\n---\n\n# {x['h1']}\n\nSource page: {BASE}guides/{x['slug']}.html\n\n**Short answer:** {md(x['answer'])}"]
        for sec in x["sections"]:
            body.append(f"## {sec['h2']}\n\n{md(sec['html'])}")
        if x.get("faqs"):
            body.append("## FAQ\n\n" + "\n\n".join(f"**{f['q']}** {md(f['a'])}" for f in x["faqs"]))
        if x.get("sources"):
            body.append("## Sources\n\n" + "\n".join(f"- [{s['name']}]({s['url']})" for s in x["sources"]))
        body.append("_This guide is general information, not medical advice. See a doctor about anything that worries you._")
        out.append("\n\n".join(body))
    return "\n".join(out) + "\n"


def main():
    sys.path.insert(0, str(Path(__file__).parent))
    from bloop_guides import GUIDES
    from bloop_printable_pages import PRINTABLES
    (ROOT / "guides").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(home(GUIDES))
    (ROOT / "guides" / "index.html").write_text(guides_index(GUIDES))
    for g in GUIDES:
        (ROOT / "guides" / f"{g['slug']}.html").write_text(guide_page(g, GUIDES))
    for name, title, desc in [
        ("support", "Bloop Help & Support: Poop Tracker App", "How to log, fix a log, set reminders, add widgets, back up, "
         "restore purchases and contact Bloop's developer."),
        ("privacy", "Bloop Privacy Policy", "Bloop keeps your poop log on your iPhone. No account, no ads. What the app "
         "stores, what anonymous stats it sends, and your choices."),
        ("terms", "Bloop Terms of Use", "The terms for using Bloop, the poop tracker and bowel movement log for iPhone, "
         "including purchases, the free week and cancelling.")]:
        (ROOT / f"{name}.html").write_text(legal(name, title, desc, GUIDES))
    (ROOT / "guides" / "how-we-write.html").write_text(how_we_write(GUIDES))
    (ROOT / "printables").mkdir(exist_ok=True)
    (ROOT / "printables" / "index.html").write_text(printables_index(PRINTABLES, GUIDES))
    for pr in PRINTABLES:
        (ROOT / "printables" / f"{pr['slug']}.html").write_text(printable_page(pr, PRINTABLES, GUIDES))
    (ROOT / "sitemap.xml").write_text(sitemap(GUIDES, PRINTABLES))
    (ROOT / "llms.txt").write_text(llms_txt(GUIDES))
    (ROOT / "llms-full.txt").write_text(llms_full(GUIDES))
    print("built", 5 + len(GUIDES) + 2 + len(PRINTABLES), "pages into", ROOT)


if __name__ == "__main__":
    main()

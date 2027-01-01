"""Builds Bloop's printables into poop_logger/printables/: a print page per printable, rendered by headless Chrome to
a Letter PDF, an A4 PDF and a WebP image (the image is what search engines can show). Run after bloop_site.py:

    uv run --with segno python3 tools/bloop_printables.py

Needs Google Chrome and cwebp. Wording follows the guides: general information, three red-flag tiers, no doses."""
import html
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import segno  # noqa: E402  (QR code, drawn as SVG)
from bloop_site import APP, BASE, BRISTOL, ZONE_PILL, bristol_svg  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "poop_logger" / "printables"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FONT = (Path(__file__).resolve().parent.parent / "poop_logger" / "assets" / "fonts" / "figtree-latin.woff2").as_uri()
e = html.escape


def qr_svg(ct: str = "printable-bristol") -> str:
    # Tagged so installs from each printable can be told apart (once the provider token pt is added).
    svg = segno.make(f"{APP}?ct={ct}", error="m").svg_inline(scale=3, dark="#1B4D24", border=0)
    return svg.replace("<svg ", '<svg role="img" aria-label="QR code for Bloop on the App Store" ', 1)


def bristol_page() -> str:
    rows = "".join(
        f'<div class="t {zone}">{bristol_svg(t, True)}<div class="n">{t}</div>'
        f'<div><b>{e(nm)}</b><span>{e(looks)}. {e(means)}</span></div>'
        f'<em>{ZONE_PILL[zone][1]}</em></div>'
        for t, nm, looks, means, zone, _ in BRISTOL)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Bristol stool chart (printable) | Bloop</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{BASE}guides/bristol-stool-chart.html">
<style>
@font-face {{ font-family: "Figtree"; font-weight: 300 900; src: url("{FONT}") format("woff2"); }}
@page {{ margin: 0; }}
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; }}
body {{ font: 400 10.8pt/1.3 "Figtree", -apple-system, sans-serif; color: #15211A; background: #fff;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.sheet {{ width: 100%; height: 100vh; padding: 12mm 13mm 9mm; display: flex; flex-direction: column; }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5pt solid #1B4D24; padding-bottom: 4mm; }}
h1 {{ font-size: 27pt; line-height: 1; margin: 0; color: #1B4D24; letter-spacing: -.02em; font-weight: 800; }}
header p {{ margin: 2mm 0 0; color: #4C5D51; font-size: 12pt; }}
.brand {{ text-align: right; color: #2F7D3A; font-weight: 800; font-size: 14pt; }}
.chart {{ display: grid; gap: 1.8mm; margin: 4mm 0 3.5mm; }}
.t {{ display: grid; grid-template-columns: 30mm 10mm 1fr 18mm; gap: 4mm; align-items: center;
  border: 1pt solid #D8E7DA; border-radius: 4mm; padding: 1.8mm 4mm; }}
.t svg {{ width: 30mm; height: auto; }}
.t .n {{ width: 10mm; height: 10mm; border-radius: 50%; background: #1B4D24; color: #FFD166; display: grid; place-items: center; font-weight: 800; font-size: 15pt; }}
.t b {{ display: block; font-size: 12.5pt; color: #1B4D24; }}
.t span {{ color: #2B3A30; }}
.t em {{ font-style: normal; font-weight: 800; font-size: 10pt; text-align: center; border-radius: 99px; padding: 1.2mm 0; }}
.hard em {{ background: #FCE7CF; color: #7A4410; }} .ideal em {{ background: #DDF2DF; color: #1B4D24; }} .loose em {{ background: #E3ECF8; color: #22456E; }}
.ideal {{ background: #F4FAF2; border-color: #2F7D3A; }}
.flags {{ border-radius: 4mm; background: #F4FAF2; padding: 2.8mm 4.5mm; font-size: 9.6pt; }}
.flags p {{ margin: 0 0 1.4mm; }} .flags p:last-child {{ margin: 0; }}
.flags strong {{ color: #1B4D24; }}
footer {{ margin-top: auto; padding-top: 4mm; display: flex; gap: 5mm; align-items: center; font-size: 8.6pt; color: #4C5D51; }}
footer div {{ flex: 1; }}
footer svg {{ width: 21mm; height: 21mm; flex: none; }}
footer b {{ color: #1B4D24; }}
</style></head>
<body><div class="sheet">
<header><div><h1>Bristol stool chart</h1><p>The 7 types of poop. Types 3 and 4 are the easiest to pass. What matters most is a change that lasts.</p></div>
<div class="brand">Bloop</div></header>
<div class="chart">{rows}</div>
<div class="flags">
<p><strong>See a doctor soon</strong> if a change in your bowel habits lasts more than 3 weeks, you see blood in your poop,
you've lost weight without trying, bowel cancer runs in your family, or symptoms wake you at night.</p>
<p><strong>Get seen the same day</strong> for black, sticky or tar-like poop with no food or medicine to explain it, pale poop with
yellow skin or eyes, bloody diarrhea, or constipation with fever or vomiting.</p>
<p><strong>Call 911 (US), 999 (UK), 112 (EU) or your local emergency number</strong> for heavy bleeding, sudden severe belly pain,
vomiting blood, or feeling faint or confused.</p>
</div>
<footer>{qr_svg()}<div><b>Track your type in one tap with Bloop</b>, the private poop tracker for iPhone. Scan the code, or
search "Bloop poop tracker" on the App Store. Full guide: {e(BASE)}guides/bristol-stool-chart.html<br>
General information for adults, not medical advice. The scale was developed by Ken Heaton and colleagues in Bristol and
validated in 1997 (Lewis SJ, Heaton KW. Scand J Gastroenterol 1997;32:920-4). © 2027 1213 Studios.</div></footer>
</div></body></html>
"""


SHEET_CSS = """
@font-face { font-family: "Figtree"; font-weight: 300 900; src: url("FONT") format("woff2"); }
@page { margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { font: 400 10pt/1.3 "Figtree", -apple-system, sans-serif; color: #15211A; background: #fff;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.sheet { width: 100%; height: 100vh; padding: 11mm 12mm 8mm; display: flex; flex-direction: column; overflow: hidden;
  break-after: page; }
.sheet:last-child { break-after: auto; }
.top { display: flex; justify-content: space-between; align-items: flex-end; gap: 6mm; border-bottom: 2.2pt solid #1B4D24; padding-bottom: 2.6mm; }
h1 { font-size: 21pt; line-height: 1; margin: 0; color: #1B4D24; letter-spacing: -.02em; font-weight: 800; }
.top p { margin: 1.4mm 0 0; color: #4C5D51; font-size: 9.6pt; }
.fill { display: flex; gap: 5mm; font-weight: 700; color: #1B4D24; white-space: nowrap; }
.fill span { display: inline-block; border-bottom: .8pt solid #8FA596; min-width: 30mm; margin-left: 1.5mm; }
.chips { display: grid; gap: 2.4mm; margin: 3.4mm 0; }
.chip { border: 1pt solid #D8E7DA; border-radius: 3mm; padding: 2mm 3mm; font-size: 9pt; }
.chip b { display: block; color: #1B4D24; font-size: 9pt; margin-bottom: 1.2mm; }
.dots { white-space: nowrap; } .dots i { display: inline-block; width: 3.6mm; height: 3.6mm; border: .9pt solid #8FA596; border-radius: 50%; margin-right: 1mm; vertical-align: middle; }
.glasses i { border-radius: .8mm .8mm 1.6mm 1.6mm; width: 3.4mm; height: 4.6mm; margin-right: 1.1mm; }
.line { display: block; border-bottom: .8pt solid #B7C7BB; height: 5mm; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; }
th { text-align: left; font-size: 8.6pt; color: #fff; background: #1B4D24; padding: 1.6mm 2mm; font-weight: 700; }
th:first-child { border-top-left-radius: 2mm; } th:last-child { border-top-right-radius: 2mm; }
td { border-bottom: .8pt solid #D8E7DA; border-right: .8pt solid #EBF1EC; padding: 0 2mm; vertical-align: middle; }
td:last-child { border-right: 0; }
tbody tr:nth-child(even) td { background: #F7FBF6; }
.key { font-size: 8.4pt; color: #4C5D51; margin: 2mm 0 0; }
.key b { color: #1B4D24; }
.note { margin-top: 2.4mm; border-radius: 3mm; background: #F4FAF2; padding: 2.2mm 3.4mm; font-size: 8.6pt; }
.note strong { color: #1B4D24; }
.foot { margin-top: auto; padding-top: 2.6mm; display: flex; gap: 4mm; align-items: center; font-size: 7.8pt; color: #4C5D51; }
.foot div { flex: 1; } .foot b { color: #1B4D24; }
.foot svg { width: 15mm; height: 15mm; flex: none; }
"""


def sheet_foot(ct: str, guide: str) -> str:
    return (f'<div class="foot">{qr_svg(ct)}<div><b>Rather log it on your phone?</b> Bloop, the private poop tracker for iPhone, '
            f'keeps this record for you and turns it into a report for your doctor. Scan the code, or search "Bloop poop '
            f'tracker" on the App Store. How to use this sheet: {e(BASE)}{guide}<br>General information for adults, not '
            'medical advice. © 2027 1213 Studios.</div></div>')


FLAGS = ('<div class="note"><strong>See a doctor soon</strong> for a change in bowel habits lasting more than 3 weeks, '
         'blood in your poop, or weight loss you can\'t explain. <strong>Same day</strong> for black, tarry poop or pale '
         'poop with yellow skin or eyes. <strong>Emergency</strong> (911 US, 999 UK, 112 EU) for heavy bleeding or '
         'sudden severe belly pain.</div>')


def diary_page() -> str:
    """Food and symptom diary: one day per page, seven pages (a week)."""
    rows = "".join("<tr><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(11))
    dots = lambda n: '<span class="dots">' + "<i></i>" * n + "</span>"  # noqa: E731
    sheets = "".join(f"""<section class="sheet">
<div class="top"><div><h1>Food and symptom diary</h1><p>Write down what you eat and drink, and how your gut feels after.
Patterns show up over a week or two.</p></div><div class="fill">Day {d} of 7<span style="min-width:34mm">Date</span></div></div>
<div class="chips" style="grid-template-columns:1.05fr 1.1fr 1.05fr 1fr">
<div class="chip"><b>Sleep last night</b>Hours <span class="line" style="display:inline-block;width:10mm;height:3mm"></span>
&nbsp;Quality<br>Poor {dots(5)} Good</div>
<div class="chip"><b>Stress today</b>Low {dots(5)} High<br>&nbsp;</div>
<div class="chip"><b>Water and drinks (glasses)</b><span class="dots glasses">{"<i></i>" * 8}</span><br>One box per glass or cup</div>
<div class="chip"><b>Medicines, supplements, period</b><span class="line"></span></div>
</div>
<table><colgroup><col style="width:15mm"><col><col style="width:46mm"><col style="width:27mm"><col style="width:34mm"></colgroup>
<thead><tr><th>Time</th><th>What I ate or drank (and roughly how much)</th><th>Symptoms after, and when</th><th>Poop (type 1–7)</th><th>Notes</th></tr></thead>
<tbody>{rows}</tbody></table>
<div class="key"><b>Symptom key, with 1 mild, 2 moderate, 3 severe:</b> Bl bloating · Pa pain · Ga gas · Ur urgency ·
He heartburn · Na nausea · Ti tiredness. Example: "Bl2 Pa1, 1 h after". Poop types: see the Bristol key on the bowel log or our Bristol chart.</div>
<div class="chips" style="grid-template-columns:1fr 2fr;margin-bottom:0">
<div class="chip"><b>Today overall, my gut was</b>Great {dots(5)} Rough</div>
<div class="chip"><b>Anything else (exercise, travel, a big meal, eating late)</b><span class="line"></span></div>
</div>
<div class="note"><strong>A diary shows what tends to go together, not what causes what.</strong> Bring it to your doctor
or a dietitian, and check with them before cutting out whole foods or food groups.</div>
{sheet_foot("printable-food-diary", "printables/food-and-symptom-diary.html")}
</section>""" for d in range(1, 8))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Food and symptom diary (printable) | Bloop</title>
<meta name="robots" content="noindex"><style>{SHEET_CSS.replace("FONT", FONT)}
tbody td {{ height: 12.4mm; }}</style></head><body>{sheets}</body></html>"""


def bowel_log_page() -> str:
    """Bowel movement log: two weeks on one page, with a Bristol key."""
    key = "".join(f'<div class="bk">{bristol_svg(t)}<b>{t}</b><span>{e(nm)}</span></div>' for t, nm, *_ in BRISTOL)
    box = '<i class="bx"></i>'
    rows = "".join(f"<tr><td><b>{n}</b></td><td></td><td></td><td></td><td></td>"
                   f'<td class="flags">{box}{box}{box}{box}</td><td></td></tr>' for n in range(1, 15))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Bowel movement log (printable) | Bloop</title>
<meta name="robots" content="noindex"><style>{SHEET_CSS.replace("FONT", FONT)}
.bristolkey {{ display: grid; grid-template-columns: repeat(7, 1fr); gap: 1.6mm; margin: 3mm 0; }}
.bk {{ border: 1pt solid #D8E7DA; border-radius: 2.6mm; padding: 1.4mm 1mm 1.2mm; text-align: center; font-size: 7.6pt; line-height: 1.15; color: #4C5D51; }}
.bk svg {{ width: 100%; height: 8mm; }} .bk b {{ display: block; color: #1B4D24; font-size: 10pt; }}
tbody td {{ height: 10.6mm; }} td b {{ color: #1B4D24; }}
td.flags {{ white-space: nowrap; }}
.bx {{ display: inline-block; width: 3.6mm; height: 3.6mm; border: .9pt solid #8FA596; border-radius: .8mm; margin-right: 2.2mm; vertical-align: middle; }}
th small {{ display: block; font-weight: 600; opacity: .85; font-size: 7.4pt; letter-spacing: .02em; }}
</style></head><body><section class="sheet">
<div class="top"><div><h1>Bowel movement log</h1><p>Two weeks on one page. One row per day: write the time and Bristol type
of each poop.</p></div><div class="fill">From<span>Date</span></div></div>
<div class="bristolkey">{key}</div>
<table><colgroup><col style="width:9mm"><col style="width:21mm"><col style="width:27mm"><col style="width:27mm"><col style="width:27mm"><col style="width:32mm"><col></colgroup>
<thead><tr><th>Day</th><th>Date</th><th>1st: time, type</th><th>2nd: time, type</th><th>3rd: time, type</th>
<th>Flags<small>blood · pain · strain · urgent</small></th><th>Color, food, medicines, stress</th></tr></thead>
<tbody>{rows}</tbody></table>
<div class="key"><b>Tips.</b> A day with no poop is worth a row too: write "none". Types 3 and 4 are the easiest to pass.
What matters most is a change from your usual that lasts.</div>
{FLAGS}
{sheet_foot("printable-bowel-log", "printables/bowel-movement-log.html")}
</section></body></html>"""


def chrome(*args: str) -> None:
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--hide-scrollbars",
                    "--allow-file-access-from-files", *args], check=True, capture_output=True, timeout=120)


def render(name: str, page: str) -> None:
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / f"{name}.html"  # never in OUT: printables/<name>.html is the landing page
        src.write_text(page)
        for paper, (w_in, h_in) in {"letter": (8.5, 11), "a4": (8.27, 11.69)}.items():
            # A print stylesheet can't pick the paper for headless Chrome, so each size gets its own @page size.
            sized = Path(tmp) / f"{paper}.html"
            sized.write_text(page.replace("@page { margin: 0; }", f"@page {{ size: {w_in}in {h_in}in; margin: 0; }}"))
            chrome(f"--print-to-pdf={OUT / f'{name}-{paper}.pdf'}", sized.as_uri())
        png = Path(tmp) / "shot.png"
        chrome(f"--screenshot={png}", "--window-size=816,1056", "--force-device-scale-factor=1.5", src.as_uri())
        subprocess.run(["cwebp", "-quiet", "-q", "82", str(png), "-o", str(OUT / f"{name}.webp")], check=True)


if __name__ == "__main__":
    render("bristol-stool-chart", bristol_page())
    render("food-and-symptom-diary", diary_page())
    render("bowel-movement-log", bowel_log_page())
    for f in sorted(OUT.iterdir()):
        print(f.name, f.stat().st_size)

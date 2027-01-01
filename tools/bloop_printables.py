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
QR_URL = APP + "?ct=printable-bristol"  # tagged so installs from the printable can be told apart (with pt, once set)


def qr_svg() -> str:
    svg = segno.make(QR_URL, error="m").svg_inline(scale=3, dark="#1B4D24", border=0)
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


def chrome(*args: str) -> None:
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--hide-scrollbars",
                    "--allow-file-access-from-files", *args], check=True, capture_output=True, timeout=120)


def render(name: str, page: str) -> None:
    OUT.mkdir(exist_ok=True)
    src = OUT / f"{name}.html"
    src.write_text(page)
    with tempfile.TemporaryDirectory() as tmp:
        for paper, (w_in, h_in) in {"letter": (8.5, 11), "a4": (8.27, 11.69)}.items():
            # A print stylesheet can't pick the paper for headless Chrome, so each size gets its own @page size.
            sized = Path(tmp) / f"{paper}.html"
            sized.write_text(page.replace("@page { margin: 0; }", f"@page {{ size: {w_in}in {h_in}in; margin: 0; }}"))
            chrome(f"--print-to-pdf={OUT / f'{name}-{paper}.pdf'}", sized.as_uri())
        png = Path(tmp) / "shot.png"
        chrome(f"--screenshot={png}", "--window-size=816,1056", "--force-device-scale-factor=1.5", src.as_uri())
        subprocess.run(["cwebp", "-quiet", "-q", "82", str(png), "-o", str(OUT / f"{name}.webp")], check=True)
    src.unlink()  # the print page is only a source for the files; the guide links to the PDFs and shows the image


if __name__ == "__main__":
    render("bristol-stool-chart", bristol_page())
    for f in sorted(OUT.iterdir()):
        print(f.name, f.stat().st_size)

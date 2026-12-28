"""Share images (1200x630) for Bloop's home page and each guide. Run: uv run --with pillow python tools/bloop_og.py"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
IMG = HERE.parent / "poop_logger" / "img"
FONT = HERE / "fonts" / "Figtree.ttf"
PAPER, DEEP, GREEN, MUTED, GOLD = (244, 250, 242), (27, 77, 36), (47, 125, 58), (76, 93, 81), (255, 209, 102)


def font(size, weight="ExtraBold"):
    f = ImageFont.truetype(str(FONT), size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    return lines + [cur]


def phone(screen, width):
    s = Image.open(screen).convert("RGB")
    s = s.resize((width, round(width * s.height / s.width)), Image.LANCZOS)
    pad = round(width * .035)
    body = Image.new("RGBA", (width + 2 * pad, s.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", body.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *body.size], radius=round(width * .16), fill=255)
    body.paste((15, 17, 19, 255), (0, 0), m)
    sm = Image.new("L", s.size, 0); ImageDraw.Draw(sm).rounded_rectangle([0, 0, *s.size], radius=round(width * .13), fill=255)
    body.paste(s, (pad, pad), sm)
    return body


def card(title, kicker, milo, out, screen=None):
    im = Image.new("RGB", (1200, 630), PAPER)
    d = ImageDraw.Draw(im)
    d.ellipse([760, -160, 1420, 500], fill=(221, 242, 223))
    icon = Image.open(IMG / "icon.png").convert("RGBA").resize((64, 64))
    mask = Image.new("L", (64, 64), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, 64, 64], radius=15, fill=255)
    im.paste(icon, (72, 64), mask)
    d.text((152, 72), "Bloop", font=font(40), fill=DEEP)
    d.text((72, 168), kicker, font=font(28, "Bold"), fill=GREEN)
    size = 72 if len(title) < 34 else 60
    f = font(size)
    y = 214
    for line in wrap(d, title, f, 640 if screen else 700)[:4]:
        d.text((72, y), line, font=f, fill=DEEP); y += round(size * 1.08)
    d.rounded_rectangle([72, 540, 390, 586], radius=23, fill=GOLD)
    d.text((96, 549), "Poop tracker for iPhone", font=font(22, "Bold"), fill=DEEP)
    if screen:
        p = phone(screen, 300)
        shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([800, 70, 800 + p.width, 70 + p.height], radius=48, fill=(27, 77, 36, 70))
        im.paste(shadow.filter(ImageFilter.GaussianBlur(24)), (0, 14), shadow.filter(ImageFilter.GaussianBlur(24)))
        im.paste(p, (800, 60), p)
    m = Image.open(IMG / "milo" / f"{milo}.webp").convert("RGBA")
    m.thumbnail((300, 300) if screen else (380, 380))
    pos = (690, 330) if screen else (770, 170)
    im.paste(m, pos, m)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, optimize=True)


def main():
    sys.path.insert(0, str(HERE))
    from bloop_guides import GUIDES
    from bloop_site import POSE
    card("Know what's normal for you.", "Poop tracker & bowel movement log", "happy", IMG / "og.png", IMG / "screens" / "01-today.webp")
    for g in GUIDES:
        card(g["h1"], "Milo's gut guides", POSE.get(g["slug"], "happy"), IMG / "og" / f"{g['slug']}.png")
    print("share images:", 1 + len(GUIDES))


if __name__ == "__main__":
    main()

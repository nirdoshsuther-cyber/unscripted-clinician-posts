"""Render an Instagram carousel (1080x1350 JPEGs) in The Unscripted Clinician v2 theme.
Usage: python3 tools/build_v2.py <spec.json> <outdir>

spec.json: {"slides": [ {"theme": "cover-photo"|"cover-split"|"dark"|"light", "html": "..."} | "<html, light>" ], "caption": "..."}
- "cover-photo": full-bleed studio portrait, navy fade at the bottom where the hook sits
- "cover-split": hook on a navy panel left, portrait panel right
- "dark":  navy slide (use for the final call-to-action)
- "light": warm paper slide (use for the teaching slides)
- "journal": notebook-grid paper (light colours) for reflective / behind-the-scenes posts; pairs with
  .polaroid (white frame, add style='--r:-3deg' to tilt) + .tape, .cap (handwritten caption), .year (big numeral)
Every slide gets the footer: round headshot, name, logo, page counter.

Classes: kicker, h1, h2, p, ul/li, .hl (coral), .tl (teal), .b (bold ink), .card, .opt (answer option with
<span class='l'>A</span>), .q (Fraunces italic quote), .small, .cta (coral call-to-action box).
"""
import json, sys, pathlib, base64, glob

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / "tools" / "fonts"


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


PM = "permanent-marker/permanent-marker-latin-400-normal.woff2"
JBM = "fontsource-jetbrains-mono-5.3.1/package/files/jetbrains-mono-latin-700-normal.woff2"
INT = "v2/inter-latin-500-normal.woff2"

# Every family maps to Permanent Marker (one weight only; bold/italic collapse),
# except LG/LGC, which keep the original un/SCRIPTED clinician lockup.
FONT_CSS = "".join(
    f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b64(F / PM)});font-weight:{w};font-style:{st}}}"
    for fam, w, st in [
        ("IT", 600, "normal"), ("IT", 800, "normal"),
        ("IN", 400, "normal"), ("IN", 500, "normal"), ("IN", 600, "normal"),
        ("FR", 500, "italic"),
        ("JB", 500, "normal"), ("JB", 700, "normal"),
    ]
) + (
    f"@font-face{{font-family:'LG';src:url(data:font/woff2;base64,{b64(F / JBM)});font-weight:700;font-style:normal}}"
    f"@font-face{{font-family:'LGC';src:url(data:font/woff2;base64,{b64(F / INT)});font-weight:500;font-style:normal}}"
)

PORTRAIT = "data:image/jpeg;base64," + b64(ROOT / "assets" / "portrait.jpg")
HEADSHOT = "data:image/jpeg;base64," + b64(ROOT / "assets" / "headshot.jpg")

# Copyright line printed on every slide
COPYRIGHT = f"\u00a9 {__import__('datetime').date.today().year} Dr. Nirdosh Rassani \u00b7 @nirdosh_odhano"

# Palette
NAVY, NAVY2, PAPER, INK, BODY, CORAL, CORAL_L, TEAL, TEAL_L, LINE = (
    "#0D1B2A", "#14263A", "#F4F1EA", "#0D1B2A", "#334152", "#D9472F", "#FF6B4F", "#0E8F80", "#4FD8C4", "#E0DACE")

CSS = f"""
*{{box-sizing:border-box}}
body{{margin:0;width:1080px;height:1350px;overflow:hidden;font-family:'IN',sans-serif;-webkit-font-smoothing:antialiased}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden}}
.light{{background:{PAPER};color:{INK}}}
.dark,.cover-photo,.cover-split{{background:radial-gradient(1200px 900px at 85% 100%,{NAVY2} 0%,{NAVY} 60%);color:#F6F4EF}}
.cover-photo{{background:linear-gradient(180deg,rgba(13,27,42,0) 42%,rgba(13,27,42,.8) 58%,{NAVY} 72%),url({PORTRAIT}) center top/1080px auto no-repeat,{NAVY}}}
.cover-photo .in{{top:84px;bottom:84px;justify-content:flex-end}}
.cover-split .pic{{position:absolute;right:0;top:0;width:500px;height:1350px;background:url({PORTRAIT}) -300px 0/auto 1350px no-repeat}}
.cover-split .pic:after{{content:'';position:absolute;left:0;top:0;bottom:0;width:10px;background:{CORAL}}}
.cover-split .in{{left:72px;right:560px;top:96px;bottom:84px;justify-content:space-between}}
.cover-split h1{{font-size:74px}}
.pill{{display:inline-flex;align-self:flex-start;background:{NAVY};color:{TEAL_L};font-family:'JB';font-weight:700;font-size:22px;letter-spacing:.18em;text-transform:uppercase;padding:14px 22px;border-radius:40px;gap:14px;align-items:center}}
.pill:before{{content:'';width:12px;height:12px;border-radius:50%;background:{CORAL}}}
.sig{{display:flex;flex-direction:column;gap:4px}}
.sig b{{font-family:'IT';font-weight:600;font-size:28px;color:#fff}}
.sig span{{font-size:20px;letter-spacing:.04em;color:#9AA5B3}}
.in{{position:absolute;left:84px;right:84px;top:96px;bottom:190px;display:flex;flex-direction:column;justify-content:center}}
.kicker{{font-family:'JB';font-weight:700;font-size:24px;letter-spacing:.18em;text-transform:uppercase;margin:0 0 34px;display:flex;align-items:center;gap:16px}}
.kicker:before{{content:'';width:14px;height:14px;border-radius:50%;background:{CORAL}}}
.light .kicker{{color:{TEAL}}} .dark .kicker,.cover-photo .kicker,.cover-split .kicker{{color:{TEAL_L}}}
h1{{font-family:'IT';font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.025em;margin:0 0 34px}}
h2{{font-family:'IT';font-weight:800;font-size:70px;line-height:1.06;letter-spacing:-.02em;margin:0 0 44px}}
p,li{{font-size:40px;line-height:1.4;margin:0}}
.light p,.light li{{color:{BODY}}} .dark p,.dark li,.cover-photo p,.cover-split p{{color:#C7CED8}}
.hl{{color:{CORAL}}} .dark .hl,.cover-photo .hl,.cover-split .hl{{color:{CORAL_L}}}
.tl{{color:{TEAL}}} .dark .tl{{color:{TEAL_L}}}
.b{{font-weight:600;color:{INK}}} .dark .b,.cover-photo .b,.cover-split .b{{color:#fff}}
ul{{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:34px}}
li{{position:relative;padding-left:58px}}
li:before{{content:'';position:absolute;left:0;top:22px;width:30px;height:4px;border-radius:2px;background:{CORAL}}}
.card{{background:#fff;border:2px solid {LINE};border-radius:28px;padding:34px 40px}}
.dark .card{{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.12)}}
.opts{{display:flex;flex-direction:column;gap:22px}}
.opt{{display:flex;align-items:center;gap:28px;font-family:'IN';font-weight:500;font-size:40px;color:{INK}}}
.opt .l{{flex:none;width:72px;height:72px;border-radius:50%;background:{NAVY};color:#fff;font-family:'IT';font-weight:800;font-size:38px;display:flex;align-items:center;justify-content:center}}
.q{{font-family:'FR';font-style:italic;font-weight:500;font-size:46px;line-height:1.3}}
.small{{font-size:26px;line-height:1.45}} .light .small{{color:#6B7380}} .dark .small{{color:#8F9AA8}}
.cta{{background:{CORAL};color:#fff;border-radius:28px;padding:40px 44px}}
.cta p{{color:#fff!important}}
.foot{{position:absolute;left:84px;right:84px;bottom:56px;display:flex;align-items:center;gap:18px}}
.ava{{width:88px;height:88px;flex:none;border-radius:50%;background:{NAVY} url({HEADSHOT}) center/cover;border:3px solid {CORAL};box-shadow:0 0 0 5px rgba(217,71,47,.12)}}
.nm{{display:flex;flex-direction:column;gap:2px}}
.nm b{{font-family:'IT';font-weight:600;font-size:26px}}
.nm span{{font-size:19px;letter-spacing:.04em}}
.light .nm span{{color:#6B7380}} .dark .nm span{{color:#9AA5B3}}
.logo{{margin-left:auto;font-family:'LG';font-weight:700;font-size:22px;display:flex;align-items:baseline;gap:14px}}
.logo .u{{color:{CORAL}}} .logo .x{{position:relative}} .logo .x:after{{content:'';position:absolute;left:-2px;right:-2px;top:52%;height:3px;background:{CORAL}}}
.logo .c{{font-family:'LGC';font-weight:500;font-size:15px;letter-spacing:.38em;text-transform:uppercase;opacity:.7}}
.pg{{margin-left:26px;font-family:'JB';font-size:20px;opacity:.55}}
.ecg{{position:absolute;left:0;right:0;bottom:150px}}
.cr{{position:absolute;left:84px;right:84px;bottom:18px;display:flex;justify-content:flex-end;font-family:'JB';font-weight:500;font-size:16px;letter-spacing:.07em}}
.journal{{background:linear-gradient(rgba(14,143,128,.07) 2px,transparent 2px) 0 0/100% 54px,linear-gradient(90deg,rgba(14,143,128,.07) 2px,transparent 2px) 0 0/54px 100%,{PAPER}}}
.journal:before{{content:'';position:absolute;left:52px;top:0;bottom:0;width:3px;background:rgba(217,71,47,.25)}}
.polaroid{{position:relative;align-self:center;background:#fff;padding:22px 22px 0;border-radius:6px;box-shadow:0 18px 40px rgba(13,27,42,.18),0 2px 6px rgba(13,27,42,.12);transform:rotate(var(--r,-2deg));margin:0 0 46px}}
.polaroid svg,.polaroid img{{display:block;border-radius:2px}}
.polaroid .cap{{font-family:'IT';font-size:32px;color:{INK};text-align:center;padding:18px 0 20px}}
.tape{{position:absolute;top:-22px;left:50%;width:170px;height:44px;margin-left:-85px;background:rgba(79,216,196,.55);transform:rotate(3deg);box-shadow:0 2px 4px rgba(0,0,0,.08)}}
.year{{font-family:'IT';font-weight:800;font-size:260px;line-height:.9;letter-spacing:-.03em;margin:0}}
.light .cr{{color:#9AA1AC}} .dark .cr,.cover-photo .cr,.cover-split .cr{{color:rgba(255,255,255,.38)}}

"""


def ecg(theme):
    base = "#DDD6C8" if theme == "light" else "rgba(255,255,255,.14)"
    return (f"<svg class='ecg' width='1080' height='60' viewBox='0 0 1080 60' fill='none'>"
            f"<path d='M0 30 H780' stroke='{base}' stroke-width='3'/>"
            f"<path d='M780 30 L796 30 L808 8 L822 52 L834 18 L844 30' stroke='{CORAL}' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='M844 30 H1080' stroke='{base}' stroke-width='3'/></svg>")


def page(slide, i, n):
    if isinstance(slide, str):
        slide = {"theme": "light", "html": slide}
    t = slide.get("theme", "light")
    cover = t.startswith("cover")
    cls = "light journal" if t == "journal" else t
    extra = "<div class='pic'></div>" if t == "cover-split" else ""
    foot = (f"<div class='foot'><div class='ava'></div><div class='nm'><b>Dr. Nirdosh Rassani</b><span>Emergency Medicine Consultant</span></div>"
            f"<div class='logo'><span class='u'>un/</span><span class='x'>SCRIPTED</span><span class='c'>clinician</span></div>"
            f"<span class='pg'>{i:02d}/{n:02d}</span></div>")
    if cover:
        foot = ""  # the portrait carries the cover; name sits in the html
    cr = f"<div class='cr'>{COPYRIGHT}</div>"
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{FONT_CSS}{CSS}</style></head><body>"
            f"<div class='s {cls}'>{extra}<div class='in'>{slide['html']}</div>{'' if cover else ecg('light' if t == 'journal' else t)}{foot}{cr}</div></body></html>")


def main():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]; n = len(slides)
    exe = glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome")
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe[0]} if exe else {}))
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, s in enumerate(slides, 1):
            pg.set_content(page(s, i, n), wait_until="load")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            png = out / f"slide-{i:02d}.png"
            pg.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(out / f"slide-{i:02d}.jpg", quality=92)
            png.unlink()
        b.close()
    (out / "caption.txt").write_text(spec["caption"])
    print(f"rendered {n} slides to {out}")


if __name__ == "__main__":
    main()

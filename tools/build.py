"""Render an Instagram carousel (1080x1350 PNGs) in The Unscripted Clinician style.
Usage: python3 tools/build.py posts/<YYYY-MM-DD>/spec.json posts/<YYYY-MM-DD>
Writes slide-NN.jpg (1080x1350 JPEG) and caption.txt into outdir.
"""
import json, sys, pathlib, base64
from playwright.sync_api import sync_playwright

FONTS = str(pathlib.Path(__file__).parent / "fonts")
def b64(rel):
    return base64.b64encode(pathlib.Path(FONTS, rel).read_bytes()).decode()
FONT_CSS = f"""
@font-face{{font-family:'PM';src:url(data:font/woff2;base64,{b64('fontsource-permanent-marker-5.3.1/package/files/permanent-marker-latin-400-normal.woff2')})}}
@font-face{{font-family:'PH';src:url(data:font/woff2;base64,{b64('fontsource-gochi-hand-5.3.1/package/files/gochi-hand-latin-400-normal.woff2')})}}
@font-face{{font-family:'JB';src:url(data:font/woff2;base64,{b64('fontsource-jetbrains-mono-5.3.1/package/files/jetbrains-mono-latin-700-normal.woff2')});font-weight:700}}
@font-face{{font-family:'JB';src:url(data:font/woff2;base64,{b64('fontsource-jetbrains-mono-5.3.1/package/files/jetbrains-mono-latin-500-normal.woff2')});font-weight:500}}
@font-face{{font-family:'SG';src:url(data:font/woff2;base64,{b64('fontsource-space-grotesk-5.3.1/package/files/space-grotesk-latin-400-normal.woff2')});font-weight:400}}
@font-face{{font-family:'SG';src:url(data:font/woff2;base64,{b64('fontsource-space-grotesk-5.3.1/package/files/space-grotesk-latin-500-normal.woff2')});font-weight:500}}
@font-face{{font-family:'SG';src:url(data:font/woff2;base64,{b64('fontsource-space-grotesk-5.3.1/package/files/space-grotesk-latin-700-normal.woff2')});font-weight:700}}
@font-face{{font-family:'FR';src:url(data:font/woff2;base64,{b64('fontsource-fraunces-5.3.1/package/files/fraunces-latin-400-italic.woff2')});font-style:italic}}
"""

BASE_CSS = """
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;background:#0B0E14;color:#EDEFF3;font-family:'PH',sans-serif;overflow:hidden}
.slide{position:relative;width:1080px;height:1350px;padding:110px 88px 230px;display:flex;flex-direction:column;justify-content:center}
.kicker{font-family:'PM';font-weight:400;font-size:30px;letter-spacing:.08em;text-transform:uppercase;color:#7FE3D4;margin:0 0 36px}
h1{font-family:'PM';font-weight:400;font-size:84px;line-height:1.12;margin:0 0 36px}
h2{font-family:'PM';font-weight:400;font-size:64px;line-height:1.15;margin:0 0 40px}
p,li{font-size:50px;line-height:1.3;color:#C9CED6;margin:0}
.o{color:#FF6A3D}.m{color:#7FE3D4}.w{color:#EDEFF3}
.quote{font-family:'PM';font-size:46px;line-height:1.3;color:#EDEFF3}
ul{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:30px}
li{padding-left:44px;position:relative}
li:before{content:'/';position:absolute;left:0;color:#FF6A3D;font-family:'PM'}
.footer{position:absolute;left:88px;right:88px;bottom:64px;display:flex;align-items:center;gap:16px}
.footer .lg{font-family:'JB';font-weight:700;font-size:24px}
.footer .cl{font-size:16px;letter-spacing:.4em;text-transform:uppercase;color:#A9B0BD}
.footer .cr{margin-left:auto;font-family:'PM';font-size:22px;color:#7A8394}
.wm{position:absolute;right:30px;top:675px;transform:translate(50%,-50%) rotate(90deg);transform-origin:center;white-space:nowrap;font-family:'PM';font-size:20px;letter-spacing:.12em;color:#EDEFF3;opacity:.16}
.footer .pg{margin-left:28px;font-family:'JB';font-size:22px;color:#5D6678}
.st{position:relative}.st:after{content:'';position:absolute;left:0;right:0;top:15px;height:3px;background:#FF6A3D}
.ecg{position:absolute;left:0;right:0;bottom:130px}
.card{background:#131824;border:1px solid #222A3A;border-radius:24px;padding:40px 44px}
.big{font-family:'PM';font-weight:400;font-size:150px;line-height:1}
.small{font-size:33px;color:#8A93A3;line-height:1.45}
"""

ECG = """<svg class="ecg" width="1080" height="60" viewBox="0 0 1080 60" fill="none"><path d="M0 30 H700 L716 30 L730 6 L746 54 L760 18 L770 30 H1080" stroke="#1E2636" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


def page(body, i, n):
    footer = f"""<div class="footer"><span class="lg o">un/</span><span class="lg st">SCRIPTED</span><span class="cl">clinician</span><span class="cr">© Dr. Nirdosh Rassani</span><span class="pg">{i:02d}/{n:02d}</span></div><div class="wm">© Dr. Nirdosh Rassani · The Unscripted Clinician</div>"""
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONT_CSS}{BASE_CSS}</style></head><body><div class='slide'>{body}</div>{ECG}{footer}</body></html>"


def main():
    spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
    out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]; n = len(slides)
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": __import__("glob").glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome")[0]} if __import__("glob").glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome") else {}))
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for i, html in enumerate(slides, 1):
            pg.set_content(page(html, i, n), wait_until="load")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(200)
            png = out / f"slide-{i:02d}.png"
            pg.screenshot(path=str(png))
            from PIL import Image
            Image.open(png).convert("RGB").save(out / f"slide-{i:02d}.jpg", quality=92)
            png.unlink()
        b.close()
    (out / "caption.txt").write_text(spec["caption"])
    print(f"rendered {n} slides to {out}")


if __name__ == "__main__":
    main()

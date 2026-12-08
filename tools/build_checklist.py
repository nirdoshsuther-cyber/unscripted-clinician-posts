"""Render a one-page A4 checklist PDF in the v2 theme (for DM-keyword giveaways).
Usage: python3 tools/build_checklist.py <checklist.json> <out.pdf>
checklist.json: {"kicker": "...", "title": "...", "sections": [{"h": "...", "items": ["..."]}], "refs": "..."}
"""
import json, sys, glob, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_v2 import FONT_CSS, HEADSHOT, NAVY, PAPER, CORAL, TEAL, BODY, LINE, COPYRIGHT

def html(c):
    secs = "".join(f"<div class='sec{" wide" if s.get("wide") else ""}'><h3>{s['h']}</h3><ul>{''.join(f'<li>{i}</li>' for i in s['items'])}</ul></div>" for s in c["sections"])
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{FONT_CSS}
@page{{size:A4;margin:0}} *{{box-sizing:border-box}}
body{{margin:0;width:210mm;height:297mm;background:{PAPER};font-family:'IN';color:{NAVY};-webkit-print-color-adjust:exact}}
.top{{background:{NAVY};color:#fff;padding:11mm 16mm 8mm}}
.k{{font-family:'JB';font-weight:700;font-size:9pt;letter-spacing:.18em;text-transform:uppercase;color:#4FD8C4}}
h1{{font-family:'IT';font-weight:800;font-size:22pt;line-height:1.05;letter-spacing:-.02em;margin:3mm 0 0}}
h1 span{{color:#FF6B4F}}
.body{{padding:5mm 16mm 0;display:grid;grid-template-columns:1fr 1fr;gap:3mm 6mm}}
.sec.wide ul{{columns:2;column-gap:7mm}} .sec.wide li{{break-inside:avoid}}
.sec{{background:#fff;border:1px solid {LINE};border-radius:4mm;padding:4mm 5mm}}
.sec.wide{{grid-column:1/3}}
h3{{font-family:'IT';font-weight:800;font-size:13pt;margin:0 0 3mm;color:{CORAL}}}
ul{{margin:0;padding:0;list-style:none}} li{{font-size:9.5pt;line-height:1.38;color:{BODY};padding:0.9mm 0 0.9mm 7mm;position:relative}}
li:before{{content:'';position:absolute;left:0;top:2.7mm;width:3.5mm;height:3.5mm;border:1.5px solid {TEAL};border-radius:1mm}}
b{{color:{NAVY};font-weight:600}}
.refs{{padding:3mm 16mm 0;font-size:6.6pt;line-height:1.3;color:#6B7380}}
.foot{{position:absolute;left:16mm;right:16mm;bottom:8mm;display:flex;align-items:center;gap:3mm;border-top:1px solid {LINE};padding-top:4mm}}
.ava{{width:12mm;height:12mm;border-radius:50%;background:url({HEADSHOT}) center/cover;border:2px solid {CORAL}}}
.nm b{{display:block;font-family:'IT';font-size:10pt}} .nm span{{font-size:8pt;color:#6B7380}}
.logo{{margin-left:auto;font-family:'LG';font-weight:700;font-size:9pt}} .logo .u{{color:{CORAL}}} .logo .x{{text-decoration:line-through;text-decoration-color:{CORAL};text-decoration-thickness:2px}}
.logo .c{{font-family:'LGC';font-size:7pt;letter-spacing:.35em;margin-left:2mm;opacity:.7}}
.cr{{position:absolute;left:16mm;right:16mm;bottom:3.5mm;text-align:right;font-family:'JB';font-size:7pt;letter-spacing:.06em;color:#9AA1AC}}
</style></head><body><div class='top'><div class='k'>{c['kicker']}</div><h1>{c['title']}</h1></div>
<div class='body'>{secs}</div><div class='refs'>{c['refs']}</div>
<div class='foot'><div class='ava'></div><div class='nm'><b>Dr. Nirdosh Rassani</b><span>Emergency Medicine Consultant · @nirdosh_odhano</span></div>
<div class='logo'><span class='u'>un/</span><span class='x'>SCRIPTED</span><span class='c'>CLINICIAN</span></div></div>
<div class='cr'>{COPYRIGHT}</div></body></html>"""

def main():
    from playwright.sync_api import sync_playwright
    c = json.loads(pathlib.Path(sys.argv[1]).read_text())
    exe = glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome")
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe[0]} if exe else {}))
        pg = b.new_page(); pg.set_content(html(c), wait_until="load"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.pdf(path=sys.argv[2], format="A4", print_background=True)
        pass
        b.close()
    print("wrote", sys.argv[2])

if __name__ == "__main__":
    main()

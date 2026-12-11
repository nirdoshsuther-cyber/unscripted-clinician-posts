"""Render an A4 checklist PDF in the v2 theme (for DM-keyword giveaways).
Usage: python3 tools/build_checklist.py <checklist.json> <out.pdf>

Two formats:
1. Classic one-pager (all text in Permanent Marker):
   {"kicker": "...", "title": "...", "sections": [{"h": "...", "items": ["..."], "wide": false}], "refs": "..."}
2. Multi-page clinical format (headings in Permanent Marker, body in Inter for bedside legibility):
   {"pages": [{"kicker": "...", "title": "...", "sub": "...", "body": "<html>", "refs": "..."}]}
   Body classes: .grid2 / .grid (columns), .card (+ .t teal, .c coral, .n navy, .a amber), h3, ul.cb (checkboxes),
   ul.dot, .stop (red banner), .ev (evidence tiles), .step (algorithm box, with .lab letter badge),
   .arrow (transition between steps), .small, b, .hl (coral), .tl (teal).
"""
import json, sys, glob, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_v2 import FONT_CSS, HEADSHOT, NAVY, PAPER, CORAL, TEAL, BODY, LINE, COPYRIGHT, F, b64

FOOT = """<div class='foot'><div class='ava'></div><div class='nm'><b>Dr. Nirdosh Rassani</b><span>Emergency Medicine Consultant · @nirdosh_odhano</span></div>
<div class='logo'><span class='u'>un/</span><span class='x'>SCRIPTED</span><span class='c'>CLINICIAN</span></div></div>
<div class='cr'>{cr}</div>"""


def classic(c):
    secs = "".join(f"<div class='sec{' wide' if s.get('wide') else ''}'><h3>{s['h']}</h3><ul>{''.join(f'<li>{i}</li>' for i in s['items'])}</ul></div>" for s in c["sections"])
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{FONT_CSS}{BODY_FONTS}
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
{FOOT_CSS}
</style></head><body><div class='top'><div class='k'>{c['kicker']}</div><h1>{c['title']}</h1></div>
<div class='body'>{secs}</div><div class='refs'>{c['refs']}</div>
{FOOT.format(cr=COPYRIGHT)}</body></html>"""


FOOT_CSS = f"""
.foot{{position:absolute;left:14mm;right:14mm;bottom:6.5mm;display:flex;align-items:center;gap:3mm;border-top:1px solid {LINE};padding-top:2.4mm}}
.ava{{width:9.5mm;height:9.5mm;border-radius:50%;background:url({HEADSHOT}) center/cover;border:2px solid {CORAL}}}
.nm b{{display:block;font-family:'IT';font-size:10pt;color:{NAVY}}} .nm span{{font-size:7.5pt;color:#6B7380}}
.logo{{margin-left:auto;font-family:'LG';font-weight:700;font-size:9pt;color:{NAVY}}} .logo .u{{color:{CORAL}}} .logo .x{{text-decoration:line-through;text-decoration-color:{CORAL};text-decoration-thickness:2px}}
.logo .c{{font-family:'LGC';font-size:7pt;letter-spacing:.35em;margin-left:2mm;opacity:.7}}
.cr{{position:absolute;left:14mm;right:14mm;bottom:2.8mm;text-align:right;font-family:'CB';font-size:6.5pt;letter-spacing:.06em;color:#9AA1AC}}
"""

V2 = F / "v2"
BODY_FONTS = "".join(
    f"@font-face{{font-family:'CB';src:url(data:font/woff2;base64,{b64(V2 / f)});font-weight:{w};font-style:normal}}"
    for f, w in [("inter-latin-400-normal.woff2", 400), ("inter-latin-500-normal.woff2", 500), ("inter-latin-600-normal.woff2", 600)]
) + f"@font-face{{font-family:'CBT';src:url(data:font/woff2;base64,{b64(V2 / 'inter-tight-latin-800-normal.woff2')});font-weight:800}}"

AMBER = "#C98A12"
RED = "#B3261E"

PAGE_CSS = f"""
@page{{size:A4;margin:0}} *{{box-sizing:border-box}}
html,body{{margin:0}}
body{{background:{PAPER};font-family:'CB';color:{BODY};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{position:relative;width:210mm;height:297mm;overflow:hidden;page-break-after:always;background:{PAPER}}}
.page:last-child{{page-break-after:auto}}
.top{{background:{NAVY};color:#fff;padding:6.5mm 14mm 5mm;display:flex;align-items:flex-end;gap:6mm}}
.top .l{{flex:1}}
.k{{font-family:'CB';font-weight:600;font-size:7.5pt;letter-spacing:.2em;text-transform:uppercase;color:#4FD8C4}}
h1{{font-family:'IT';font-size:22pt;line-height:1.02;margin:2mm 0 0;font-weight:400}}
h1 span{{color:#FF6B4F}}
.top .sub{{font-size:8pt;line-height:1.35;color:#C9D1DB;max-width:62mm;text-align:right}}
.top .sub b{{color:#fff;font-weight:600}}
.body{{padding:3.6mm 14mm 0}}
.grid2{{display:grid;grid-template-columns:1fr 1fr;gap:2.8mm}}
.grid{{display:grid;gap:2.8mm}}
.card{{background:#fff;border:1px solid {LINE};border-radius:3mm;padding:2.6mm 3.8mm 2.4mm;border-top:2mm solid {TEAL}}}
.card.c{{border-top-color:{CORAL}}} .card.n{{border-top-color:{NAVY}}} .card.a{{border-top-color:{AMBER}}}
h3{{font-family:'IT';font-weight:400;font-size:12.5pt;margin:0 0 1.8mm;color:{NAVY};display:flex;align-items:baseline;gap:2mm}}
h3 .num{{font-family:'CBT';font-weight:800;font-size:9pt;color:#fff;background:{TEAL};border-radius:50%;width:5.6mm;height:5.6mm;display:inline-flex;align-items:center;justify-content:center;flex:none;transform:translateY(-.4mm)}}
.card.c h3 .num{{background:{CORAL}}} .card.n h3 .num{{background:{NAVY}}} .card.a h3 .num{{background:{AMBER}}}
h3 small{{font-family:'CB';font-size:7pt;font-weight:500;color:#6B7380;letter-spacing:.04em;margin-left:auto}}
ul{{margin:0;padding:0;list-style:none}}
li{{font-size:8.2pt;line-height:1.28;padding:.5mm 0 .5mm 5.6mm;position:relative}}
ul.cb li:before{{content:'';position:absolute;left:0;top:1.05mm;width:3.2mm;height:3.2mm;border:1.3px solid {TEAL};border-radius:.8mm;background:#fff}}
.card.c ul.cb li:before{{border-color:{CORAL}}} .card.n ul.cb li:before{{border-color:{NAVY}}}
ul.dot li{{padding-left:4mm}} ul.dot li:before{{content:'';position:absolute;left:.6mm;top:1.95mm;width:1.5mm;height:1.5mm;border-radius:50%;background:{CORAL}}}
ol.steps{{margin:0;padding:0 0 0 4.2mm}} ol.steps li{{padding:.45mm 0 .45mm .8mm;font-size:7.8pt;line-height:1.28}}
ol.steps li::marker{{font-family:'CBT';font-weight:800;color:{RED}}}
b{{color:{NAVY};font-weight:600}}
.hl{{color:{CORAL};font-weight:600}} .tl{{color:{TEAL};font-weight:600}}
.small{{font-size:7.2pt;line-height:1.3;color:#5B6573}}
.stop{{margin-top:2.8mm;background:{RED};color:#fff;border-radius:3mm;padding:3mm 4.5mm;display:flex;gap:4mm;align-items:center}}
.stop .h{{font-family:'IT';font-size:13pt;line-height:1;flex:none;width:30mm}}
.stop ul{{display:grid;grid-template-columns:1fr 1fr;gap:.4mm 5mm;flex:1}}
.stop li{{font-size:8.2pt;padding-left:5.2mm;color:#fff}}
.stop li:before{{content:'';position:absolute;left:0;top:1.35mm;width:3mm;height:3mm;border:1.3px solid #fff;border-radius:.8mm}}
.stop b{{color:#fff}}
.evh{{font-family:'IT';font-size:11pt;color:{NAVY};margin:2.8mm 0 1.4mm;display:flex;align-items:baseline;gap:3mm}}
.evh span{{font-family:'CB';font-size:7pt;color:#6B7380}}
.ev{{display:grid;grid-template-columns:repeat(5,1fr);gap:2mm}}
.ev div{{background:{NAVY};color:#C9D1DB;border-radius:2.5mm;padding:2mm 2.4mm;font-size:6.8pt;line-height:1.28}}
.ev b{{display:block;font-family:'CBT';font-weight:800;font-size:12.5pt;color:#FF6B4F;line-height:1.05;margin-bottom:.8mm}}
.ev i{{font-style:normal;color:#4FD8C4;font-weight:600}}
.note{{margin-top:2.6mm;font-size:7.4pt;line-height:1.32;color:{BODY};background:#fff;border:1px dashed {LINE};border-radius:2.5mm;padding:2.2mm 3.5mm}}
.note b{{color:{NAVY}}}
/* algorithm */
.algo{{display:grid;grid-template-columns:1.12fr 1fr;gap:3.4mm}}
.step{{background:#fff;border:1px solid {LINE};border-left:2.4mm solid {TEAL};border-radius:3mm;padding:2.6mm 3.6mm 2.4mm 3.6mm;position:relative}}
.step.b{{border-left-color:{AMBER}}} .step.c{{border-left-color:{CORAL}}} .step.d{{border-left-color:{RED};background:#FFF5F3}}
.step .hd{{display:flex;align-items:center;gap:2.6mm;margin-bottom:1.2mm}}
.step .lab{{font-family:'CBT';font-weight:800;font-size:13pt;color:#fff;background:{TEAL};width:8mm;height:8mm;border-radius:2mm;display:flex;align-items:center;justify-content:center;flex:none}}
.step.b .lab{{background:{AMBER}}} .step.c .lab{{background:{CORAL}}} .step.d .lab{{background:{RED}}}
.step .ttl{{font-family:'IT';font-size:12pt;color:{NAVY};line-height:1.05}}
.step .ttl small{{display:block;font-family:'CB';font-size:7pt;color:#6B7380;margin-top:.6mm}}
.step li{{font-size:7.9pt;line-height:1.26;padding-top:.35mm;padding-bottom:.35mm}}
.works{{margin-top:1.4mm;font-size:7.6pt;line-height:1.3;background:#EEF8F6;border-radius:1.8mm;padding:1.6mm 2.6mm;color:{NAVY}}}
.works b{{color:{TEAL}}}
.arrow{{display:flex;align-items:center;gap:2.4mm;margin:1mm 0 1mm 2mm;font-size:7.5pt;font-weight:600;color:{RED};letter-spacing:.02em}}
.arrow:before{{content:'▼';font-size:9pt;color:{RED}}}
.arrow span{{background:#FCE9E6;border-radius:1.6mm;padding:.8mm 2.2mm;color:{RED}}}
.side .card{{margin-bottom:2.6mm}} .side .card:last-child{{margin-bottom:0}}
.card.red{{border-top-color:{RED}}} .card.red h3{{color:{RED}}}
.refs{{padding:2.2mm 14mm 0;font-size:5.9pt;line-height:1.32;color:#6B7380}}
{FOOT_CSS}
"""


def pages(c):
    out = []
    n = len(c["pages"])
    for i, p in enumerate(c["pages"], 1):
        sub = f"<div class='sub'>{p['sub']}</div>" if p.get("sub") else ""
        refs = f"<div class='refs'>{p['refs']}</div>" if p.get("refs") else ""
        out.append(f"<section class='page'><div class='top'><div class='l'><div class='k'>{p['kicker']} · page {i} of {n}</div>"
                   f"<h1>{p['title']}</h1></div>{sub}</div><div class='body'>{p['body']}</div>{refs}{FOOT.format(cr=COPYRIGHT)}</section>")
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{FONT_CSS}{BODY_FONTS}{PAGE_CSS}</style></head><body>{''.join(out)}</body></html>"


def main():
    from playwright.sync_api import sync_playwright
    c = json.loads(pathlib.Path(sys.argv[1]).read_text())
    doc = pages(c) if "pages" in c else classic(c)
    exe = glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome")
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe[0]} if exe else {}))
        pg = b.new_page(); pg.set_content(doc, wait_until="load"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        if "pages" in c:  # report any page whose content runs past the footer
            over = pg.evaluate("""() => [...document.querySelectorAll('.page')].map((s,i)=>{
                const foot=s.querySelector('.foot').getBoundingClientRect().top;
                const last=[...s.querySelectorAll('.body, .refs')].map(e=>e.getBoundingClientRect().bottom);
                return {page:i+1, gap_px:Math.round(foot-Math.max(...last))};})""")
            print("space above footer:", over)
        pg.pdf(path=sys.argv[2], format="A4", print_background=True)
        b.close()
    print("wrote", sys.argv[2])


if __name__ == "__main__":
    main()

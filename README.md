# The Unscripted Clinician — Instagram posts

Image hosting and production files for Dr. Nirdosh Rassani's daily Instagram posts (@nirdosh_odhano).

**Daily rhythm (Asia/Karachi):** the post is built and sent to him for review at **8:53 pm the evening before**; it publishes automatically at **11:00 am** the next morning unless `posts/<day>/HOLD` exists.
Slides are served to Instagram from `raw.githubusercontent.com`, so this repository must stay **public**.

## Layout

- `posts/YYYY-MM-DD/` — one folder per post day
  - `spec.json` — slide HTML fragments + caption (the source)
  - `slide-NN.jpg` — rendered 1080×1350 JPEGs (what Instagram receives)
  - `caption.txt` — the caption
  - `HOLD` — if this file exists, the 11 am run does **not** publish
  - `PUBLISHED` — written after publishing (contains the Instagram media id)
- `tools/build_v2.py` — **current builder** (v2 theme): `python3 tools/build_v2.py posts/<day>/spec.json posts/<day>`
- `tools/build.py` — old v1 builder (dark, handwritten fonts); no longer used for new posts
- `tools/build_checklist.py` — A4 checklist PDF for DM giveaways (classic one-pager, or multi-page clinical format with a "pages" list): `python3 tools/build_checklist.py checklists/<topic>.json checklists/<topic>.pdf`
- `checklists/` — DM-keyword checklist PDFs
- `content-plan.md` — engagement rules, weekly rhythm and topic calendar (**follow it**)
- `tools/fonts/` — brand fonts (SIL Open Font License, via Fontsource). Slides are set in Permanent Marker; the un/SCRIPTED clinician lockup keeps JetBrains Mono + Inter. Every slide carries a `© <year> Dr. Nirdosh Rassani · @nirdosh_odhano` line.
- `topics.md` — log of every topic posted, so nothing repeats

## Brand (v1, retired 8 Dec 2026; see v2 theme below)

- Logo: "un/ SCRIPTED clinician" (SCRIPTED struck through by a flatline with one beat)
- Colours: Ink #0B0E14 · Signal #FF6A3D · Monitor #7FE3D4 · Paper #EDEFF3
- Type: Permanent Marker (headings, numbers, quotes) · Gochi Hand (body) · JetBrains Mono (logo)
- Watermark on every slide: "© Dr. Nirdosh Rassani" (footer + vertical edge) — built into `build.py`

## Content rules

`content-plan.md` overrides anything below where they differ (formats by weekday, hooks, caption shape, hashtag count).

- Audience: medical students, EM and critical care fellows
- Formats rotate: Mon/Thu **Myth-busting** · Tue/Fri **Pearl** · Wed/Sat **Hack** · Sun **Pitfall**
- 6–8 slides: cover (kicker = format · topic) → content → "The unscripted take" (critical appraisal / caveats, incl. LMIC realities, phrased generically; no Quetta/Pakistan references, see content-plan.md rule 3) → verdict/bottom line with full reference + "For education only, not individual medical advice. Follow your local protocols."
- Every number and claim checked against PubMed (or a guideline) before publishing; cite DOI
- British spelling; no patient-identifiable information; no individual medical advice
- Caption ≤ 2,200 chars: hook line, 3–5 key points, critical note, CTA (save/share), reference, disclaimer, 10–15 hashtags ending with #TheUnscriptedClinician

## v1 spec slide classes (build.py only)

`kicker`, `h1`, `h2`, `p`, `ul/li`, `.o` (orange), `.m` (mint), `.w` (white emphasis), `.card`, `.big`, `.small`, `.quote`

## v2 theme (current, approved 7 Dec 2026)

Spec: `{"slides": [{"theme": "dark"|"light", "html": "..."}], "caption": "..."}`. Cover and final call-to-action slide use `dark`; teaching slides use `light`. Classes: `kicker`, `h1`, `h2`, `p`, `ul/li`, `.hl` (coral), `.tl` (teal), `.b` (bold), `.card`, `.opts` + `.card.opt` with `<span class='l'>A</span>`, `.cta` (coral box), `.small`, `.q`. Model spec: `posts/2026-12-08/spec.json`.


- `tools/build_v2.py` — new look: cover built on Dr. Rassani's studio portrait, warm paper teaching slides, navy call-to-action slide; round headshot + name on every slide
- Colours: Navy #0D1B2A · Paper #F4F1EA · Coral #D9472F (#FF6B4F on navy) · Teal #0E8F80 (#4FD8C4 on navy)
- Type: Inter Tight ExtraBold (headings) · Inter (body) · JetBrains Mono (labels, logo) · Fraunces Italic (quotes); fonts in `tools/fonts/v2` (SIL Open Font License)
- Photos: `assets/portrait.jpg` (studio portrait, used whole), `assets/headshot.jpg`
- Chosen look: photo only as the round headshot in every footer (cover uses the `dark` theme). `cover-photo` and `cover-split` layouts remain available
- Demo: `demos/carbon-monoxide-v2/`

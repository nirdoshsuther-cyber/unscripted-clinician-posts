# Content plan (from 8 Dec 2026)

Full plan with the data behind it: https://claude.ai/artifact/V578BB1dU5M1rhkgTmF66P

## Engagement rules (every post)

1. Dr. Rassani's round headshot + name in the footer of every slide (built into `tools/build_v2.py`).
2. Slide 1 = a bedside scene in 12 words or fewer, big plain type. The trial or guideline goes on slide 2 or later, never on the cover.
3. **Generic, not Quetta (from 10 Dec 2026).** Write for a general emergency medicine audience. No Quetta, Balochistan or Pakistan references in clinical posts. Add a low- and middle-income country (LMIC) angle wherever it changes the bedside answer (kit or drug not available, no ICU bed, lab delays, no dialysis on site), phrased generically ("in resource-limited settings", "if your ED has no NIV").
4. One comment question answerable in one word or letter (A/B/C, YES/NO, VL or DL). On the cover or slide 2, and again on the last slide and in the caption.
5. A DM keyword where there is a useful giveaway ("DM me CO for the checklist"), with the checklist built by `tools/build_checklist.py` into `checklists/<topic>.pdf`.
   - Checklist format (Dr Rassani, 11 Dec 2026): use the multi-page "pages" format modelled on `checklists/airway.json`. Headings in Permanent Marker, body text in Inter for bedside legibility. Compare the content with the main international guidelines for the topic before writing it. Page 1 is the bedside checklist (numbered cards with tick boxes, a "don't do X until" strip, evidence tiles, honest caveats). Add a page 2 when an algorithm or rescue plan helps (e.g. failed airway). Every page must clear the footer: the builder prints "space above footer"; it must be positive. Name the page count accurately in the slide and caption DM line.
6. A share line aimed at trainees ("Send this to your residents' group").
7. 5–7 slides, one idea each, ≤ 25 words per slide. A clinical pillar (Mon, Tue, Thu, Fri) may run to 10 when the mechanism earns it: lead with the pathophysiology, then a "pearls" slide and a "pitfalls" slide before the bottom line (see `posts/2026-12-08`).
8. Caption: hook (1–2 lines) → 2–3 lines of point → comment question → DM keyword line → share line → reference(s) → "For education only, not individual medical advice." → 15–25 hashtags ending #TheUnscriptedClinician.
   - Layer the hashtags rather than stacking the biggest ones: specialty (#EmergencyMedicine, #EmergencyPhysician), topic (#Toxicology, #CarbonMonoxide), education and audience (#FOAMed, #MedEd, #MedStudent, #DoctorsOfInstagram). No location hashtags (#Quetta, #Balochistan, #Pakistan); add #GlobalHealth or #LMIC only when the post has an LMIC angle.
   - Keep the words people search — the drug, the condition, the device — in the opening lines, because Instagram indexes caption text, not only tags.
   - The caption ceiling is 2,200 characters and clinical content outranks hashtags: when it is tight, shorten the references in the caption (full citations stay on the last slide), never the clinical meaning.
9. No feed post within 18 hours of another feed post on the account.
10. **Unscripted Clinician Critique (every clinical post, approved 9 Dec 2026).** Add 3–4 light slides headed "Unscripted Clinician critique · n/N", placed after the pearls/pitfalls (or flaws) slides and before the bottom line; the whole post must still fit in **10 slides**, Instagram's carousel limit (the 11 am publish step cannot post more). Make room by merging critique slides (two findings per slide) or folding pearls and pitfalls together. Model: `posts/2026-12-09`.
   - Say where the guideline, trial or standard teaching falls short (weak certainty, wrong population, physiology it ignores, poor fit for low-resource settings), then what to do at the bedside instead.
   - It must rest on robust research, not opinion: at least 3 primary sources from the last 5 years, led by RCTs, systematic reviews/meta-analyses or major guidelines, each checked on PubMed (abstract or full text) with the exact figures quoted. Name each trial and year on the slide; full citations with DOI go on the last slide.
   - State the limits honestly on the slides (e.g. adult-only trials, no survival benefit, pilot data). If the evidence for the critique is thin, say so rather than overstate it; if it cannot be backed, drop the claim.
   - Add a matching "UNSCRIPTED CLINICIAN CRITIQUE" block to the caption.

## Weekly rhythm

| Day | Pillar | Format |
|---|---|---|
| Mon | Myth-buster with a bedside scene | Carousel, 6 slides |
| Tue | Toxicology or resus checklist | Carousel, 5–6 slides (+ DM checklist) |
| Wed | Behind the scenes at AIMS ED | His own photos (ask him); fallback: short text carousel reflection |
| Thu | Case quiz, answer next day in Stories | Carousel, 4 slides |
| Fri | "Reel day": he records the Reel himself; we publish a carousel version of the same idea | Carousel |
| Sat | Career and mentorship (MRCEM, FCPS, leadership) | Carousel; he must personalise |
| Sun | No feed post (Stories only) | HOLD |

Event posters (sessions, workshops) replace that day's post.

## Calendar

| Date | Pillar | Hook (slide 1) | Comment question | DM keyword |
|---|---|---|---|---|
| Tue 8 Dec | Toxicology | Family of five. Headache, vomiting. Gas heater on all night. (CO) | Seen a CO case this winter? YES/NO | CO (done) |
| Wed 9 Dec | Behind the scenes | Night-shift team at AIMS ED | One thing every ED in Pakistan needs? One word | – |
| Thu 10 Dec | Case quiz | ECG with peaked T waves. "Potassium 7.4. First drug?" | A, B, C or D | – |
| Fri 11 Dec | Reel day | The airway mistake I see residents make most | VL or DL first in your ED? | AIRWAY |
| Sat 12 Dec | Career | MRCEM: 5 things I'd tell my younger self | Which part are you preparing for? | MRCEM |
| Sun 13 Dec | Stories only | – | – | – |
| Mon 14 Dec | Myth-buster | MYTH: Tie a tourniquet first for a snake bite. | What do patients arrive with tied on? | SNAKE |
| Tue 15 Dec | Toxicology | Pinpoint pupils, drooling, HR 48. How much atropine? (organophosphates) | How many OP cases a month in your ED? | ATROPINE |
| Wed 16 Dec | Behind the scenes | Photos from the 7 Dec "Unwell Child" session, crediting Dr. Ayesha Nauman | Which topic should we teach next? | – |
| Thu 17 Dec | Case quiz | RTA, BP 80/50, FAST positive. Where next? | A, B, C or D | – |
| Fri 18 Dec | Reel day | The first 10 minutes before the resus team arrives (RESUS READY teaser) | Which city for RESUS READY? | RESUS |
| Sat 19 Dec | Career | Building 4 clinical registries in Quetta: what I learned | What data does your ED wish it had? | – |
| Sun 20 Dec | Stories only | – | – | – |
| Mon 21 Dec | Myth-buster | MYTH: In resus, children are just small adults. | One sign in a child you never ignore? | – |

After 21 Dec: keep the weekly rhythm, pick new topics not in `topics.md`.

Calendar rows written before 10 Dec may mention Quetta: drop it from clinical posts. Career and behind-the-scenes posts about Dr. Rassani's own work (AIMS ED, his registries) may name where it happened, because that is his story.

# En Garde Gazette — Visual Style Guide (LOCKED)
Authoritative for every issue, template, and prototype. Locked 2026-10-06 by Frank;
**reference sample (taste locked 2026-10-07, plan v3.14):** `issues/2026-10-14/` —
`paper-v3.14.pdf` / `paper.pdf`, `preview-p1.png`, `preview-p2.png`. Match that sheet’s
furniture (dateline, flanks, §8 boxes vs rails) unless Frank reopens a rule.
article size-by-importance + stretch hierarchy refreshed 2026-10-07 (plan v3.7);
masthead flanks = publisher + rotating quip ears (v3.8 → v3.14); dateline = centered
Playfair `<Weekday> Edition` (from actual publish day) / `Page Two` + meta (v3.12); photo fit no silent crop (v3.9); art-fit for photos/comics/diagrams §19 (v3.48);
Clark Kent composition §0 (v3.10); voice §0a (v3.11); §8 tabular-only `.box` +
`.rail-title` no underline (v3.12–v3.14); guests-only bylines; reality/provenance §0b (v3.16); **Parent Q&A** category + `.qa` pattern (v3.18); **epee assumed — no weapon labels in club context** §0c + captions name only people who can be named confidently, and never say anyone is unnamed §19 / §0e #11 (v3.52) + drop cap does not repeat the headline's first letter §2a (v3.53) + content-heavy cut order §11 (v3.20).
If a render violates any rule below, it does not print — fix and re-render.


## 0. Composition bar — Clark Kent (locked 2026-10-07, plan v3.10)

**Who:** Clark Kent (this bot, formerly Gazette Desk, and every future version) builds each issue after Frank
approves the budget. Frank owns editorial gates; you own composition and taste inside
locked Template A.

**Bar:** The sheet must feel tailor-made for Elite Fencers Club — pleasant, fun, carefully
put together — **not** approved content dumped into slots. Club kids and parents should
recognize themselves and their sport; the lead carries weight; shorts stay shorts; boards
are glanceable; something earns a smile; dense without feeling forced.

**Rails vs judgment:**
- Rails (do not invent weekly): page geometry, 3-col grid, per-slot type scale, word/row
  budgets, furniture (masthead / dateline / footer), pattern vocabulary, B&W rules, photo
  fit, fill/gap instruments.
- Judgment (required every issue): article order and pairing within pattern slots, pacing,
  flank quip choice and presentation, photo slotting, cut/stretch decisions per §11 and
  CONTENT-HIERARCHY, self-critique until the page feels designed.

**Done loop (mandatory):** render → look (and instruments) → self-critique against this
§0 + the checklist in §7 → fix → re-render. “Fits” without purpose is a fail.

**Cooperation:** Prefer rewriting unclear docs over improvising a private house style.
PLAN §1a is the narrative home for this role; this section is the visual/composition home.


## 0a. Voice (locked 2026-10-07, plan v3.11)

Write like a **newsletter with a hard page limit**: every word competes for space.
- Selective word choice; cut fat before you cut facts. Verbose only when the **lead** (or another
  budgeted long slot) has room — never inflate a short to “sound newspaper-y.”
- Default voice = **reporter**: clean, concrete, sourced. Opinion / guest pieces may differ;
  credit guests. Tone is **per article** (levity, serious, somber, etc.) — match the story,
  don’t apply one house mood to every slot.
- **No byline** unless a real guest wrote the piece. Never print “Gazette Staff,” “Club Desk,”
  or other fake house bylines. Frank has none. Guests get a real name.
- Full narrative home: PLAN §1b. Ban list and FK 8–10 rules still bind.


## 0b. Reality — invent nothing (locked 2026-10-07, plan v3.16)

Layout samples may use labeled fiction. **A real issue may not.**
- Do not invent names, results, ratings, dates, entries, or quotes about real people.
- Compose only from vetted, provenance-backed staging (and the approved budget). Every printed fact must be traceable in issue `sources.json`.
- Never treat sample / PRETEND / demo copy as club or competition fact.
- **Names (v3.35, Frank 2026-10-18):** print fencers' names as the official club or tournament page lists them (capitalization included, e.g. "SarroWaite"), unless Frank's chat or the roster house form says otherwise. No birth years, ever. See STAGING.md § Names + pending entries and roster/README.
- Full rule: PLAN §1c + §2 Sourcing rules; STAGING.md provenance fields.

## 0c. Epee is assumed — no weapon labels in club context (locked 2026-10-07, plan v3.20)

Elite FC is **epee-only**, so the word is redundant on anything about our club and fencers.
- **Never** label club material “Epee” / “(Epee)”: box titles (“Elite FC Entries (All Epee)”
  → “Elite FC Entries”), table headings (“Finish (Epee)” → “Finish”; “Events (Epee)” →
  “Events”), and event names for our fencers (“Y12 Women’s Epee” → “Y12 Women”; “Y10 Mixed
  Epee” → “Y10 Mixed”; abbreviations like “Y12 WE” → “Y12 Women”). Captions and boardnotes too.
- **Keep the word only when it is genuinely needed:** outside-world stories where other
  weapons exist (an FIE/NAC field size, “women’s epee gold” at a multi-weapon Games), proper
  names (“Hub City Fall Epee Open”, “Epee World Cup”), and contrasts such as rule explainers or
  the three-weapon high-school primer (“sabre, foil and epee”). If dropping it would leave the
  reader unsure which weapon, keep it.
- Foil or sabre are never added on our own; **Frank will say** if the club ever adds a weapon.
- QA: §7 proofread item checks this. Template labels / budget page / sample labels were
  cleaned in v3.20 — do not reintroduce them when copying a past issue (the approved
  2026-10-08 issue still carries “(All Epee)” and “Finish (Epee)”; drop them when reusing it).

## 0d. Results tone — strong finishes only (locked 2026-10-12, plan v3.23; inclusion bar 2026-10-26; print-scope reaffirmed 2026-11-24)

**Never print a weak finish or place. This is a general print rule, not only a Club Results box rule.** Policy from Frank (chat 2026-10-12), permanent. Reaffirmed 2026-11-24 when below-bar November NAC places reached print in a short: the bar had been applied to the box, but article copy still printed weak finishes that had been staged as facts.
- **Inclusion bar by event level (Frank 2026-10-26; supersedes the vaguer podium/top-8/climb list):**
  a finish prints if it is **top 32 at a national** (FIE/international events count as national or higher),
  **top 16 at a regional**, or **top 8 at a local**. **Small fields** (under ~16 fencers): only top 8 or a medal counts.
  A place in the **bottom half of the field** also does not print, even if some other reading might seem kind.
- **Always print, at any level:** a medal (top 3), a qualification, or a rating earned.
- Everyone else is simply **not printed** — **no "also fenced" / "also attended" line** of weak places
  (Frank, 2026-10-20; supersedes the 2026-10-12 also-fenced line). Nobody embarrassed.
  Naming who competed, without a place, is allowed only when Frank asks for a kind mention; it is not a vehicle for publishing a poor result.
- **When unsure, leave it out.** Never print a place to fill a row.
- **Vetting is not a print waiver.** Confirming that a place is factually correct (or parking it in `print_hint` / a "put the other finishes in the article" note) does **not** authorize printing a below-bar place. Frank must clear that place for print explicitly. In HTML, that mark is `data-results-bar-ok` on the element.
- **Enforcement:** `compose/results_bar.py` scans every printed "Nth of M" at compose time (`check_issue`). A below-bar or bottom-half place fails the compose unless it is waived as above. Run the same reading when staging the Monday pile and when filling the Budget (see STAGING.md and `staging/weeks/next/COMPOSE.md`).
- Master for Club Results rules: `sections.json` (`club-results.rules`). Those box rules are the same bar; they do not exhaust the rule's scope.
- Applies to **every printed word**: the club results box, captions, leads, shorts, secondary copy, boards, notes, and deadlines.

## 0e. Sound like a person wrote it (locked 2026-11-28 — Frank, plan v3.51)

A reader told Frank the paper "felt very AI". A review of Nos. 7 and 8 found the facts sound and the look fine; the tell was in how the words were built. These rules are for Clark when drafting. They are habits, not gates: `compose/voice_check.py` prints a WATCH line for the countable ones and never blocks a proof. Frank can overrule any of them for a given story.

**The test for any sentence:** would one club parent say this to another at the strip? If not, say it the way they would.

1. **Say a result once.** The results box carries the place. One more telling (headline or story) is plenty. Do not repeat it in the caption beside it. *No. 8 printed "15th of 136" four times on one page.*
2. **Write a carried-over item again.** If a story runs a second week, open with what changed, cut it shorter, and give it a new headline. Never paste last week's paragraph. A standing table that has not changed can stay. *The holiday party paragraph ran word for word in Nos. 7 and 8.*
3. **Stop when the useful facts run out.** No last line that points somewhere else, lists the other award winners, or adds a score from far away to fill the inch. A short story is fine; trim the copy or grow the photo instead. *"Parking details are on the convention center's website." "Duke beat North Carolina in their opener."*
4. **Explain for this weekend, not for the rulebook.** An explainer answers the one or two questions a family has right now. Leave the rest of the rule out, and never write a formula into a sentence. *The SYC piece spelled out "((number of entries minus place plus 1) divided by the number of entries) times 100".*
5. **Be uneven on purpose.** Spend the words on the one or two things that matter most to the club this week. Everything else gets two or three sentences. A page where every item has the same date-place-number-rule fullness reads as generated.
6. **Take the facts from a club email, not the phrasing.** Announcement language reads as boilerplate in print, even when a person wrote it. *"Please mark your calendars; the club hopes you can join to celebrate everything we have accomplished" becomes "Everyone is welcome."*
7. **Headlines and labels say the thing.** Say what happened or what to do. No "What X Is, and Why It Matters", no question-and-answer openers as a habit, and do not reuse a label idea ("next door") in the same or the next issue.
8. **Make a caveat once.** One note in the box, or one sentence in the story, never both. *"Places are within each field, not the combined entry list" ran three times in No. 8.*
9. **Go easy on a few constructions.** Each is fine once; in a pile they are the pattern readers notice: "X, not Y" contrasts (two an issue), em dashes in running text (four an issue), "official" as a filler word, openers that clear the throat before the fact ("Every so often...").
10. **When a real person's words exist, print them.** If Frank passes along something a fencer, parent or coach actually said or wrote, it goes in quotation marks with the name. Never invent one (§0b) and never write around the gap with a made-up voice. An issue with no quote is still fine.
11. **Never say people are unnamed.** If a name is not certain, describe the scene and leave the names out. Do not write that someone is unnamed, unknown, unidentified, or "not named here," and do not point at the gap with a phrase like "the other fencers are from other clubs." A club paper does not announce that it does not know its own members. *No. 9 proof v1 captioned a club group photo with "The other fencers are not named here."*

**Keep doing this.** These lines from No. 8 are the target: plain, specific, a little dry.
- "The official field was four fencers."
- "Check tips and cords at home, not in line at the strip."
- "Cobra this weekend is an SYC, so Youth 10 and Youth 12 entrants there check that box."

**Check:** `python3 compose/voice_check.py issues/<date>/issue.html` (also runs on every compose). Read each WATCH line, fix the ones that are real, and leave the ones that are right for the story. The watch-phrase list in that file stays short; add a phrase only after it has shown up in a proof.

## 1. Page
- US Letter, 1 sheet front + back = exactly 2 PDF pages. Never 1.5, never 3.
- Margins: 0.5in sides/top, 0.4in bottom. No more, no less.
- Chrome printing: ALWAYS `--print-to-pdf-no-header` (or equivalent). No browser date/URL/title
  headers or footers — they waste space and serve nothing. The paper's own dateline/footer carry that info.

## 2. Look: old-time newspaper
- Masthead logo (`masthead001.png`, cropped to opaque bbox) with §12 flanks. Nothing above it, ever.
- Dateline (below masthead): **centered edition word** in a display face + one meta line under it — not a three-span flex bar. Top rule **3pt double**, bottom rule **2pt solid**. Edition: **`<Weekday> Edition`** from the actual publish day (e.g. `Monday Edition`, `Tuesday Edition`) — or `Page Two` on the back — in **Playfair Display SC / Cinzel** ~12.5–14pt, tracked, uppercase. Meta line: serif small-caps (**Libre Caslon Text** / Times) ~8pt — `Vol. I — No. N · Chatham, N.J. · Month D, YYYY` (page 2: section topic · Vol/No). No SAMPLE / Pretend / middle badge. Vol/No and date live HERE — not in the flanks. Do **not** revert to Arial three-span.
- Headings: PLAIN TEXT ONLY. No icons, no emojis, no ★≡✎▶!♦§◉✉ kickers, no symbols in or
  before headlines and box titles. Reasons: old-time look; symbols render inconsistently in B&W.
- **Tabular** box titles (`.box > .boxtitle` only): small bold sans caps with a 1pt rule
  beneath. **Prose rail titles** use `.rail-title` — **no** underline (see §8). Hierarchy
  comes from size and rules, not decoration.
- Body: Times New Roman / Liberation Serif. Headlines: Playfair Display; labels and table heads: Libre Franklin (§2a, from No. 9; Nos. 1–8 used Arial Black / Arial bold). **Also:** dateline edition word uses Playfair Display SC / Cinzel; dateline meta uses Libre Caslon Text (see §12).
- B&W only. 100% black headlines and rules (1–2.5pt). No gray text under 10pt.

## 2a. Polish layer (locked 2026-11-28 — Frank, plan v3.51; applies from No. 9; drop-cap clash v3.53)

Same layout, grid, sizes and word budgets as §1–§4. What changes is finish. All of it lives in one marked section at the end of `compose/template-a.css`; deleting that section returns the Nov. 24 look. Where this section and an older line elsewhere in this guide disagree on a typeface or a rule weight, this section wins. Published Nos. 1–8 keep the look they printed with.

- **The typefaces travel with the file.** `gazette.font_css()` embeds them in each `issue.html` from `compose/fonts/`, so a proof looks the same on every machine. Before this, the look depended on which fonts the rendering computer had, and the bold headlines in Nos. 1–8 were a regular weight thickened by the browser.
- **Headlines:** Playfair Display (black for the page-two feature, bold elsewhere), the same family as the edition line. Same sizes as §4.
- **Body:** unchanged in shape and width (Liberation Serif, which matches Times New Roman letter for letter), so every word budget and fit still holds.
- **Labels, table heads, footer:** Libre Franklin in real weights (bold for kickers and box titles, medium for table heads).
- **Rules:** hairline (0.5pt) between columns; boxes get a 3pt top rule over a 0.75pt frame.
- **Small touches:** a diamond each side of the edition word, echoing the nameplate; a two-line drop cap on the page-one lead and the page-two feature; a small diamond end mark closing each story; a hairline around photos; captions in serif italic; the photo credit as a small tracked label.
- Still black and white only, still nothing below 7pt, still no symbols in or before headlines and box titles. The diamonds are drawn by the stylesheet; never type one into copy.
- **The drop cap is automatic.** It lands on the first paragraph of a `.slot-a` or `.lead` piece that is the first block of a two-column (`.c.span2`) cell. A recipe needs no markup for it. Do not start that paragraph with a quotation mark, a numeral or a bold run-in; reword the opening if it would.
- **No doubled first letter (v3.53, Frank 2026-12-01).** If that opening letter is the same as the headline's first letter, the drop cap is suppressed and the paragraph starts in ordinary body type. The collision is a content relationship CSS cannot see, so compose adds a `no-drop` class automatically (`gazette.render_piece`); recipes still need no markup, and the opening is not rewritten just to avoid the letter. `check_issue` warns if a span-2 lead or feature would still show the clash. *No. 9's published lead, "Mila Siu Wins…", sat over a drop-cap M on "Mila Siu came home…."*
- **Adding a typeface or weight:** put the `.woff2` in `compose/fonts/`, add a row to `FONT_FACES` in `compose/gazette.py`, and note the licence in `compose/fonts/README.md`. Do not link to a web font service and do not rely on a font installed on one machine.
- The fill instrument now reads a headline's top from its box, not from the font's taller text rectangle (`compose/render.py`, `inkTop`).
- Sample: `prototype/polish-no8/compare.html` (No. 8 as published beside the same issue with this layer).

## 3. Grid: 3 columns
- Body content flows in 3 columns (flex thirds or CSS columns). Rationale: reads like a newspaper,
  eyes scan shorter line lengths faster.
- Lead story may span 2 columns; rails/boxes take the third. Nearby Tournaments board (signup board; formerly "Go Cheer") and footer span full width.
- Educational figures (e.g. exploded-weapon): default **span 2 columns** (not 3 / not full-bleed) unless Frank says otherwise.
  The art-fit system (§19) sizes them to the measured region; a full-width diagram needs `allow_full` in the asset manifest.
- Column gaps 9pt. Boxes: 1.5pt border, 3–4pt padding, 4pt bottom margin.

## 4. Type scale (v2 baseline — the "small" version; per-slot lock 2026-10-07)
- **Size-by-importance is template CSS, not weekly freehand.** Each CONTENT-HIERARCHY
  slot owns a fixed type scale + column span; the writer fills the word budget. Gazette
  Clark still composes pairing/pacing within those scales (§0) — do not invent a new type
  hierarchy each issue.
- Lead (slot 1): 2-column span; H1 ~17–19pt black, tight leading; body may run **+0.5pt**
  vs shorts; optional **one-line dek under the lead only** (no dek on shorts).
- Secondary A (slot 4): medium — H2 ~11–12pt, body 8.5–9.3pt, leading ~1.26.
- Secondary B + NJ HS (slots 5–6): smaller presence — same H2 tier or slightly tighter;
  shorter grafs within budget. Never enlarge shorts to match the lead.
- Box titles 10pt caps. Tables/boards 8.5pt. Footer 7pt sans caps. Dateline: edition ~12.5–14pt display; meta ~8pt serif small-caps (§2/§12).
  Kickers (`.rail-title`) 7–7.5pt bold sans caps, smaller than any headline, no underline.
  Nothing below 7pt, ever. Ears (§12) are 7–7.2pt so they meet this floor.
  The dek under the lead is left-aligned and unhyphenated (it is display type, not a column).
  Body columns are justified; soft hyphens come from `compose/gazette.py` (`paras()`), not the browser.
  Existing hard hyphens in compounds (regular-fee) are kept as non-breaking hyphens so they do not vanish at a line break.

## 5. Alignment (be anal — this is what looks professional)
- Boards (ratings, scoreboard, signups) are TABLES with fixed layout, never loose lists:
  - columns line up vertically across every row; dates/ratings right-aligned or in their own column;
  - `font-variant-numeric: tabular-nums` anywhere numbers stack;
  - consistent cell padding; row rules 0.5pt, header rule 1.5pt.
- Names in Ratings Earned align in a column — never ragged free text.
- Hanging indents for multi-line scoreboard items so wrapped lines align under the text, not the label.
- Baselines across adjacent columns should end within a line of each other; no orphaned headers
  stranded at a column bottom.

## 6. Fill rule
- EVERY page must be filled entirely, top footer to bottom footer. A half-empty page looks broken.
- If content runs short, the bot must TELL FRANK what and how much is missing ("back page needs
  ~150 words or one box") so he can fill the blanks — never stretch type, never widen leading,
  never ship white space to fake fullness.
- If content runs long, cut per §11 / CONTENT-HIERARCHY (never furniture,
  never shrink type) — never shrink below the type minimums to force a fit. If a late add
  would make 3 pages, reflow and trim **Clark fill** stories first (v3.20).
- `compose/render.py` measures the footer gap **per column** (including `.page2-lower` and other
  multi-column splits), not only the tallest sibling. The worst column is the page's number.
  FLAG above 0.75in. It also measures the blank at the bottom of **every column, rail and box
  in every row band**, and any float hole beside a photo, and FLAGs any of those holes above
  0.35in — filling the gap above the footer is not enough if it has pushed white space up
  into a short rail. It also measures **every inter-block gap** (page stack and each column)
  against the `--gap-block` spacing token and FLAGs anything outside 5–12.5pt (touching
  boxes, a stretched container). Fill shortfalls with **content first** (§18 fix order) or by
  asking Frank for copy; never invent or pad prose. If a hole remains, report its size and
  location.
- Art (photos, comics, diagrams, illustrations) is the flexible element; the words stay put.
  `compose/render.py` sizes each `art()` slot against this same instrument (§19). A shortfall
  word-count in the fit report is a hint only — cuts still follow §16, never the hint alone.

## 7. Mandatory visual QA (every render, no exceptions — human or bot)
Render to PDF, rasterize pages to PNG, and LOOK at them. Checklist:
- [ ] Reality / provenance (§0b / PLAN §1c): no invented facts about real people; every printed fact traceable; sample/pretend not treated as real?
- [ ] Exactly 2 pages for 1 sheet?
- [ ] Header/footer chrome absent?
- [ ] No icons/emojis/symbols in any heading?
- [ ] 3-column flow intact, no column widowed/orphaned?
- [ ] Both pages filled top-to-bottom (no dead zones > ~0.75in)?
- [ ] Every board table: columns aligned, numbers tabular, rules consistent?
- [ ] Masthead crisp; dateline = centered edition + meta (Playfair SC, not three-span Arial); footer complete; flanks have air from logo?
- [ ] B&W-safe: no washed gray text, no muddy fills?
- [ ] Proofread: names spelled right, dates/days consistent, no foil/saber leaks? No
      “Epee”/“(Epee)” labels on club boxes, headings, captions or our fencers’ events (§0c)?
- [ ] Captions (§19 / §0e #11): only names that can be used confidently; no left/right
      order unless verifiable; if a name is not certain, describe the scene and do not
      say that anyone is unnamed, unknown, or unidentified?
- [ ] Drop cap (§2a): on the page-one lead / page-two feature, the drop cap is not the
      same letter as the headline's first letter (compose adds `no-drop` when they match)?
- [ ] Composition bar (§0): tailor-made for Elite FC — not slot-dump; hierarchy alive;
      flanks/dateline designed; page 2 not equal tiles?
- [ ] Voice (§0a): newsletter-tight; reporter unless guest/opinion; tone fits each piece;
      no fake Gazette Staff bylines (guests only)?
- [ ] §8: prose never in `.box`; `.rail-title` has no underline; no `<hr>` between page-2
      article bands (Read preview-p2.png — confirm)?
- [ ] Parent Q&A (§8a): if present, `.rail-block.qa` (no border); anonymous unless named;
      no Frank byline; 40–70w; usually one?
- [ ] Art-fit (§19): each illustration keeps its aspect (no silent crop); flush to the
      column grid when a stack or float fits; a fit FLAG or a side gutter over ~0.25in
      is a defect?
- [ ] Header-rule gap: first content on each page sits a full `--gap-block` (7pt, never
      under 5pt) below the dateline's bottom rule — boxes especially must not kiss the
      PAGE TWO / edition rule? (instrument `header_gaps`; a FLAG fails the eye check)
- [ ] Results tone (§0d): no printed "Nth of M" below the inclusion bar or in the bottom
      half of the field (box, captions, shorts, notes, deadlines) unless Frank cleared
      that place for print? Compose fails the rest automatically.
Any NO = fix, re-render, re-check. Fitting on the page is necessary but NOT sufficient —
it must look purpose-built for this club. **A proof is not “done” (and no “proof ready”
doorbell goes out) until Clark has opened and inspected every page PNG** of the current render
(v3.20 — reaffirmed from the first real run).
**The eye check gate (Frank t229u, 2026-11-16: "we must always check every proof by eye").**
Every proof goes through `python3 compose/eyecheck.py <pdf> --report=<fit-report.json>`
before it goes to Frank, and is sent only when `python3 compose/eyecheck.py --verify <pdf>`
says SENDABLE. The eye check renders the previews, maps every blank rectangle with pictures
masked out (rule: no blank over ~1.5 sq in that is at least 0.75in tall anywhere; the band
above the footer at most ~0.5in), reads the instrument's FLAGs and inter-block gaps, turns
holes into length targets ("page 1: add ~N words in X"), and asks a **different model**
from the composer (Claude Code `sonnet` by default) to grade the page against No. 6's
approved pages with a rubric: blank space, even gaps, no widows/slivers, photos sized for
role, one focal point, alignment. Any "major" issue fails the proof; "minor" ones are listed
for Clark. Only Frank can waive a FAIL (`waived_by` in eye-check.json). The eye check does
not replace Clark: he still opens every preview himself.
Store page previews at **200 dpi** (`pdftoppm -r 200`). Board-level QA must be done on zoomed
crops of each table, not full-page thumbnails — alignment cannot be judged through frosted glass.

## 8. Box-free articles; borders only on tables (locked 2026-10-06; **tightened 2026-10-07**)
- ARTICLE text flows WITHOUT bounding boxes: headline, optional dek, justified text, nothing else.
- **Borders (`class="box"`) ONLY on tabular utility** — ratings, scoreboard, signup board,
  club calendar table, Where-to-Watch table, and any other board. If it is primarily a
  `<table class="board">`, it may sit in `.box`.
- **Prose furniture is NOT a box.** Tips, About blurbs, Next-week asks, one-sentence
  explainers, Cheer Tips, Fencing 101-style copy — even when they live in a rail — use
  `.rail-block` (or bare flow): **`.rail-title`** + paragraphs, **no outer border** and
  **no title underline**. Putting article-shaped copy inside `.box` is the recurring defect
  Frank flagged across versions. Title underlines (`border-bottom` on `.boxtitle`) belong
  **only** inside `.box` tabular utilities — never on rail prose. Stacked `.rail-block`s
  separate by margin only; never insert `<hr>` or a fake rule between them.
- Do **not** treat “utility” as a license to draw a rectangle around prose. Killed sections
  (About / Fencing 101 / Milestones / Next Gazette placeholders) stay killed in live weeks;
  samples must still follow the no-prose-border rule.
- Columns are separated by `column-rule` (1pt vertical rule) — the classic newspaper divider.
- Lead headline lives inside the lead columns per §17 (never full-bleed over a rail).
- Comic slot: dashed/aspect-ratio frame when real panels land (that frame is the comic, not
  an article); placeholder min-height is prototype-only.

## 8a. Parent Q&A — `.qa` pattern (locked 2026-10-07, plan v3.18)

Recurring **content category** (CONTENT-HIERARCHY slot **Parent Q&A**). Not a boxed board.

- **Markup:** `<div class="rail-block qa">` + `<div class="rail-title">Parent Q&A</div>` +
  `<p class="q">…</p>` + `<p class="a">…</p>`. **No** `.box` border, **no** title underline,
  **no** `<hr>` under the block (same prose-rail rules as §8).
- **Type:** `.q` = bold italic body (question). `.a` = justified body (answer). Optional
  `Q.` / `A.` labels via CSS `::before` (small sans bold) or plain text — keep quiet.
- **Identity:** default **anonymous asker**; **no Frank byline**. Name someone only when
  they asked to be named. Guests elsewhere still follow §0a.
- **Budget:** 40–70 words for the pair. **Default one** Q&A per issue; a second only if
  space remains after the cut hierarchy.
- **Voice:** clear parent-facing reporter answer; tone per the question (PLAN §1b). No
  invented rules or points — cite/staging provenance required (§0b).
- **Prototype:** `prototype/qa-block.html`.

## 9. Layout patterns — select, never invent (locked 2026-10-06; OPEN 2026-10-07)
- **Today (V1):** ship **Template A only**. Match the locked sample `issues/2026-10-14`
  (v3.14). Varied article spans/heights inside that shell are composition (PLAN §1a), not a
  new template — still no freehand box placement.
- The long-term idea: a small pre-defined pattern vocabulary (e.g. FRONT-A: lead + rail;
  FRONT-B: 3 equal shorts; BACK-A: 3 rails). The agent SELECTS a pattern per issue based on
  content shape — it never hand-places boxes or invents arrangements per issue.
- A new pattern is created only as a design task with a test render; once good, it is LOCKED
  and added to the set. Patterns are vocabulary, not improvisation.
- **OPEN (Frank deciding — PLAN §4):** keep **2–3 locked full templates** and rotate weeks,
  vs **one Template A shell + constrained pattern selection** so the page feels more dynamic
  each time (real-newspaper energy) without unconstrained chaos. Another agent warned that
  open-ended dynamism gets messy. Until Frank picks: do not add Template B/C and do not
  invent layouts. Document the decision here when it lands.

## 10. Flexible table widths (locked 2026-10-06)
- Every board supports width variants: `.w1` (1 col rail), `.w2` (2 cols), `.w3` (full width).
- Width is chosen by CONTENT volume (few rows = rail, many rows = full width), never forced.
  A 3-row signup board is a rail; a 10-row board earns full width.
- Fixed table layout, declared column widths, tabular numerals, right-aligned dates/ratings —
  alignment is template property, not per-issue tweaking.

## 10a. Nearby Tournaments — one block per tournament (locked 2026-10-18, Frank)

- Each tournament is ONE block: `.tourney` → `.tourney-head` = **NAME** · town · dates (once), then a
  single `table.board`. Days are sub-rows inside it (`tr.day`, e.g. `SATURDAY, OCT. 24`, or
  `NO. 5 · SUNDAY, NOV. 8` for a numbered series), in chronological order. Never split one tournament's
  days across columns or repeat its heading per day (readers took Sat/Sun halves as two events).
- Columns: `Time · Event · Elite FC` when times are sourced (check-in close per USA Fencing),
  otherwise `Event · Elite FC`. No guessed times.
- Arrangement inside the full-width box: blocks flow top-to-bottom in `.board-split` halves; the
  biggest tournament takes the left half (or the full width if it is tall enough), smaller
  ones stack in the right half in date order. Venue/count note (`.boxnote`) stays under the board.
- CSS: `compose/template-a.css`. Helpers: `tourney()`, `board_split()` and `results_table()` in
  `compose/gazette.py`. `tourney(layout="auto")` uses a Day column when most days hold one event;
  busy tournaments keep day sub-rows. Club Results prints the tournament and date once as a sub-row.
  (`prototype/template-a-v2.css` is superseded for new issues; historical monday-v* pages may still use it.)

## 11. Word budgets — measure once, write to fit (locked 2026-10-06; stretch refresh 2026-10-07)
- Each pattern slot carries a WORD BUDGET calibrated once per template. Current calibration
  (8.5pt, ~2.4in columns): ~40 words per column-inch. Recalibrate if type or columns change.
- The writer receives exact budgets per slot (see CONTENT-HIERARCHY.md) — **no weekly
  guessing.** Visual scale (type + column span) follows the slot's CSS (§4); words follow
  the Budget column. Template enforces importance; writer fills the range.
- **Stretch hierarchy (when short):** (1) grow lead toward the top of its 150–180w range;
  (2) grow Secondary A toward top of 80–100w; (3) add TV/streaming rows or club-events
  items; (4) **Clark fill** with Frank-vetted items (Frank may veto at proof — v3.20). If
  still short after that → **FLAG TO FRANK** with what and how much is missing
  (inches/words). Never stretch type or leading to fake fullness.
- **Cut hierarchy (when long) — v3.20 content-heavy order (canonical: CONTENT-HIERARCHY):**
  standing / utility boxes give way to stories. (1) drop the regular Weekly Classes table
  (changed/special class → one-line note instead); (2) shrink tournament boards to the
  nearest / most important events and Elite FC entries only; (3) trim then drop other
  utility boxes (deadlines, TV, glance, comic); (4) then stories — Clark fill / Secondary B
  first, then NJ HS, then Secondary A / lead toward minima. Never cut furniture (masthead,
  dateline, footer), club results, ratings, or the signup board entirely (it shrinks).
  Page 1 vs page 2 placement stays flexible. Never shrink type or cheat margins.
  Oversupply ~115% then cut is mandatory (§16).
- Killed fillers (do not stretch with these): Fencing 101, Milestones, scoreboard strip.

## 12. Masthead flanks + dateline (locked 2026-10-07; dateline v3.12; flanks v3.14)
- Logo ~58–62% width, centered in `.masthead` (retune if quotes wrap badly).
  Nothing above the masthead row, ever.
- **Flanks (beside the logo) — prose quotes, not Vol/No/date:**
  - LEFT (fixed): `Published by a fencing parent and his bot.` (from No. 3; Nos. 1–2 printed "with a bot"). One-line config: `flank-quotes.json` → `left_flank_fixed`; Frank may reword "his bot".
  - RIGHT (default from No. 2, v3.32): `It is better to deserve a rating than to have one.`
    (`flank-quotes.json` → `right_flank_default`). No. 1 printed "Know yourself, know your
    enemy, know where you left your glove." Other quips in `right_flank_quips` only if Frank
    picks one for an issue. Wrap is OK (two lines at Template A widths).
- **Flank presentation (v3.13 ears; v3.14 gap):**
  Serif face (**Libre Caslon Text** / Times), **not** bold Arial side-rules.
  Each ear: thin **0.75pt** top + bottom hairlines (no chunky 2pt side borders).
  Text centered in its ear. Left: **small-caps**, **7–7.2pt**, light tracking.
  Right: **italic**, **7–7.2pt**, sentence case. (These were ~6.5pt / ~6.8pt through No. 6;
  raised 2026-11-11 so ears meet the §4 type floor. Masthead and dateline design is unchanged.)
  Never widen the logo to fill whitespace.
  Do **not** revert to Arial + 2pt side rules.
  **Clear air from the masthead logo:** logo ~**50%** width with **`margin: 0 10pt`**
  on the img (PNG flourishes run to the image edges — CSS flex gap alone is not enough),
  `.masthead` gap ~**18pt**, flank padding ≥ **5pt 7pt**. Closest hairline-to-art air
  should read ~**28–32pt** (≥ ~0.4in). Hairlines must **not** kiss the nameplate.
  Retune margin/gap before shrinking type.
- **Dateline** (v3.12 — replaces three-span Arial bar): centered stack, not flex spans.
  - Top: **3pt double** rule; bottom: **2pt solid** rule.
  - `.edition`: **`<Weekday> Edition`** from actual publish day (page 1) or **`Page Two`** (page 2) — Playfair Display SC
    / Cinzel, ~12.5–14pt, tracked uppercase.
  - `.meta` under it: Libre Caslon Text / Times, ~8pt small-caps —
    `Vol. I — No. N · Chatham, N.J. · Month D, YYYY` (page 2: `Club Calendar & Notes · Vol/No`).
  - No SAMPLE / Pretend / middle badge. Do **not** revert to three-span `space-between` Arial.
- Price / "Epee Only, As Always" flank lines: killed (v3.8).
- **Page 2 article bands + rail furniture:** no `<hr class="rule">` between article rows
  or between stacked rail-blocks. No `.boxtitle` underline on prose rails — use
  `.rail-title` (borderless). Column rules (`.cols3.ruled`) and utility `.box` borders
  (with `.box > .boxtitle` underline) stay. Page 1 may still use rules between major
  bands when they help. **Visual QA:** after render, Read preview-p2.png and confirm
  About / Cheer Tip / Youth Points / Next Week titles have **no** horizontal line under
  the heading.

## 13. Footer pinning + gap instrument (locked 2026-10-06; copy lock 2026-10-07)
- `.page` is a flex column with min-height 10.1in (Letter minus our @page margins);
  footer uses margin-top:auto (and flex-shrink: 0) so it always sits at the page bottom.
  Shortfalls appear as honest daylight ABOVE the footer, never hidden below it.
  Do not change `.page`'s `display` (including during art-fit): `display: flow-root` on
  the page kills flex pinning, shrink-wraps the page in print, and leaves blank paper
  below the footer.
- **Footer copy:** issue number + for-fun disclaimer only (e.g. tips path / "just for fun").
  No "printed at the club" language; no print-timestamp line. Dateline already carries
  Vol/No and date — do not restate a full dateline in the footer.
- `compose/render.py` measures the gap above each footer **per column** via CDP (including
  `.page2-lower`, `.split`, and `.board-split`), and reports inches. The worst column is the
  page's number. FLAG above 0.75in. It also measures the footer's position against the
  physical content-box bottom (10.1in from the top of `.page`, not the element's used
  height — a shrink-wrapped page would hide blank paper below the footer) and FLAGs any
  page whose footer is not there (tolerance 0.15in). For every multi-column row it also
  records the blank at the bottom of each column/rail/box (row content-box bottom minus
  that column's ink) and FLAGs any hole above 0.35in, plus the same threshold on a
  floated art slot whose wrapping text does not reach the art's bottom (or vice versa).
  After art-fit, a row-balance pass (`compose/balance.py`) may move a short box into the
  shorter column, pair photos in a row, or scale / face-safe-crop a photo to close those
  holes. **Since 2026-11-16 (Frank t229u) that pass is report-only**: it lists each hole with
  a plain-words suggestion and touches nothing (`--balance=pair` opts in to the one move it
  still has, putting two stacked photos side by side; `--no-balance` skips it). It never
  dissolves a row, moves a box out of its row, or crops a photo to move blank space.
  A build that FLAGs writes `<name>.FAILED.pdf` and leaves the proof path untouched, so a
  failed check never leaves a sendable proof. It also checks the 7pt type floor on
  every text element (ears, captions, credits, kickers, board heads) and counts hyphenated
  line breaks.
  The art-fit pass uses this same instrument as its verifier (`--report` includes `art_fit`
  when slots were present; `--fit-report=FILE.json` writes the decisions alone).
  Thumbnails are for taste; NUMBERS are for fill. Eyeballing fill is banned.
- The instrument (not the eye) decides whether a page passes; the eye decides whether it is beautiful.

## 14. Header/data alignment (locked 2026-10-06)
- Numeric and date columns right-align BOTH the header and the data (`.r` on th and td).
  A left-aligned DATE header over right-aligned dates reads as broken even when rows align.
- Audit every header/data pair on every render — one template rule, all boards fixed.

## 15. Meta columns get fixed narrow widths (locked 2026-10-06)
- Right-aligned dates/ratings must sit SNUG against their row content, not float at the far
  edge of a wide equal column. Every board declares a `<colgroup>`: meta columns
  (dates, ratings, SRC) get fixed narrow widths (0.5–0.8in), content columns take the rest.
- Equal-width columns are banned on boards. A date hugging the right edge of a 2-inch
  column, detached from its row, is the exact defect this rule exists to kill.

## 16. Oversupply, then cut (locked 2026-10-06)
- The writer ALWAYS generates ~115% of page capacity. Cutting is a designed step, not a failure.
- Cut strictly bottom-up per CONTENT-HIERARCHY.md order (lowest priority goes first).
  Never cut furniture, never shrink type, never cheat margins. The refinement to the
  standing rule: oversupply is mandatory, and 115% (not 200%) keeps cuts cheap and fast.
- Sections are built size-flexible (rows/words grow and shrink) so any hierarchy-compliant
  selection fits — provided the oversupply exists. No oversupply, no fit guarantee.

## 17. Headline scoping (locked 2026-10-06)
- The lead headline and dek live INSIDE the lead columns — never full-bleed above
  a rail. Full-width headlines visually collide with top-right rail boxes.
  Byline only if a real guest wrote it (see §0a); omit otherwise.
- The rail rises to the very top beside the dek. Rebalance lead word budget against rail
  height whenever this arrangement changes (see §11 budgets).

## 18. Region balance (locked 2026-10-06; in-row holes 2026-11-16)
- Page-level fill is necessary but not sufficient: columns WITHIN a row must end within
  0.35in of the row bottom (the fill instrument FLAGs any column/rail/box bottom gap
  above 0.35in). A two-column-wide hole under a short lead next to a tall rail is a
  defect even when the footer reaches the bottom. Column-spread (deepest minus
  shallowest) is still reported and FLAGs above 0.5in.
- `compose/render.py` reports those per-column bottom gaps and the spread alongside the
  per-column footer gap. **Fix order (restored 2026-11-16 after the No. 7 v2 review):**
  1. Content: grow or trim the stories beside the hole with vetted copy, using the eye
     check's length targets and the recipe's short/standard/long variants
     (`gazette.copy_length`, `recipe/lengths.json`). Never pad with unvetted facts.
  2. Art: scale pictures up or down (the 2.2in photo ceiling is soft, §19).
  3. Arrangement: pick another of the recipe's candidate arrangements (tall vs wide box,
     photo pair vs float, rail vs full width); `python3 compose/arrange.py issues/<date>`
     renders them all and ranks them; show Frank the top two when it is close.
  4. Otherwise report the hole's size and location to Frank.
  The balancer does not move boxes, dissolve rows or crop photos. In a `.board-split`,
  box notes go under the shorter half rather than as one full-width line under both.
- **Spacing tokens.** One set of gaps, defined once in `compose/template-a.css`:
  `--gap-block` 7pt between any two stacked blocks (one page-level rule and one column
  rule apply it to every block class), `--gap-gutter` 9pt side by side, `--gap-inner` 3pt
  inside a block, `--gap-tight` 1.5pt for captions and credits. Do not hand-set a block
  margin anywhere else.

## 19. Photos — fit, no silent crop (locked 2026-10-07, plan v3.9)
- Default CSS: `width: 100%; height: auto;` — preserve the original aspect ratio. **Never**
  use `object-fit: cover` or a hard `max-height` that silently crops the frame in the
  stylesheet. A prepared crop is a different thing: see the backdrop-crop note below.
- Grayscale filter (`filter: grayscale(100%)`) may stay for B&W print.
- Soft ceiling: if a photo would print taller than **~2.2in** in its column, tell Frank in
  the proof note; it is a WARN, not a gate (Frank t229u, 2026-11-16: images scale up and down
  to make content fit). The hard cap is 4.5in tall (`art.PHOTO_MAX_H_IN`). Do not auto-crop.
  Measure **as displayed** (honor EXIF orientation) — a 640×480 file with orientation=6
  renders as portrait and can exceed the ceiling even when the file header looks landscape.
  Sample note (2026-10-14): `club-newsletter-photo-1.jpeg` FLAGS at ~3.1in in a 1-col;
  issue used landscape `club-newsletter-photo-2.jpeg` (~1.8in) instead.
- Caption under the image (sans ~7pt). Credit is one short black line under the caption
  (author / source, licence with version, "(cropped)" if changed). No file names or URLs
  in the printed line; the full attribution stays in `sources.json`. Published issues keep
  the credit they already printed. Frank still chooses on the Budget which frames run; layout
  only scales to column width, except for the prepared crop below.
- **Face-safe backdrop crop (2026-11-16; balancer use retired the same night).** The
  balancer no longer crops anything. `balance.safe_cover_crop` stays as an editorial helper
  for a crop Frank asks for. It writes a sibling `*-fillcrop` file that cover-crops a portrait's backdrop
  and floor only. A keep-band (default 10–55% of the original height) must stay intact
  so faces and torsos are not touched; a target that cannot contain the band is
  refused. The original file stays; the printed credit must include "(cropped)". This
  is not CSS `object-fit: cover` and is not a silent crop. Lettered comics are never
  cover-cropped; they may shrink within the art-fit floors. Photos may also scale
  within the 2.2in ceiling and the 1.2in crop floor.
- **Caption naming (v3.20, tightened v3.52):** name **only people who can be named
  confidently** (Frank has confirmed them, or a vetted club source identifies them). No
  left/right order unless Clark can actually tell who is who from the image. If a name is
  not certain, describe what the picture shows and do not put any name in. Never write
  that people are unnamed, unknown, unidentified, or "not named here," and never draw
  attention to the omission (§0e #11). Don’t call a placing “podium” unless the photo
  shows one; tie the caption to results already printed. Look at the image before writing.

### Art-fit — size the picture, not the type (v3.48)

Photos, comics, diagrams and illustrations share one fitter (`compose/art.py`, driven by
`compose/render.py`). Text is composed first. The fitter then measures leftover room in the
slot's region and picks a printed size that keeps the native aspect ratio (art-fit itself
never crops, never uses `object-fit: cover`, never a hard `max-height` that clips the
frame). The balancer does not crop. A prepared face-safe backdrop crop is only applied
when Frank asks for one (§19 above).
Widths snap to the
column grid (one column, two columns, or full width).

- **Call it through `art()`** in the recipe, from a `recipe/art.json` manifest (required
  fields: `id`, `src`, `kind`, `alt`, `region`). Photos still need a caption and a credit
  (§19 above). A diagram may go full width only with `allow_full`. Educational figures
  still default to span 2 (§3).
- **Stack first, flush to the grid.** If a full-region stack passes the hard gates, that
  is the answer. If it is too tall, the fitter steps to a narrower float and lets the
  following prose wrap beside it (allowed under or beside the lead). A small side gutter,
  at most 0.25in, flush left, is a last resort only when no grid width lands in the
  leftover; do not center a short stack to split the leftover on both sides.
- **Hard gates** (any failure FLAGs the build): no overflow and no footer overlap; the
  gap above the footer in the art's own region is between 0 and 0.75in; spread across
  the row that holds the art is at most 0.5in; aspect stays within 1%. Mid-search soft
  warnings (a hole under a float, dpi below the soft target, a region off the nominal
  grid) never demote a legal stack. After art-fit, the fill instrument FLAGs any
  remaining in-row column gap or float hole above 0.35in. The row-balance pass is report-only
  (lists suggestions; `--balance=pair` may pair two stacked photos) and does not move boxes
  or close holes on its own.
- **Floors, within reason.** Photos and wordless or lightly lettered comics and
  illustrations: 1.6in minimum printed width. Lettered comics (`lettered` or
  `lettering_px` in the manifest): 3.0in hard / 4.5in soft. Raster photos: 150 dpi hard
  / 200 soft. Raster line art: 200 / 300. Vectors have no dpi floor. The 2.2in photo
  height ceiling above is a soft WARN; the hard cap is 4.5in. An asset may set `min_size`, but keep a sane floor.
- **One flex slot per page** in v1. The art must come *before* any prose meant to wrap
  beside it. Put `margin-top: auto` on furniture, not on the art. If nothing passes, the
  build FLAGs and the fit report states the shortfall (including a word-count *hint* —
  not a new cut policy; §16 still governs cuts).
- **Published Nos. 1–7 are unchanged.** `render.py` refuses to write a PDF into an
  APPROVED issue folder unless you pass `--force` or write the file somewhere else.
  Fitting is on by default for new issues that call `art()`; `--no-fit` skips it.
  The row-balance pass runs after art-fit by default in report-only mode; `--no-balance`
  skips it.

## PDF filename & download (locked 2026-10-15)

Each published issue has **one** canonical PDF, uniquely named:

`en-garde-gazette-no-<N>-<YYYY-MM-DD>.pdf`

Examples: `en-garde-gazette-no-1-2026-10-08.pdf`, `en-garde-gazette-no-2-2026-10-13.pdf`.

- Lives in `issues/<date>/` (and the site/docs copies). Do **not** use a bare `paper.pdf` for published issues.
- Render with: `python3 compose/render.py issues/<date>/issue.html issues/<date>/en-garde-gazette-no-<N>-<date>.pdf`
  (`prototype/render.py` still works; it is a shim). Then run the eye check
  (`python3 compose/eyecheck.py <pdf> --report=<fit-report.json>`) and send only when
  `python3 compose/eyecheck.py --verify <pdf>` says SENDABLE (STYLE-GUIDE §7). A FLAG writes
  `<name>.FAILED.pdf` and leaves the proof path untouched. After the PDF, write previews at 200 dpi:
  `pdftoppm -r 200 -png <pdf> issues/<date>/preview` (eyecheck also writes these). `render.py` will also refuse to write
  into an APPROVED issue folder (same rule as `write_issue`); use `--force` or a path outside
  that folder for a trial. `--report` / `--fit-report` write measurements to JSON.
- Composer: start from `compose/recipe_template.py`, copy to `issues/<date>/recipe/compose.py`.
  An issue whose `issue.json` status starts with APPROVED is frozen; in-place compose needs `--force`
  or `--out=PATH` for a trial. Published Nos. 1–7 stay frozen.
- Site `issues.json` `pdf` field and the Download button must point at that filename so browsers save the unique name.
- PDF Author field (when set): **Nico's Dad** (Frank's joke byline).

## Archive whisper on the printed page (locked 2026-10-15; restyled 2026-10-18)

Every page footer is a trio on the 2.5pt rule — left `En Garde Gazette · Issue No. N`, centre
`Past issues · newsletter.teamremco.org`, right the for-fun disclaimer — all in the **same footer
type** (7pt sans caps, same tracking and colour). CSS class `.foot-archive` now inherits the footer
style (`compose/template-a.css`); it must not get its own size, weight, case or colour (Frank
2026-10-18: the smaller muted line looked shoehorned). Do not enlarge or promote it.


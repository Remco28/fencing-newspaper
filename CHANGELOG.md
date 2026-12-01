# Changelog — En Garde Gazette docs

Newest first. Earlier versions (v3.3–v3.19) are summarized in PLAN.md (status line, §8, §9).

## v3.53 — 2026-12-01
- **No. 9 re-issued** (Frank, chat 2026-12-01 4:48 PM ET: "Please publish this copy."): typographic correction of the edition first published 4:01 AM ET (proof v2, commit d2c9c2f, sha256 922f5acd02a2). Proof v3 (sha256 1d31425fb6ec) suppresses the drop-cap M under "Mila Siu Wins…"; approved copy is unchanged. The first print remains archived at `issues/2026-12-01/published-v2/`. No. 10 staging was not touched.
- **Drop cap does not repeat the headline's first letter** (Frank, chat 2026-12-01 4:18 PM ET, published No. 9: the lead "Mila Siu Wins…" sat over a drop-cap M on "Mila Siu came home…"). STYLE-GUIDE §2a: if those letters match, compose suppresses the drop cap (`no-drop`) and leaves a plain opening; recipes need no markup and copy is not rewritten to dodge the letter. `check_issue` warns if a span-2 lead or feature would still show the clash. CSS in `compose/template-a.css`; helpers in `compose/gazette.py`. Tests: `python3 compose/test_gazette.py`, `python3 compose/test_spacing.py`.

## v3.52 — 2026-11-30
- **Captions never say people are unnamed** (Frank, chat 2026-11-30 11:53 PM ET, No. 9 proof v1: a club group photo must not announce that names are unknown). STYLE-GUIDE §0e #11 and §19: if a name is not certain, describe the scene and leave the names out; never write that someone is unnamed, unknown, unidentified, or "not named here." `compose/README.md`, STAGING.md, `staging/weeks/next/COMPOSE.md`.

## v3.51 — 2026-11-28
- **Voice habits and polish layer** (Frank, chat 2026-11-28: "the changes you made are good enough. Let's go with it"). Came out of a reader's remark that the paper "felt very AI" and a review of Nos. 7 and 8 (`review-loop/`, kept outside git).
- **Writing, STYLE-GUIDE §0e:** ten drafting habits (say a result once, rewrite carried-over items, stop when the facts run out, explain for this weekend, be uneven on purpose, facts not phrasing from club emails, plain headlines, one caveat, go easy on a few constructions, print real words when they exist). `compose/voice_check.py` prints `voice WATCH:` lines on every compose and never blocks a proof. Tests: `python3 compose/test_voice_check.py`.
- **Look, STYLE-GUIDE §2a, from No. 9:** same layout, grid, sizes and word budgets. Fonts are embedded in each `issue.html` from `compose/fonts/` (`gazette.font_css()`), headlines in Playfair Display, labels in Libre Franklin, hairline column rules, heavier box tops, dateline diamonds, drop cap, end marks, photo keylines, italic captions. One marked section at the end of `compose/template-a.css`. Sample: `prototype/polish-no8/compare.html`.
- **Instrument:** `compose/render.py` `inkTop` reads a headline's top from its box (the display serif's text rectangle starts about 3pt above the visible line).
- Published Nos. 1–8 are unchanged and stay frozen.

## v3.50 — 2026-11-17
- **Budget spread** (adopted 2026-11-16 as the weekly budget page; Budget version 2 / v2.1 on 2026-11-17). Always called **Budget**, never Dummy; user-facing copy says Clark / Clark Kent, never “desk”. `pageVersion` is `budget-paper-v2`. What Frank sees: the two pages of the issue plus a bank, calibrated capacity, visual overset past a red trim line (with a spill well), resize handles, Wide/Tall layout variants (`scripts/budget_page/layouts.json`), Expand/Shrink/Clear. Vetting gates: unvetted items and photos cannot be placed; photo vets persist to `media/manifest.json`; unvetted photos are never auto-queued for next week; ingest refuses unvetted includes (exit 4). Auto placement is the default. **Manual** (Frank t234u–t237u): grab a block anywhere; a dashed outline shows the landing spot; drop on the bank or left of page 1 to remove it; framed photos scale to fit and are never cropped (Smaller / Bigger / Natural on the slip); overlaps warn only; undo is stacked; Back to Auto asks first. Optional submission fields: `publishDateAlt`, `budgetVersion`, `dataVersion`, `pages` `{slots, photos}`, `resize`, `layout`, `mode`, `manualLayout` `{page, col, span, topIn, heightIn}` (`col` is 0-based). Older submissions still ingest. Compose does not yet pack from `manualLayout` — Clark matches it by hand. Detail: `budget-demo/STANDALONE-README.md`, `scripts/README.md`.
- **Weekly rhythm** (Frank, 2026-11-17): curate through the week, Clark preps sections ahead, generate the Budget (Auto default), Frank modifies and adds; Manual only for final layout tweaks or to push one layout harder; then compose with the proof v3 process, eye check, Frank approves, publish. Canonical: STAGING.md.
- Tests: frozen No. 7 fixtures in `scripts/tests/fixtures/`; `python3 scripts/tests/test_budget_page.py`, `test_section_history.py`, and `test_budget_interactions.py` (headless Chrome, real pointer events).

## v3.49 — 2026-11-16
- **Eye check gate, one spacing token set, report-only balancer** (Frank t229u: “we must always check every proof by eye”). New `compose/eyecheck.py`: 200 dpi previews, a pixel blank map (no blank over ~1.5 sq in that is at least 0.75in tall; the strip above the footer at most ~0.5in), instrument FLAGs, word targets, and a vision critique by a different model (`sonnet`) against No. 6's approved pages; only “major” issues fail. `--verify` is the send gate. `render.py` writes `<name>.FAILED.pdf` if a check fails, so a failed proof never looks sendable. Spacing tokens in `compose/template-a.css`: `--gap-block` 7pt, `--gap-gutter` 9pt, `--gap-inner` 3pt, `--gap-tight` 1.5pt; gaps outside 5–12.5pt FLAG. `recipe/lengths.json` holds short/standard/long copy per item; grow/shrink is Clark's judgment after the eye check. `photo_pair()` places two photos side by side; `box_table(shape=)` gives tall and wide boxes; `compose/arrange.py` ranks candidate layouts. The balancer is report-only (`--balance=pair` may pair two stacked photos; it never moves boxes, dissolves rows or crops). The 2.2in photo ceiling is a soft WARN; 4.5in is the hard cap. STYLE-GUIDE §7/§18/§19, `compose/README.md`. No. 7 proof v3 used this process (Frank t232u: keep it up next week).

## v3.48 — 2026-11-11
- **Art-fit system** (Frank, chat t212u, 4:50 p.m. ET: build the design; answers at t211u, 4:35 p.m. ET). New issues size photos, comics, diagrams and illustrations to leftover room in the measured region, at native aspect, snapped to the column grid. `compose/art.py` holds the policy (eligibility, candidate list, `choose()`); `compose/fit.js` applies and measures in one Chrome session; `compose/render.py` runs the fit pass, then the existing per-column fill instrument as the verifier. A legal stack always wins and sits flush; if it is too tall, a narrower float lets following prose wrap beside it (including beside the lead). A side gutter of at most 0.25in, flush left, is a last resort only. Wordless or lightly lettered comics may print as small as the 1.6in illustration floor; lettered comics keep 3.0in hard / 4.5in soft. If nothing passes, the build FLAGs with a shortfall report (word counts are hints, not a new cut policy). Recipes from No. 7 use `art()` / `recipe/art.json`. `render.py` refuses to overwrite a PDF in an APPROVED issue folder without `--force`. Published Nos. 1–6 stay frozen. Tests: `python3 compose/test_art.py` (no Chrome); `python3 compose/test_art_fixtures.py` (Chrome, writes only under `/tmp/gz-fixtures/`).

## v3.47 — 2026-11-11
- **Shared Template A composer** (Frank, chat t207u, 3:59 p.m. ET: adopt the general changes from the Fable 5.2 sample). New issues compose from `compose/`: `gazette.py` (helpers; repo root from `__file__`), `template-a.css` (the one stylesheet), `render.py` (fill instrument measures the footer gap in every column, including `.page2-lower`), `recipe_template.py`, and vendored `pyphen` for hyphenation. Kickers are 7.25pt, the dek is left-aligned, ears are 7–7.2pt (meeting the §4 type floor), hard hyphens in compounds such as `regular-fee` are preserved as U+2011, credits are black, split-board notes sit under the shorter half, Club Results groups tournament + date once, and thin On the Road boards use a Day column (busy boards keep sub-rows). Previews are 200 dpi. Published Nos. 1–6 (PDFs and `issue.html`) stay frozen; their recipes refuse an in-place overwrite without `--force`. The No. 5 / No. 6 page reshuffles from the sample were not adopted. Budget-page work is out of scope for this change.

## v3.46 — 2026-11-06
- **Issue build folders renamed `build/` → `recipe/`** (Frank, chat 2026-11-06). `issues/<date>/build/` (`compose.py`, `overrides.json`) went missing from the working tree three times (found 2026-10-30, 11-02, 11-06) with no repo script, commit or teammate command responsible; the 10-28 box restore dropped every directory named `build`/`.build`, so the likely cause is something outside the repo treating `build` folders as disposable. Renamed for all three issues, updated the self-paths in each `compose.py`, the `build` command in each `issue.json`, and STYLE-GUIDE. Future issues keep their compose files in `issues/<date>/recipe/`. Earlier entries mentioning `build/` are history.

## v3.45 — 2026-11-02
- **Budget versions with decisions captured (Frank, chat 2026-11-02):** the 9:21 ET No. 5 budget went out without the vetting from Frank's earlier upload. The submission JSON was never ingested (not on the box, no ingest record), and ingest only ever recorded vets: includes, notes and answers lived only in the page's browser storage, so any rebuilt page started from Clark's proposals. Fixes:
  - `staging/weeks/<pile>/budget-versions.json` is the per-week counter plus decision log. `ingest_budget_submission.py` appends one decision entry per submission: includes/excludes, photo picks, slot notes, answers, notes, order, vets.
  - `build_budget_html.py` numbers each build: `budget-no-<N>-<date>-v<K>.html`. It bumps K only when the data (lineup, items, media, decisions) changed. The page header shows "Budget vK · decisions captured through <time ET>". `--preview` builds an unnumbered `-preview.html`.
  - The page starts from the latest decision entry (Reset returns to it). Browser progress saved before that submission is set aside with a notice.
  - The build refuses to run while a `budget-submission-no-<N>-*.json` sits un-ingested in `/workspace/uploads`, `~/Downloads` or `budget-demo/submissions/inbox/`; `--allow-pending` overrides.
  - No. 5's two earlier pages (9:06 and 9:21 ET, both `-next.html`) are logged retroactively as v1 and v2; the next build is v3.

## v3.44 — 2026-10-30
- **Bot renamed Gazette Desk → Clark Kent** (Frank, chat 2026-10-30). Live docs, scripts, the budget page labels ("Notes for Clark", "Clark's read on this week", "Clark proposes"), `sections.json`, the No. 5 pile, roster notes and the history-photo cards now say Clark / Clark Kent; "Desk fill" is now "Clark fill". Intentionally kept: JSON keys `desk_fill`, `desk_summary`, `desk_verification`, `hide_desk_notes`; budget-page element ids/classes `desk`/`deskList`; and the public site's `site/js/desk*.js` / `EGG.Desk` engine (that "desk" is the tabletop the papers sit on, not the bot). "Club Desk" stays as a banned-byline example. Past changelog entries, archived staging weeks, issue inputs, vet logs and `budget-demo/archive/` are history and keep the old name.
- **Restored** `issues/2026-10-19/build/` and `issues/2026-10-26/build/` (`compose.py`, `overrides.json`), lost in the box restore of 2026-10-28 ~13:20 ET (every directory named `build`/`.build` on the box went missing; no repo script deletes them).

## v3.43 — 2026-10-26
- **The Vault entries list (Frank, chat 2026-10-26):** sections.json `the-vault.entries` now records each Vault piece with the issue it first ran in. THE WEAPON (No. 2) and the referee feature "Want to Referee? Start at the Club" (No. 4; Frank: "should probably go in the vault"). No. 4 prints it untagged; reruns carry "From the Vault · first ran in No. 4".
- **Club Results inclusion bar (Frank, chat 2026-10-26):** a finish prints at top 32 national (FIE/international = national or higher), top 16 regional, top 8 local; small fields (under ~16) only top 8 or a medal; always print a medal (top 3), a qualification, or a rating earned. Replaces the podium/top-8/climb definition in sections.json `club-results.rules`, STYLE-GUIDE §0d, CONTENT-HIERARCHY, PLAN.
- **No "also fenced" line, docs reconciled** with `sections.json` (Frank 2026-10-20): Club Results prints strong results only; everyone else is not printed. Updated STYLE-GUIDE §0d, CONTENT-HIERARCHY (house rules + results row), PLAN. Earlier changelog entries below are history.
- **No. 4 budget fix:** removed the also-fenced line and its question; Maksim Milinkovic's San José Junior WC 48th marked dropped (below strong-results bar); Brendan Mendez's Freehold 3rd is its own Club Results row; Maksim's Cadet WC 6th stays a row (placement pending Frank).

## v3.42 — 2026-10-19
- **Site top bar (phones):** under 400 px the bar is tighter and can wrap (min-height, not fixed height), so Archive/Re-mess drop to a second row instead of being cut off under large system fonts (Frank's S25 report). The desk re-lays out when its area resizes (ResizeObserver).
- **Site v5 mobile desk (Frank-approved approach B, built by Claude Code Opus 5.5):** no more 90° portrait rotation. The desk is always landscape in one world coordinate space with one scale; portrait phones zoom in (~158 px papers on a 360 px phone) and crop the sides with a soft fade. A visible play area (`desk.play`, edges 'rim' or 'wall') drives placement, clamping, bounces and tipping for every object, so future props get it for free. **Behaviour change:** on phones the cropped left/right sides are walls; pencils only roll off the top and bottom edges. Desktop and landscape phones unchanged. Placement now avoids burying lower sheets. Code: `site/js/desk-view.js` (+ `site/tests/desk-view.test.js`), `desk-engine.js`, `desk.js`; notes in `site/REPORT.md`.

## v3.41 — 2026-10-18
- **Desk issue selection** (Frank 17:41 ET): newest on top as before; the next 2 issues (1 on small screens) always in the pile; other slots filled at random without repeats from the whole back catalogue; duplicates only when there are fewer issues than slots (never a second newest on top). Count stays 7 / 5. Code: `site/js/pick-issues.js`; tests `node site/tests/pick-issues.test.js`. `publish_issue.py` keeps `tests/` out of `docs/`.

## v3.40 — 2026-10-18
- **No. 3 approved and published** (Frank 16:08 ET, proof v2): on newsletter.teamremco.org, newest on the desk. `issues/2026-10-19/issue.json` marked approved/published; new `issues/PUBLICATION-LOG.md`.
- **`scripts/publish_issue.py <date>`**: copies the issue PDF to `site/`, renders page images (220 dpi; 1870 px + 1200 px WebP), upserts `site/issues.json` newest-first, syncs `site/` → `docs/` safely (never empty). Idempotent. No commit/push.

## v3.40 — 2026-10-18
- **Photo from History pile: batch 2 (13–18) added as backup** (Frank's photo agent, 19:26 ET): 13 Haiti fencers 1898, 14 Roland Losert 1964, 15 Pavel Kolobkov 2007, 16 Nikolai Novosjolov 2012, 17 Kauter v Confalonieri 2012, 18 Fiedler v Nikishyn 2013. Compact cards in the batch-1 format. No resize was needed (all ≤1600 px); metadata stripped losslessly. All six licenses spot-checked on Commons, and all match. Flags (INDEX): 15–18 are modern, not period photos; 14 and 16 are weak (no fencing in frame); 13's epee link is indirect. Pile is now 18 entries.

## v3.39 — 2026-10-18
- **Nearby Tournaments: one block per tournament** (Frank 15:58 ET, reader feedback on the split Morris board): name · town · dates once, days as sub-rows in date order, `Time · Event · Elite FC` only when times are sourced. New default in `prototype/template-a-v2.css` (`.tourney`, `.tourney-head`, `tr.day`) and STYLE-GUIDE §10a.
- **Footer archive line integrated:** the footer is a trio in the same 7pt sans caps (no smaller muted line). Template A reference sheet (`issues/2026-10-14`) and the Nos. 1–2 sources carry the rule for any re-render; they weren't re-rendered.
- **Left flank:** "Published by a fencing parent and his bot." (from No. 3; one-line config `flank-quotes.json` → `left_flank_fixed`).
- No. 3 proof v2 rendered (shorter photo credit: Wikimedia Commons file name, CC0 link kept). Not published or printed.

## v3.38 — 2026-10-18
- **No. 3 proof composed** (Frank 15:23 ET: budget approved, Epee on Screen cut): `issues/2026-10-19/en-garde-gazette-no-3-2026-10-19.pdf` + `preview-p1/p2.png`, PROOF v1, not published or printed. Photo 06 cropped (bottom ~25% of floor; credit says "Cropped."); Club Results box dropped (no NJ JO qualifier results posted on AskFRED at ~15:24 ET). Composer and overrides in `issues/2026-10-19/build/`. Claude Code (Opus) proof check run; taken/rejected fixes in `issue.json`.
- **render.py sets PDF Author** (STYLE-GUIDE: "Nico's Dad"): stdlib incremental update of the Info dict after printToPDF (Chrome can't set it). Order: `--author=NAME`, else `<meta name="author">`, else "Nico's Dad". Title still comes from `<title>`.

## v3.37 — 2026-10-18
- **New recurring optional section: Photo from History** (Frank 2026-10-18, relayed by Grok Bot): one epee photo per issue, caption + credit mandatory, about 100–150 words including the caption (SECTIONS-MENU). New cross-issue pile `staging/history-photos/`: 12 entries distilled from Frank's research library (one compact .md each, plus a resized ≤1600 px JPEG), INDEX.md and a 3-line rights note. All 11 Commons licenses were spot-checked and match; 04 (LA84) is public domain by its 1928 publication date (US). Not yet in a budget; Frank picks. **Update 15:15 ET:** Frank approved 06 for No. 3 (page 2, 1 col, grayscale OK; INDEX marked). The budget page's figure cost now also counts caption/blurb/credit words (`cost.words`, optional `cost.head`).

## v3.36 — 2026-10-18
- **Claude Code is an optional second reviewer** (Frank 2026-10-18, relayed by Grok Bot): (a) copy check after vetting, before budget/compose; (b) proof check of rendered PNGs alongside Desk's own visual QA; (c) site and code work. Desk stays the writer and source-of-truth keeper; Claude Code never adds facts. Skip it if it's unavailable. PLAN §6, STAGING § Claude Code. First run: No. 3 copy check (Opus); taken/rejected fixes are logged in each item's `vet_notes`.
- **No. 3 budget feedback applied** (`issues/2026-10-19/budget-submission.json`, Frank 09:13 ET): Vet Worlds is now the lead (165w); the Controversial Call is rewritten for flow (v2, no new facts; v1 kept) and becomes the page-1 feature; Club Results runs only if a club fencer qualified at the NJ JO qualifier, otherwise the box is dropped (no "also fenced"); Overheard runs; gear and the weekly class table are out; Winter Camp stays "contact the club". Fill is about 84%; compose waits for Frank's additions.

## v3.35 — 2026-10-18
- **No. 3 budget built Sunday** (voice: Frank 2026-10-18 ~8:26 ET) instead of the Monday 8:50 routine. The No. 2 lineup is archived at `budget-demo/archive/practice-lineup-issue2-2026-10-13.json`, and the new `budget-demo/practice-lineup.json` is No. 3 (fill about 69% vetted, 74% with For the Parents).
- **By the Book is now Desk-written from the rulebook** (`reference/usa-fencing/`), so Frank's material isn't needed first (CONTENT-HIERARCHY row 12). First item: unjustified appeals (t.172 / t.174 / t.165).
- **Names rule:** official club/tournament pages are the source of truth, so the Desk stops asking Frank about names (STAGING § Names + pending entries, roster/README, STYLE-GUIDE §0b). Roster adds Samuel SarroWaite, Nora Li, Owen Li and Christina Jiang (AskFRED spellings). Nora/Owen relation is recorded as unknown.
- **Pending entries print** on the Nearby Tournaments board (CONTENT-HIERARCHY row 8, STAGING).
- Vets applied per Frank's voice instructions: Vet Worlds women (conditional on the fie.org check; met: US team gold confirmed), Elsayed (conditional on an authoritative source; met: FIE ranking + FIE article), Medeo #4/#5 combined line, gear one-liner, NJ HS one-liners, By the Book.

## v3.34 — 2026-10-13
- **fencing-api is supplemental** (chat: Frank 2026-10-13 22:57 ET): it does not replace direct AskFRED / FencingTracker / USA Fencing / email checks. Removed the "use it instead of scraping" wording. Cadence locked as an extra cross-check in each pass (daily quick look, Wednesday skim, Monday full pass, pre-budget) in SOURCES.md § fencing-api and STAGING ops cadence (0b). API-vs-direct disagreements are flagged for Frank.

## v3.33 — 2026-10-13
- **New source: fencing-api** (Frank's API over AskFRED / USA Fencing / FencingTracker; chat: Frank 2026-10-13 22:54 ET). SOURCES.md § fencing-api (coverage, limits, gentle use, staging as `source: "fencingapi"`, unvetted). Helper `scripts/fencingapi.py` reads `FENCING_API_KEY` from gitignored `.env`. Cadence **proposed** (daily quick look + Wed skim + Monday full pass + pre-budget); Frank to confirm before it goes into STAGING ops cadence. Test calls matched staged data (Morris Cup Cadet Men entrants; Medeo Y12 Mixed 5th for Christina Jiang; Milinkovic FencingTracker id).

## v3.32 — 2026-10-13
- **No. 2 reopened as PROOF v2** (chat: Frank 2026-10-13 12:01 ET; not yet printed): right flank now "It is better to deserve a rating than to have one." (default applies **from No. 2 onward**; `flank-quotes.json`, STYLE-GUIDE §12); board renamed "Go Cheer" → "Nearby Tournaments"; new **Deadlines** box (page 2, directly under the board): Ultimate Cup regular entry Oct 19 (extended), Morris Cup late entry Oct 22, Ultimate Cup late entry Oct 29, all from USA Fencing tournament pages. Awaiting re-approval.

## v3.31 — 2026-10-13
- **Masthead right flank default from No. 3:** "It is better to deserve a rating than to have one." (Frank, 2026-10-13 11:58 ET), replacing "Know yourself, know your enemy, know where you left your glove." Approved Nos. 1–2 unchanged. `flank-quotes.json` gains `right_flank_default`; STYLE-GUIDE §12 updated. Template A reference sheet (`issues/2026-10-14`) already carried this quip. Fit check: `staging/weeks/next/checks/masthead-check-no3.png` (wraps to two lines, hairlines clear of the logo).

## v3.30 — 2026-10-13
- **New occasional section "Controversial Calls"** (chat: Frank 2026-10-13 11:34 ET): article only when a real disputed call comes up. Structure: the call (verified facts) / the rule (rulebook + penalty guide, brief quotes) / both sides (labeled opinion) / the verdict (what the rules support, or "judgment call"). No naming referees critically; fencers named only with the family's OK; reality lock applies. CONTENT-HIERARCHY new § Occasional / triggered sections; SECTIONS-MENU 19c; PLAN §3.
- **Dear Ref back to MAYBE** (Frank: "isn't the worst thing"), separate from Controversial Calls; reverses the v3.28 "folded/dropped" mark.

## v3.29 — 2026-10-13
- **Board named "Nearby Tournaments"** (chat: Frank 2026-10-13 11:29 ET), replacing "Go Cheer" (kept only in history: No. 2 print, CHANGELOG, roll-forward archives). Applied to CONTENT-HIERARCHY (row 8, cut order; open question removed), SECTIONS-MENU, PLAN, STYLE-GUIDE, Template A reference heading (`issues/2026-10-14/issue.html` box title), budget page labels (`budget-demo/index.html`, `practice-lineup.json`), and staging next/ board items (`board: "Nearby Tournaments"`).

## v3.28 — 2026-10-13
- **Frank's answers to the hierarchy questions** (chat: Frank 2026-10-13 11:27 ET): no fixed section lengths (sizes are rough guides only; "Budget" column → "Rough guide"); Overheard on Reddit best at one per issue but skipped when nothing good; Deadlines box runs every issue (entry deadlines + renewals, months ahead), separate from and adjacent to the local tournaments board; "Go Cheer" being renamed (options: Close to Home / Nearby Tournaments / Local Strip; Frank to pick); "For the Parents" is final; "Dear Ref" (a Desk suggestion) folded into By the Book / dropped, pending Frank. Remaining open: ranking, board name, corrections, Ling credit. CONTENT-HIERARCHY, SECTIONS-MENU, PLAN.

## v3.27 — 2026-10-13
- **CONTENT-HIERARCHY review/cleanup** (Frank, call 2026-10-13 08:09 ET): renumbered 1–15 (no 9a/9b); source key added (efc.weekly email, FencingTracker, AskFRED, chat, web, X, Reddit) replacing stale "Results-app email"; house-rules line (invent nothing, no club Epee labels, results tone, bylines); added Overheard on Reddit row (provisional) and Go Cheer naming; Ratings earned "always in when earned"; Club events covers camps + one-line class notes; comic notes Ling; TV box = "Epee on Screen"; new sections "Standing elements" (THE WEAPON figure, Weekly Classes rule, photo desk, page placement) and "Planned one-off features" (referee piece → No. 4); killed list tidied; second Overheard counts as Desk fill in cut order; open questions for Frank listed at bottom.
- SECTIONS-MENU reconciled: header says CONTENT-HIERARCHY is canonical; cut items (weather, crossword, quiz, jokes) marked ❌; lead budget aligned to 150–180w; Dear Ref and Corrections flagged as open questions; new sections noted.

## v3.26 — 2026-10-13
- **New recurring section "For the Parents"** (working name; Frank, call 2026-10-13 08:07 ET): standing box for non-fencing parents, one practical item per issue (fencing term decoded, tournament tip, or what to expect at an event). Differs from Parent Q&A: Q&A answers real parent questions; this is a proactive topic. Start issue open; no content staged. CONTENT-HIERARCHY row 9b (position provisional, Frank sorts); PLAN §3.
- Renamed from "For the Grown-Ups" to **"For the Parents"** (Frank, call 2026-10-13 08:08 ET): "Grown-Ups" suggests parents of little kids; "For the Parents" is warmer and clearer. Nothing else changed.

## v3.25 — 2026-10-13
- **New recurring section "By the Book"** (Frank, call 2026-10-13 08:01 ET): short snippets from the USA Fencing rulebook and penalty guide, one rule or penalty per issue; random by default, or the relevant penalty when something specific happened that week. No content yet — awaiting Frank's material (rulebook / penalty-guide apps). Name clash with future club-site book content considered; Frank says fine. CONTENT-HIERARCHY row 9a; PLAN §3. Placeholder staged in `staging/weeks/next/` (No. 3): `chat-by-the-book-placeholder-2026-10-13`.

## v3.24 — 2026-10-13
- **FencingTracker added to recurring sources** (Frank, call 2026-10-13 07:58 ET): it catches results the NAC feed misses (Adela Sullivan's Artdu Open 2nd showed up only there) and Frank uses it. Club page https://fencingtracker.com/club/100261977/Elite%20FC/results. Cadence: daily quick look (weekday morning pass), Wednesday skim, Monday full sweep. Gentle use like AskFRED. SOURCES.md § FencingTracker + cadence table; STAGING.md § Ops cadence.
- Issue No. 2 approved (Frank 2026-10-13 07:57 ET); staging rolled forward (No. 3 = week of Oct 19).

## v3.23 — 2026-10-12
- **Results tone locked (Frank, chat 2026-10-12):** never print a weak finish/place; strong = podium/top 8, notable climb, personal best, unbeaten pool; others go on an "also fenced"/"also attended" line; when unsure, "also fenced". STYLE-GUIDE §0d, CONTENT-HIERARCHY results row. No. 2 results box no longer provisional.
- Medeo: Christina Jiang 5th printed as **Y12 Mixed** (Medeo combines men's+women's when one is small; AskFRED "Y12 Women's" is registration only).
- Roster: Rahi prints as **Shah-Mirani** (resolved, matches Ash).
- Staged Overheard on Reddit #2 candidate (r/Fencing Princess Bride duel thread), unvetted, with claim-check; draft `staging/weeks/next/drafts/overheard-princess-bride.md`.

## 2026-10-12 — Issue No. 2 budget (Monday full pass)
- Full SOURCES pass + second email pass; 8 new staging items (NAC results, Elite/Challenger explainer, Vet Worlds, NJSIAA dates, epee TV calendar, Ultimate Cup board, gear fill, NJFA lead); Clean marked 6 stale/merged items. Log: `staging/weeks/next/gather-log-2026-10-12.md`.
- Budget page: lineup `mode: "real"` swaps the PRACTICE tag for "Real budget · Submit goes to the Desk" and submits `practice: false` / `pageVersion: budget-v2`. Rehearsals keep `mode: practice` (default).

## 2026-10-12 — Issue No. 2 budget: Frank's chat answers (09:45 ET)

Recorded as "chat: Frank 2026-10-12". Not composed (Frank hasn't submitted).
- Vetted: NAC lead + results (FencingTracker kept as source), Ultimate Cup board, Medeo (Christina Jiang 5th),
  NJFA Sept. 29 late lines (Bradley Tsai confirmed; Brendan Mendez on FencingTracker club listing + Frank's belief, school never printed).
- Medeo: Bryce Cheng removed (did not fence; no reason printed). AskFRED lists Y12 Women's Epee, Frank said "Y12 mixed": row prints neutral "Y12" pending Frank.
- Roster: + Dieko Johnson, Lillian Liu, Bradley Tsai, Brendan Mendez; Ash resolved as Shah-Mirani (Rahi still unresolved).
- Winter Camp moved to staging/weeks/after-next (held for No. 3).
- Lineup: one club results box; weaker NAC finishes as "also fenced" (provisional, tone policy pending). Publish note "Tue or Wed, Frank deciding" (date stays Tue 10/13).
- practice.html: sidebar horizontal scrollbar fixed (jump-nav links' negative margin overflowed by 10px; nav now pads + overflow-x hidden); publish-day line shows the lineup's note.

## v3.22 — 2026-10-08 (X as a source)

Frank: test X (Twitter) as a source using the built-in read-only `x` tools, gently (about 25 calls used of a
40–60 budget; limits are 30/min and 1,000/day).

- **Works:** user lookup, user timelines, full-archive post search, post re-reads, mentions. **Doesn't:**
  `search_users` (403, app-only access); `search_news` is Grok trend summaries, noisy for "fencing".
- **`sources/x-accounts.md`** (new): vetted list with handle, display name, X user id, tier (A official /
  B media / C community), why, last active, vetted 2026-10-08. Plus rejected accounts (dormant, empty,
  fence companies, spam, can't-verify) and handles that don't exist. No minors' accounts, no private adults.
- **SOURCES.md § X (Twitter):** an X post is a lead, not a fact, unless it's a tier-A account on its own news
  (provenance still required). Opinions can run Overheard-style without usernames (except official orgs /
  public figures). Gentle-use budget: Wed skim ≈5–10 calls, Monday full pass ≈15–25. Old "Social verdict"
  X line marked superseded. Cadence table + Every-run checklist + STAGING.md self-gather updated.
- **Staged for Issue No. 2 (all unvetted, `source: "x"`, tag `x-lead`, provenance `x_post`):**
  `x-lead-nac-oct-results-watch`, `x-lead-veteran-worlds-tbilisi`, `x-lead-elsayed-world-no1-epee-feature`,
  `x-lead-passivity-p-black-explainer`, `x-lead-usafencing-nfl-radio-ad`. A corroborating @USAFencing post was
  added to `gather-college-path-shamel-epee` provenance (vetted status unchanged).

## v3.21 — 2026-10-07 (budget page v2)

Frank: the practice budget page was hasty and hard to read, even on desktop. Redesigned for how he
uses it — the box desktop browser through the computer tab, 1280×800, with some remote lag.

- **`budget-demo/practice.html` v2:** fixed left bar (issue, publish-day field, rough fit meter,
  Included / Need Vet / Questions counts that jump to the first match, section nav, Submit);
  sections in reading order (Lead & features · Club · Shorts & fill · Photos · Held, merged & next
  week); one card per slot with headline, one-line summary, words/rows + budget, status badges,
  **Questions for Frank** answer boxes, big Include toggle, note box, Vet, ↑/↓ reorder (replaces
  drag). Draft text (readable serif block, `[NEED]` highlighted) and provenance are collapsed and
  built only when opened. 16px body, ~68ch lines. No animations, transitions, shadows, blur, or
  smooth scroll; updates touch only the changed card and the counters.
- **Lineup schema 2** (`practice-lineup.json`): `issue`, `desk_summary`, `sections`, `slots` with
  `summary` / `questions`; staging items not in the file are auto-placed (not proposed). Issue No. 1's
  lineup and the v1 page moved to `budget-demo/archive/`. Lineup rewritten for Issue No. 2.
- **Server:** `GET /thumb/<file>?w=&bw=` (small cached JPEGs in gitignored `budget-demo/.thumbs/`),
  `/api/media` adds pixel sizes, `/api/lineup` alias, env overrides for testing on a throwaway copy
  (`GAZETTE_STAGING_WEEK`, `GAZETTE_SUBMISSIONS`, `GAZETTE_LINEUP`, `GAZETTE_PORT`). `/vet` and
  `/submit` unchanged; submit JSON keeps v1 keys and adds `answers`, `issue`, `pageVersion`.
- **`screenshot.py`:** viewport mode (`… <out> 1280 800`) shoots what Frank sees, per section.
- Docs: STAGING.md Budget step (Monday routine + schema), PLAN §10, README.

## v3.20 — 2026-10-07 (after Issue No. 1)

Issue No. 1 (Thursday Edition, Oct 8, 2026) approved by Frank in chat at 18:40 ET after proof v2;
Frank printed the PDF himself. Decisions from that first real run, locked:

- **Epee is assumed** (STYLE-GUIDE §0c; PLAN §1): no “Epee” / “(Epee)” labels in club context —
  box titles, table headings, our fencers’ event names, captions. Keep the word only for
  outside-world multi-weapon stories, proper names, and contrasts (rule explainers, HS primer).
  Frank will say if foil/sabre is ever added. Cleaned labels: `prototype/monday-v6.html`
  (“Events (Epee)” → “Events”), `issues/2026-10-14/issue.html` sample labels (HTML only; the
  locked `paper-v3.14.pdf` reference is unchanged), `budget-demo/index.html` (demo club results +
  Medeo row), `budget-demo/practice-lineup.json` (Medeo events, Morris Cup title).
- **Content-heavy cut order** (CONTENT-HIERARCHY; STYLE-GUIDE §11; SECTIONS-MENU; PLAN §3):
  standing/utility boxes give way to stories — drop the regular Weekly Classes table (changed or
  special class → one-line note), shrink tournament boards to nearest/most important events and
  Elite FC entries, trim other utility boxes, then cut stories. Page 1/2 placement stays flexible.
- **Budget slot note overrides `publishDate`** (STAGING Budget).
- **Desk fill** with Frank-vetted items when stories run short; Frank can veto at proof
  (CONTENT-HIERARCHY stretch; STYLE-GUIDE §11).
- **Late add past 2 pages → trim Desk-fill stories first**, never shrink type
  (CONTENT-HIERARCHY; STYLE-GUIDE §6).
- **Caption naming**: only Frank-confirmed people; no left/right order unless verifiable;
  others are “other medalists” or similar (STYLE-GUIDE §19, §7).
- **Chat spelling beats scrape**; scraped form → roster alias (STAGING Clean; roster/README).
- **FencingTracker / scraped registrations stage unvetted** until Frank confirms (STAGING Tips/mail).
- **Proof round**: v1 → Frank’s answers → v2 → approval → print; Frank prints the PDF himself;
  proof status lives in `issue.json` (+ `proofApproval` in `approvals.json`); approved PDFs frozen
  (STAGING Proof; PLAN §6).
- **PNG inspection before a proof is called done** — already in STYLE-GUIDE §7 (“Render… rasterize
  to PNG, and LOOK”); reaffirmed with an explicit “no proof-ready doorbell before PNGs are inspected”.
- **Staging roll-forward** after approval: `next/` → `staging/weeks/2026-10-08/`, `after-next/`
  → `next/` (THE WEAPON now in `next` for Issue No. 2, week of Oct 12), fresh `after-next/`.

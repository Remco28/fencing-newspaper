# Handoff: branch `polish-and-voice`

For the agent that reviews this branch, merges it into `main`, and composes No. 9 with it. Delete this file after the merge.

Frank approved both parts on 2026-11-28. Nothing here is pushed or merged yet.

## What the branch adds

| Part | Rule | Code |
|---|---|---|
| Writing habits so copy sounds like a person wrote it | `STYLE-GUIDE.md` §0e | `compose/voice_check.py` (warn-only), `compose/test_voice_check.py` |
| Polish layer for Template A, from No. 9 | `STYLE-GUIDE.md` §2a | last section of `compose/template-a.css`, `compose/fonts/`, `font_css()` in `compose/gazette.py` |
| A corrected gap reading for headlines | §2a, last bullets | `inkTop` in `compose/render.py` |

Also touched: `PLAN.md` §1b, `CHANGELOG.md` (v3.51), `VOCABULARY.md`, `compose/README.md`, `staging/weeks/next/COMPOSE.md` (steps 7 and 8).

Nothing under `issues/`, `site/` or `docs/` changed. Published Nos. 1–8 stay frozen.

## Look at it first

1. Open `prototype/polish-no8/compare.html`: No. 8 as published beside the same recipe composed on this branch.
2. `prototype/polish-no8/no8-polished.pdf` is the reference sample for the new look.
3. `git diff main...polish-and-voice --stat` shows the full change.

## Check it

```
python3 compose/test_voice_check.py     # expect: test_voice_check: ok
python3 compose/test_gazette.py         # expect: gazette: all checks passed
python3 compose/test_results_bar.py     # expect: test_results_bar: ok
python3 compose/voice_check.py issues/2026-11-24/issue.html    # expect 16 WATCH lines (No. 8 predates the rules)
```

Two tests fail the same way on `main`, so they are not caused by this branch:
- `compose/test_art.py` stops at an assertion near line 356 (frozen-path message).
- `compose/test_spacing.py` needs `numpy`, which the machine this was written on did not have.

To re-render the sample (writes outside the frozen issue folder):

```
mkdir -p /tmp/gz-polish/issues/t && cp masthead001.png /tmp/gz-polish/ && ln -sfn "$PWD/issues/2026-11-24/media" /tmp/gz-polish/issues/t/media
python3 issues/2026-11-24/recipe/compose.py x --out=/tmp/gz-polish/issues/t/issue.html
python3 compose/render.py /tmp/gz-polish/issues/t/issue.html /tmp/gz-polish/issues/t/out.pdf --report=/tmp/gz-polish/issues/t/fit.json
```

It should write a two-page PDF with no FLAG. `pdffonts` on the result should list only Liberation Serif, Playfair Display, Playfair Display SC, Libre Franklin and Libre Caslon Text.

**Not done:** the eye check with its vision critique (`compose/eyecheck.py`) was not run on the sample. Run it on the first real proof as usual.

## Merge

`git checkout main && git merge --no-ff polish-and-voice`. The branch was cut from `ac2905b`; if `main` has moved (daily passes touch `staging/`), the likely conflict is `staging/weeks/next/COMPOSE.md`. Keep both sides.

## Using it for No. 9 and after

- **Nothing extra in a recipe.** Compose and render exactly as in `compose/README.md`. The fonts and the polish layer arrive through the shared stylesheet.
- **Draft with §0e in mind**, then read the `voice WATCH:` lines the compose prints. Fix the real ones. They never block a proof, and Frank can overrule any of them.
- **The check compares against the previous issue's `issue.html`** (the newest dated folder under `issues/` before this one). An unchanged standing table is fine; a paragraph or headline carried over word for word gets a WATCH line.
- **The drop cap is automatic** on the first paragraph of a `.slot-a` or `.lead` piece that opens a two-column cell. Do not open that paragraph with a quotation mark, a numeral or a bold run-in.
- **Never type a diamond into copy.** The stylesheet draws the end marks and the dateline diamonds.
- **No per-issue font or rule overrides** in `extra_css`. If the look needs to change, change the polish section and tell Frank.
- **Fonts live in `compose/fonts/`.** To add a face or weight: add the `.woff2`, add a row to `FONT_FACES` in `compose/gazette.py`, note the licence in `compose/fonts/README.md`.

## Known side effects

- Each `issue.html` grows by about 550 KB (the embedded fonts).
- Text copied out of the PDF reads "E very" and "T he" where a drop cap sits, because the big letter is a separate box. If any script compares PDF text to source copy, expect that at two places per issue.
- `pdffonts` shows the sans as "LibreFranklin-Thin" and the headline face as "PlayfairDisplay-Regular". Those are leftover names from cutting the fixed weights out of variable fonts; the weights on the page are correct.
- Fit: the body face has the same widths as before, and the sample of No. 8 fits with every length choice unchanged. Headlines are slightly wider than Arial bold, so a headline that sat exactly on one line may wrap. The fill instrument will show it.

## Dropping it

Deleting the section marked "Polish layer" at the end of `compose/template-a.css` returns the Nov. 24 look. One touch (say, the end marks) is a few lines in that section. The voice check is one block in `write_issue()` in `compose/gazette.py`.

## Not part of this branch

`review-loop/` (the review that led here, with a 51 MB folder of real newsletters) is untracked and stays out of git. `review-loop/report.html` is the readable summary. The six decisions listed there are Frank's; he has chosen to keep the corner line and the footer as they are.

# Eye check: PASS

PDF `issues/2026-12-01/en-garde-gazette-no-9-2026-12-01.pdf` (sha256 1d31425fb6ec), checked 2026-12-01T16:25:26-05:00.

## Vision critique (claude-sonnet-5-5): PASS

The layout is clean. The lead photo is strong, the gaps are even, and no holes or widows meet the major threshold. The remaining issues are minor column-bottom alignment and table wrapping polish.

- blank_space: pass - The one flagged hole is on page 1, under the lead photo's credit line and above the Nearby Tournaments box (about 3.4 x 0.48 in, 1.61 sq in). By eye it reads as a normal gap under a caption, and the left column simply ends about 0.2 in higher than the sidebar. The footer bands (0.36 in and 0.41 in) are in line with the approved reference. The page 2 blanks are ragged-right white space inside the table and story text, not holes.
- even_gaps: pass - The measured inter-block gaps are 7.0 to 7.9 pt on both pages, which looks consistent. Nothing touches. The page 2 columns end close to the Deadlines box, but they don't touch it.
- no_widows: pass - No stranded words at column tops and no one-line paragraphs. The cells that wrap, such as 'Y12 Women' in Club Results and the names in On the Road, wrap to at most 2 lines. That is not a tall sliver, and the approved reference does the same.
- photo_sizing: pass - The page 1 lead photo is large and clearly the lead. The page 2 group photo is wide and strong. The cropped portrait is smaller but sized fine for a secondary photo. There is no lettered cartoon art.
- focal_point: pass - On page 1 the 'Mila Siu Wins Youth 12 Bronze at Cobra' headline and its large photo form one clear focal point.
- alignment: pass - The page 1 left column ends about 0.2 in above the sidebar boxes, and on page 2 the two column rules end at slightly different heights. Both are visible but small. Box rules and borders are consistent.
- [minor] p1 Lead story column bottom (under photo credit) vs. sidebar bottom: The lead column ends about 0.2 in higher than the sidebar and the vertical rule. This leaves a 1.6 sq in pale band above the Nearby Tournaments box. -> Scale the lead photo up slightly (about 4%), or add about 10 words to the lead story, so the column bottoms line up.
- [minor] p1 On the Road box, 'DECEMBER SJCC' header line: The date 'Dec. 4–6' wraps alone onto a second line. -> Shorten the venue text (for example 'Milwaukee · Dec. 4–6') so it fits on one line.
- [minor] p2 Club Results table, Event column: 'Y12 Women' and 'Y14 Women' wrap to two lines in most rows, which makes the table taller than it needs to be. -> Widen the Event column or abbreviate the labels to 'Y12 W'.
- [minor] p2 Bottom of the two middle columns and the left column, above Deadlines: The column rules end at slightly different heights (about 1755 px vs 1795 px). -> Trim or add about 10 words to 'Winter Camp Starts Dec. 27' or 'Where the Strip Ends' so the columns end together.
- [minor] p2 Deadlines box: The date column is right-aligned with the 'DATE' header offset and sits tight against the 'WHAT'S DUE' text. -> Left-align the dates and add padding to the column.

## Pixel blank map

- Page 1: 3.36x0.48in @(2.14,7.82)
- Page 2: 1.14x0.6in @(1.74,7.1); 1.46x0.42in @(6.54,7.52)

Send only after `python3 compose/eyecheck.py --verify <pdf>` passes and Clark has looked at the previews.

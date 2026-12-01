# Eye check: PASS

PDF `issues/2026-12-01/en-garde-gazette-no-9-2026-12-01.pdf` (sha256 922f5acd02a2), checked 2026-12-01T00:04:58-05:00.

## Vision critique (claude-sonnet-5-5): PASS

Both pages are clean: the lead and its photo are strong, gaps are uniform, and there are no holes, widows or slivers. Only minor polish items remain.

- blank_space: pass - The only flagged hole is on page 1, under the lead photo caption and above the Nearby Tournaments box. It measures 1.61 sq in, but that figure includes the ragged caption line. By eye the gap is about 0.3in, with no visible hole. The page 2 blanks (0.68 and 0.61 sq in) are ragged-right space beside the 'Two More Sign Up' headline and after 'nothing (t.36).'. The footer bands are 0.36in and 0.41in, both within the approved reference's ~0.4in.
- even_gaps: pass - Measured inter-block gaps are 7.0 to 7.9pt on both pages, which look uniform. Nothing touches. The gaps above the bottom boxes and above the footer look consistent.
- no_widows: pass - No stranded top-of-column lines. The 'Dec. 4–6' wrap in On the Road and the two-line 'Y12 Women' cells in Club Results are short but not slivers. Short last lines at paragraph ends are minor.
- photo_sizing: pass - The page 1 lead photo is large and reads as the lead. The page 2 group photo is large. The Christina Jiang portrait is a moderate size and clearly readable. No lettered cartoons are present.
- focal_point: pass - Page 1 has a clear focal point: the large headline plus the wide medal-stand photo.
- alignment: pass - Column bottoms are close. On page 1 the right sidebar ends about 0.2in lower than the left caption. On page 2 the Christina photo column ends about 0.15in above the text column beside it. Both are within what the approved reference shows.
- [minor] p1 Bottom of left column, under the lead photo caption: The caption block ends about 0.2in higher than the right sidebar and the vertical rule, which leaves a small ragged gap above the Nearby Tournaments box. -> Scale the lead photo up about 3% or add a short caption line so the left column bottom matches the sidebar.
- [minor] p1 On the Road header, 'DECEMBER SJCC · Milwaukee, Wis. · Dec. 4–6': The date wraps onto its own short second line. -> Shorten the venue line or drop 'Wis.' so it fits on one line.
- [minor] p2 Club Results table, event column: 'Y12 Women' and 'Y14 Women' wrap to two lines in most rows, which makes the table taller than it needs to be. -> Widen the event column or use 'Y12 W' abbreviations.
- [minor] p2 Winter Camp story, last line 'possible. ◆': A one-word last line ends the paragraph. -> Trim about 3 words from the Winter Camp story.
- [minor] p2 Christina Jiang photo column vs 'Where the Strip Ends' column: The photo caption ends slightly above the neighbouring text column bottom. -> Scale the portrait up slightly so its caption ends level with the text.
- [minor] p2 Deadlines box: The right-aligned date column leaves odd indents before the 'What's due' text. -> Left-align the dates, or set them in a consistent narrow column.

## Pixel blank map

- Page 1: 3.36x0.48in @(2.14,7.82)
- Page 2: 1.14x0.6in @(1.74,7.1); 1.46x0.42in @(6.54,7.52)

Send only after `python3 compose/eyecheck.py --verify <pdf>` passes and Clark has looked at the previews.

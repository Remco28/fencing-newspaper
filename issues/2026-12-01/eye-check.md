# Eye check: FAIL

PDF `issues/2026-12-01/en-garde-gazette-no-9-2026-12-01.pdf` (sha256 66ad6b459e77), checked 2026-11-30T23:39:43-05:00.

## Why not PASS

- page 2: blank 2.42x4.3in (10.41 sq in) right, 5.0-9.3in from the top
- vision critique: FAIL - Page 1 is clean and has a clear focal point, but page 2 fails on a roughly 10 sq in hole beside the small cropped photo and on the 0.08in footer crowding under the Deadlines box. Adding about 235 words beside the photo and trimming one line above the Deadlines box would clear both majors; the minor items can be polished later. | major p2: A large visible hole sits beside a small secondary photo, making the lower half of page 2 look unfinished. The blank is far over the 1.5 sq in limit. | major p2: The footer gap is 0.08in (measured), so the box's heavy bottom rule nearly touches the footer. The approved reference keeps about 0.4in here.

## Length targets (editor's call; vetted copy only)

- Page 2: add ~235 words (2.42x4.3in right, 5.0-9.3in from the top)

## Vision critique (claude-haiku-5-5): FAIL

Page 1 is clean and has a clear focal point, but page 2 fails on a roughly 10 sq in hole beside the small cropped photo and on the 0.08in footer crowding under the Deadlines box. Adding about 235 words beside the photo and trimming one line above the Deadlines box would clear both majors; the minor items can be polished later.

- blank_space: FAIL - Page 2 has a visible hole of about 10.4 sq in (2.42 x 4.3 in, x 5.58in, y 4.98in) to the right of the cropped Christina Jiang photo, far over the 1.5 sq in limit. The other measured blank (1.14 x 0.6 in, 0.68 sq in, under Club Results) is ordinary block spacing and is within limits. Page 1 has only the 0.48in band above the footer, which is within the 0.5in allowance.
- even_gaps: FAIL - Inter-block gaps are 7.0-7.9pt on both pages, which is visually even and passes. The page 2 footer gap is 0.08in, so the Deadlines box rule sits almost on the footer line, versus about 0.24in on page 1 and about 0.4in in the reference. That reads as blocks touching, so it fails.
- no_widows: pass - No one-word or stranded last lines at the top of a column or box. Table cells wrap to two lines but none form a sliver. The 'Youth 10 Men / Bryce Cheng, Rahi / Shah-Mirani' split is a name break, not a widow.
- photo_sizing: pass - Page 1 lead photo dominates the left column and reads clearly as the lead. Page 2 has a large top photo and a secondary cropped photo that is small but readable. Lettered content is not an issue here. The small second photo is the source of the hole, not a sizing error in its own right.
- focal_point: pass - Page 1 has one clear focal point: the 'Mila Siu Wins Youth 12 Bronze' headline with the large group photo beneath it.
- alignment: pass - The page 1 column rule, the left column bottom and the right column bottom (EPEE box) line up within a few points, and the full-width Nearby box and footer align to the margins. On page 2 the left column bottom runs slightly below the right column's photo credit. That is minor, not a failure.
- [major] p2 Right side of page 2, x 5.58-8.0in, y 4.98-9.28in: the empty area beside the cropped Christina Jiang photo (about 10.4 sq in).: A large visible hole sits beside a small secondary photo, making the lower half of page 2 look unfinished. The blank is far over the 1.5 sq in limit. -> Content fix: add about 235 words (the length target) to a story set in that 2.42 x 4.3in slot, for example a short 'Mila Siu / Stella Kuo' sidebar or an extended 'Fifteen From the Club' item that runs beside the photo. Alternatively, reflow so the cropped photo sits at the right edge and a 235-word text block fills the left of it.
- [major] p2 Deadlines box, bottom edge at about 9.3in, against the footer rule and footer line.: The footer gap is 0.08in (measured), so the box's heavy bottom rule nearly touches the footer. The approved reference keeps about 0.4in here. -> Trim about one line from the page 2 content above the Deadlines box, or cut the 'Fee deadlines are 11:59 p.m. Pacific.' line into the box heading, to restore at least 0.25-0.3in above the footer. Trimming about 25 words from 'Two More Sign Up' would also do it.
- [minor] p2 Club Results box: the 'Y12 Women', 'Y14 Women' and 'Penny Young' event cells.: Every event cell wraps to two lines, which makes the table tall and loose. -> Widen the EVENT column or shorten the labels to 'Y12 W' so each row fits on one line.
- [minor] p1 Club Events headline line in the right column: 'Z1 TOURNAMENT OF CHAMPIONS · Newtown, Conn.' in the right-hand Nearby box.: The dateline wraps, so 'Conn. · Dec. 13' falls on its own line. -> Shorten to 'Newtown, CT · Dec. 13' or drop the city line to fit one line.

## Pixel blank map

- Page 1: 2.7x0.48in @(2.8,7.82)
- Page 2: 2.42x4.3in @(5.58,4.98); 1.14x0.6in @(1.74,7.24)

Send only after `python3 compose/eyecheck.py --verify <pdf>` passes and Clark has looked at the previews.

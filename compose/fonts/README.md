# Fonts that travel with the paper

`gazette.font_css()` embeds these files in every `issue.html`, so a proof looks the same on any machine.

| Family in the CSS | Files | Typeface | Licence |
|---|---|---|---|
| Gazette Serif (body) | `serif-*.woff2` | Liberation Serif 2 (same widths as Times New Roman) | SIL OFL 1.1 |
| Gazette Head (headlines, dek, drop cap) | `playfair-700`, `-900`, `-500i` | Playfair Display | SIL OFL 1.1 |
| Gazette Sans (labels, tables, captions, footer) | `franklin-*.woff2` | Libre Franklin | SIL OFL 1.1 |
| Playfair Display SC (edition line) | `playfair-sc-700.woff2` | Playfair Display SC | SIL OFL 1.1 |
| Libre Caslon Text (ears, dateline meta) | `caslon-*.woff2` | Libre Caslon Text | SIL OFL 1.1 |

The files are subsets (Latin, punctuation, soft hyphen) made with `fonttools` from the Google Fonts
repository and the system Liberation fonts. `OFL-playfair.txt` is the licence text; each family uses the same licence.

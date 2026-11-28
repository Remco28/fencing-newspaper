#!/usr/bin/env python3
"""Voice-check unit tests (no Chrome): python3 compose/test_voice_check.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import voice_check as v

def doc(body): return f"<html><head><style>p{{}}</style></head><body>{body}</body></html>"
def has(warns, text): return any(text in w for w in warns)

clean = doc('<h2 class="head">Club Closed Wednesday</h2><p>Elite FC will be closed Wednesday, Nov. 25.</p>'
            '<table><tr><td>15th of 136</td></tr></table><p class="caption">Nico finished 15th of 136.</p>')
assert v.check(clean) == [], v.check(clean)

loud = doc('<h2 class="head">Nico Ng 15th of 136</h2><p>Nico finished 15th of 136.</p>'
           '<p class="caption">Nico, 15th of 136.</p><p>Every so often it lands next door, not far, not late, not small.</p>')
w = v.check(loud)
assert has(w, '"15th of 136" is printed 3 times')
assert has(w, '"every so often"')
assert not has(w, '"next door"')            # one is allowed
assert has(w, '"X, not Y" contrast x3')

# Table cells, box notes and credits are not running text.
furniture = doc('<table><tr><td>official — official — official</td></tr></table>'
                '<p class="boxnote">official official official</p><p class="credit">Photo — Club</p>')
assert v.check(furniture) == []

old = doc('<h2 class="head">Holiday Party: Friday, Dec. 11</h2>'
          '<p>Please mark the date; the club hopes you can join the party on Friday night this year.</p>')
new = doc('<h2 class="head">Holiday Party: Friday, Dec. 11</h2>'
          '<p>Please mark the date; the club hopes you can join the party on Friday night this year. Bring a dish.</p>')
w = v.check(new, old)
assert has(w, "carried over word for word") and has(w, "headline reused")
assert not has(v.check(new), "carried over")

# Soft hyphens and non-breaking hyphens from the composer do not hide a phrase.
assert has(v.check(doc("<p>Every so of­ten a tour­na­ment comes.</p>")), "every so often")
assert v.sentences("It is Nov. 22 in N.J. today. Next one.") == ["It is Nov. 22 in N.J. today.", "Next one."]
print("test_voice_check: ok")

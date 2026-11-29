#!/usr/bin/env python3
"""Voice check (STYLE-GUIDE §0e): things that make the paper sound machine-made.

Warn-only. Nothing here fails a compose, and every warning can be overruled by Frank or by
Clark's own judgment; the point is that the writer sees the count before the proof goes out.

    python3 compose/voice_check.py issues/<date>/issue.html [previous issue.html]

What it counts, all from the printed words:
  - the same "Nth of M" result printed more than twice outside the results table
  - sentences carried over word for word from the previous issue
  - stock phrases on the watch list
  - "X, not Y" contrasts, em dashes and question openers past a small allowance
"""
import html as _html
import re
import sys
from pathlib import Path

# Phrases that readers of Nos. 7 and 8 picked out as boilerplate. Short on purpose:
# add a phrase only after it has actually shown up in a proof. (phrase, allowed per issue)
WATCH = (
    ("and why it matters", 0),
    ("mark your calendars", 0),
    ("celebrate everything", 0),
    ("every so often", 0),
    ("next door", 1),
    ("not simply", 0),
    ("details are on", 0),
    ("official", 2),
)
MAX_SAME_PLACE = 2      # one result: the box plus one more telling is plenty
MAX_NOT_CONTRASTS = 2   # "..., not ..." in running text
MAX_EM_DASHES = 4       # in running text; furniture (dateline, footer, box titles) is not counted
MAX_QUESTION_OPENERS = 1
MIN_REPEAT_WORDS = 10   # a carried-over sentence shorter than this is not worth a warning


def _strip(markup):
    t = re.sub(r"<[^>]+>", " ", markup)
    t = _html.unescape(t).replace("­", "").replace("‑", "-").replace(" ", " ")
    return re.sub(r"\s+", " ", t).strip()


def body(doc):
    """<body> markup without the style block."""
    doc = re.sub(r"<style>.*?</style>", "", doc, flags=re.S)
    m = re.search(r"<body>(.*)</body>", doc, flags=re.S)
    return m.group(1) if m else doc


def prose_blocks(doc):
    """Running text only: story paragraphs and captions. No tables, box notes or furniture."""
    b = re.sub(r"<table.*?</table>", " ", body(doc), flags=re.S)
    out = []
    for m in re.finditer(r"<p(?P<attrs>[^>]*)>(?P<text>.*?)</p>", b, flags=re.S):
        if re.search(r'class="[^"]*(boxnote|credit)', m.group("attrs")):
            continue
        out.append(_strip(m.group("text")))
    return out


def headlines(doc):
    return [_strip(m.group(1)) for m in re.finditer(r"<h[12][^>]*>(.*?)</h[12]>", body(doc), flags=re.S)]


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z“\"])", text)
    # "Nov. 22" and "N.J. high" are not sentence ends: glue a piece back if the last word was an abbreviation.
    out = []
    for p in parts:
        if out and re.search(r"\b(Nov|Dec|Jan|Feb|Mar|Apr|Aug|Sept|Oct|Sat|Sun|Mon|Tue|Wed|Thu|Fri|No|N\.J|N\.Y|Wis|St)\.$", out[-1]):
            out[-1] += " " + p
        else:
            out.append(p)
    return [s.strip() for s in out if s.strip()]


def check(doc, previous=None):
    """Return a list of plain-words warnings for this issue's markup."""
    warns = []
    prose = prose_blocks(doc)
    heads = headlines(doc)
    running = " ".join(prose)
    everything = " ".join(prose + heads)

    places = {}
    for m in re.finditer(r"\b(\d+(?:st|nd|rd|th)) of (\d+)\b", everything):
        places[m.group(0)] = places.get(m.group(0), 0) + 1
    for place, n in sorted(places.items()):
        if n > MAX_SAME_PLACE:
            warns.append(f'"{place}" is printed {n} times outside the results box (headline, story, caption). '
                         f"Say it once, twice at most.")

    low = everything.lower()
    for phrase, allowed in WATCH:
        n = len(re.findall(r"\b" + re.escape(phrase) + r"\b", low))
        if n > allowed:
            extra = "" if allowed == 0 else f" (allowance {allowed})"
            warns.append(f'stock phrase "{phrase}" x{n}{extra}. Say the plain thing instead.')

    n = len(re.findall(r",\s+not\s+\w+", running))
    if n > MAX_NOT_CONTRASTS:
        warns.append(f'"X, not Y" contrast x{n} (allowance {MAX_NOT_CONTRASTS}). State what is true; skip what is not.')

    n = running.count("—")
    if n > MAX_EM_DASHES:
        warns.append(f"em dashes in running text x{n} (allowance {MAX_EM_DASHES}). Use commas, or two sentences.")

    n = sum(1 for p in prose if re.match(r"[^.!?]{0,40}\?", p))
    if n > MAX_QUESTION_OPENERS:
        warns.append(f"{n} paragraphs open with a question (allowance {MAX_QUESTION_OPENERS}).")

    if previous:
        old = {s for p in prose_blocks(previous) for s in sentences(p)}
        old |= set(headlines(previous))
        for s in [s for p in prose for s in sentences(p)] + heads:
            if s in old and len(s.split()) >= MIN_REPEAT_WORDS:
                warns.append(f'carried over word for word from the last issue: "{s[:90]}{"…" if len(s) > 90 else ""}" '
                             f"Rewrite it around what changed this week.")
        for h in heads:
            if h in old and len(h.split()) < MIN_REPEAT_WORDS:
                warns.append(f'headline reused from the last issue: "{h}".')
    return warns


def previous_issue_html(issue_dir):
    """The issue.html of the published issue just before this folder's date, or None."""
    issue_dir = Path(issue_dir)
    earlier = sorted(d for d in issue_dir.parent.iterdir()
                     if d.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name) and d.name < issue_dir.name
                     and (d / "issue.html").is_file())
    return (earlier[-1] / "issue.html") if earlier else None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cur = Path(sys.argv[1])
    prev = Path(sys.argv[2]) if len(sys.argv) > 2 else previous_issue_html(cur.parent)
    found = check(cur.read_text(encoding="utf-8"), prev.read_text(encoding="utf-8") if prev else None)
    print(f"voice check: {cur}" + (f" against {prev}" if prev else " (no earlier issue found)"))
    for w in found:
        print("  WATCH: " + w)
    print(f"{len(found)} thing(s) to look at. None of these blocks a proof." if found else "nothing to look at.")

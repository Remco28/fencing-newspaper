#!/usr/bin/env python3
"""Issue No. 9 recipe — Tuesday, December 1, 2026.

Matches Frank's Manual budget submission (2026-11-30 11:08 PM ET, budget v3,
data 8c9399864051) by hand. Compose does not pack from manualLayout.
Page/column map is honored; box sizes are tweaked so the issue fits.
"""
import sys
from pathlib import Path


def _repo():
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "compose" / "gazette.py").is_file():
            return parent
    raise SystemExit("compose/gazette.py not found above " + str(here))


REPO = _repo()
sys.path.insert(0, str(REPO / "compose"))
from gazette import *  # noqa: E402

ISSUE = "issues/2026-12-01"
LINEUP = "budget-demo/archive/practice-lineup-issue9-2026-12-01.json"
WEEK = "staging/weeks/2026-12-01"

items = {i["id"]: i for i in load(WEEK + "/items.json")["items"]}
PHOTO_CREDIT = "Photo: Elite Fencers Club"
PHOTO_CREDIT_CROPPED = "Photo: Elite Fencers Club (cropped)"

# ---------------------------------------------------------------------------
# Copy. Every variant is from vetted sources only.
# ---------------------------------------------------------------------------

LEAD = {
    "short": (
        "Mila Siu came home from Thanksgiving weekend with a medal. She won bronze "
        "in Youth 12 Women at the Cobra Challenge in Secaucus on Saturday, Nov. 28, "
        "in a field of 102. It was her second medal in a month, after her Youth 14 "
        "bronze at the Kiefer Meinhardt Cup in Virginia on Nov. 14. On Sunday she "
        "fenced Youth 14 Women at Cobra too and finished 14th of 129.\n\n"
        "She had company near the top. Fifteen Elite FC fencers competed at the "
        "Meadowlands Expo Center over three days. Christina Jiang and Penny Young "
        "both made the top 32 in Mila's Youth 12 field, and Stella Kuo finished "
        "three places behind her in Youth 14. On Friday, Joshua Jeong placed 10th "
        "of 43 in Youth 10 Men."
    ),
    "standard": items["desk-lead-cobra-siu-bronze-2026-11-30"]["body"],
}

# Frank (t247u): the group photo is after pools, waiting for DE; replace the
# cringey last line of the v3 draft.
SPIRIT = {
    "short": (
        "Fifteen Elite FC fencers made the short trip to Secaucus for the Cobra "
        "Challenge over Thanksgiving weekend, Nov. 27–29. A photograph from Friday "
        "shows a group of them on the strip in kit, after the pools, waiting for "
        "direct elimination. Mila's Youth 12 bronze led the way, and four more club "
        "fencers reached the top 32."
    ),
    "standard": (
        "Fifteen Elite FC fencers made the short trip to the Meadowlands Expo Center "
        "in Secaucus for the Cobra Challenge over Thanksgiving weekend, Nov. 27–29. "
        "That is a lot of club on the strips of a national youth event, from Youth 10 "
        "through Cadet, Friday through Sunday. They were there for their own bouts, "
        "and they were there for each other.\n\n"
        "A photograph from Friday shows a group of them standing on the strip in kit. "
        "The pools were finished and direct elimination had not yet begun. At a Super "
        "Youth Circuit event, every fencer advances from the pools, so the group was "
        "still together, waiting for the next round.\n\n"
        "Mila's Youth 12 bronze led the way. Stella Kuo, Christina Jiang, Penny Young "
        "and Joshua Jeong also reached the top 32."
    ),
}

# Ran in Nos. 7 and 8: new headline, shorter, ten days out (STYLE-GUIDE §0e #2, #6).
PARTY = {
    "short": (
        "The club's holiday party is Friday, Dec. 11. The club is putting out "
        "food and drinks, and everyone is invited."
    ),
    "standard": (
        "The club's holiday party is Friday, Dec. 11, ten days from this issue. "
        "The club is putting out food and drinks, and everyone is invited."
    ),
}

MARCH = {
    "short": (
        "Two more Elite FC fencers have signed up for the March NAC in Atlantic "
        "City, March 5–8: Remy Ng, in Youth 14 Men and Youth 12 Men, and Ash "
        "Shah-Mirani, in Youth 14 Men. The club now has nine entries from six "
        "fencers, all approved."
    ),
    "standard": (
        "Two more Elite FC fencers have signed up for the March NAC in Atlantic "
        "City, March 5–8: Remy Ng, in Youth 14 Men and Youth 12 Men, and Ash "
        "Shah-Mirani, in Youth 14 Men. The club now has nine entries from six "
        "fencers, all approved.\n\n"
        "Also entered are Noah Gore, Youth 14 Men and Division II Men; Caden Wu, "
        "Division II Men; Christina Jiang, Youth 12 Women; and Mila Siu, Youth 12 "
        "Women and Youth 14 Women."
    ),
}

# Frank t248u: bring this into No. 9 to fill the page-2 hole beside Christina.
# t.19 softened at compose per the staged fact note.
BOOK = {
    "short": (
        "Back off the end of the strip with both feet and the touch goes to your "
        "opponent (t.34). Step off the side with one or both feet and the referee "
        "calls Halt; you then give up one meter from where you left (t.33, t.35). "
        "If that meter puts both feet past the end line, it counts as a touch against "
        "you. Getting bumped off by accident costs nothing (t.36)."
    ),
    "standard": (
        "Back off the end of the strip with both feet and the touch goes to your "
        "opponent (t.34). The last two meters before each end line are marked, often "
        "in a different color, so fencers can see it coming (t.19). Step off the side "
        "with one or both feet and the referee calls \"Halt\"; you then give up one "
        "meter from where you left (t.33, t.35). If that meter puts both feet past "
        "the end line, it counts as a touch against you. In epee, if one fencer goes "
        "off the side with both feet, only a touch by the fencer still on the strip "
        "can count, even on a double. Leaving the side on purpose to dodge a touch is "
        "a yellow card the first time (t.35.3). Getting bumped off by accident costs "
        "nothing (t.36)."
    ),
}

# Quick mention, used only if the By the Book column still runs short (Frank t248u).
# Facts from chat-winter-camp-reminder (vetted): starts Dec. 27; reach out soon.
CAMP = {
    "short": (
        "Elite FC Winter Camp starts Sunday, Dec. 27. Members who are going should "
        "reach out to the club as soon as possible."
    ),
    "standard": (
        "Elite FC Winter Camp starts Sunday, Dec. 27, and runs through Thursday, "
        "Dec. 31, from 9:30 a.m. to 2 p.m. Members who are going should reach out "
        "to the club as soon as possible."
    ),
}

# Club Results, grouped by day so the table does not re-open the same date.
# Places and field sizes from fencingapi-cobra-results-2026-11-29 (Frank vetted).
CLUB_ROWS = [
    ["Joshua Jeong", "Cobra Challenge SYC, Y10 Men (Nov. 27)", "10th of 43"],
    ["Mila Siu", "Cobra Challenge SYC, Y12 Women (Nov. 28)", "3rd of 102"],
    ["Christina Jiang", "Cobra Challenge SYC, Y12 Women (Nov. 28)", "23rd of 102"],
    ["Penny Young", "Cobra Challenge SYC, Y12 Women (Nov. 28)", "26th of 102"],
    ["Mila Siu", "Cobra Challenge SYC, Y14 Women (Nov. 29)", "14th of 129"],
    ["Stella Kuo", "Cobra Challenge SYC, Y14 Women (Nov. 29)", "17th of 129"],
]

# Nearby: Z1, Newtown, Dec. 12–13 (Frank vetted the board, including all listed names).
Z1 = items["ft-efc-nearby-z1-2026-11-30"]
_z1_days = []
for day, event, names in Z1["rows"]:
    cell_event, cell_names = ty(event), ty(names)
    if _z1_days and _z1_days[-1][0] == day:
        _z1_days[-1][1].append([cell_event, cell_names])
    else:
        _z1_days.append([day, [[cell_event, cell_names]]])
z1_days = [(ty(day), rows) for day, rows in _z1_days]
z1_sat = tourney(
    "Z1",
    "Newtown, Conn.",
    "Dec.&nbsp;12",
    ["Event", "Elite FC"],
    ["1.15in", None],
    [z1_days[0]],
    layout="rows",
)
z1_sun = tourney(
    "Z1",
    "Newtown, Conn.",
    "Dec.&nbsp;13",
    ["Event", "Elite FC"],
    ["1.15in", None],
    [z1_days[1]],
    layout="rows",
)
z1_note = ty(
    "NYA Sports & Fitness. Seven fencers, 11 approved entries, as of Nov. 30. "
    "Late (triple) fees close Dec. 10, 11:59 p.m. Pacific."
)

# On the Road: December SJCC. Frank included the board, keeping Anayaa Sheth's new Junior Women row.
ROAD = items["ft-efc-on-the-road-dec-sjcc-2026-11-23"]
_road_days = []
for day, event, names in ROAD["rows"]:
    cell_event, cell_names = ty(event), ty(names)
    if _road_days and _road_days[-1][0] == day:
        _road_days[-1][1].append([cell_event, cell_names])
    else:
        _road_days.append([day, [[cell_event, cell_names]]])
road_days = [(ty(day), rows) for day, rows in _road_days]
road_block = tourney(
    "December SJCC",
    "Milwaukee, Wis.",
    "Dec.&nbsp;4–6",
    ["Event", "Elite FC"],
    ["1.05in", None],
    road_days,
    layout="rows",
)
road_note = ty(
    "Baird Center. Three Elite FC fencers, six approved entries, as of Nov. 30."
)

# Deadlines. Fairfax regular fees ended Nov. 30 and were dropped.
dead_rows = [
    [ty("Dec. 10"), ty("Z1 Tournament of Champions: late registration closes")],
    [ty("Jan. 6"), ty("March NAC: last day of regular fees; late fees triple")],
    [ty("Jan. 7"), ty("Junior Olympics: late registration ends")],
    [ty("Jan. 8"), ty("N.J. high school: independent fencers' entries close")],
]
dead_table = table(["Date", "What's due"], dead_rows, ["0.72in", None], numcol=0)
dead_note = None

# Epee on Screen. Frank: print a one-line correction for Tashkent (was Vancouver in Nos. 4 and 6).
# Stream badge moves into the event cell so the wide box stays two columns.
TV = items["desk-epee-on-screen-2026-10-18"]
tv_rows = []
for dates, event, watch in TV["rows"]:
    suffix = " — FencingTV" if watch == "FencingTV" else ""
    tv_rows.append([ty(dates), ty(event + suffix)])
tv_table = table(["Dates", "Event"], tv_rows, ["0.85in", None], numcol=0)
tv_note = ty(
    "From the FIE calendar; no start times or prices listed. A correction: Nos. 4 "
    "and 6 listed the Dec. 3–6 World Cup in Vancouver; the FIE calendar now has it "
    "in Tashkent."
)

ARRANGEMENTS = {
    "manual": {"map": "frank-2026-11-30"},
}
DEFAULT_ARRANGEMENT = "manual"


def build(arrangement=DEFAULT_ARRANGEMENT, picks=None):
    """Return the issue HTML for one arrangement and one set of length picks."""
    if arrangement not in ARRANGEMENTS:
        raise SystemExit(f"unknown arrangement {arrangement!r}")
    picks = lengths_for(ISSUE) if picks is None else picks
    assets = load_art_manifest(ISSUE + "/recipe/art.json")
    by_id = {a["id"]: a for a in assets}
    photo_mila = by_id["mila-siu-cobra-y12-podium"]
    photo_group = by_id["efc-cobra-syc-group"]
    photo_christina = by_id["christina-jiang-cobra-backdrop"]
    for a in (photo_mila, photo_group, photo_christina):
        if a.get("caption"):
            a["caption"] = ty(a["caption"])

    lead = piece(
        "Mila Siu Wins Youth 12 Bronze at Cobra",
        paras(copy_length("lead", LEAD, picks)),
        level=1,
        cls="lead",
    )
    spirit = piece(
        "Fifteen From the Club at Cobra",
        paras(copy_length("spirit", SPIRIT, picks)),
        kicker="At Cobra",
    )
    party = piece(
        "The Holiday Party Is in Ten Days",
        paras(copy_length("party", PARTY, picks)),
        kicker="Club Events",
    )
    march = piece(
        "Two More Sign Up for the March NAC",
        paras(copy_length("march-nac", MARCH, picks)),
        kicker="March NAC",
    )
    book = piece(
        "Where the Strip Ends",
        paras(copy_length("by-the-book", BOOK, picks)),
        kicker="By the Book",
    )
    camp = piece(
        "Winter Camp Starts Dec. 27",
        paras(copy_length("winter-camp", CAMP, picks)),
        kicker="Club Events",
    )

    club = box(
        "Club Results",
        results_table(
            CLUB_ROWS,
            cols=["0.88in", None, "0.70in"],
            head=("Fencer", "Event", "Finish"),
        ),
    )
    nearby = box_table("Nearby Tournaments — Z1, Newtown, Conn.", [z1_sat, z1_sun], note=z1_note, shape="wide", cls="w3")
    road = box("On the Road", road_block, note=road_note)
    deadlines = box("Deadlines", dead_table, note=dead_note)
    tv = box("Epee on Screen", tv_table, note=tv_note)

    def cols_left_rail(rail, main):
        """Rail on the left, span-2 on the right (cols3 only span2-s the first child)."""
        return (
            '<div class="cols3 ruled" data-balance="columns">\n'
            f'<div class="c">\n{rail}\n</div>\n'
            f'<div class="c span2">\n{main}\n</div>\n'
            "</div>"
        )

    # Page 1 — Frank's map: lead + podium in the span-2; party, then SJCC, in the rail.
    # Party stays short (it already ran in Nos. 7 and 8); the 5.2in Manual box was
    # a stretch, not a request for 234 words.
    # Tweaks: Epee on Screen moves from under the podium into the rail under SJCC
    # so the rail is not left with a hole beside the photo. The Z1 board moves
    # from the bottom of page 2 to a full-width band under the page 1 columns,
    # filling the remaining ~2.3in (title shortened so the band fits the footer).
    left = stack(lead, art(photo_mila, credit=PHOTO_CREDIT))
    right = stack(party, road, tv)
    page1 = page(
        masthead()
        + "\n"
        + dateline("Tuesday Edition", "Vol. I — No. 9 · Chatham, N.J. · December 1, 2026")
        + "\n"
        + cols3(left, right)
        + "\n"
        + nearby
        + "\n"
        + footer(9),
        cls="fit",
    )

    # Page 2 — turnout short, Club Results and the March NAC short stack in
    # the rail; the group photo sits in a true span-2. Under it, Christina sits
    # in a split with By the Book (Frank t248u) filling the hole at her right.
    # A short Winter Camp mention follows the rule piece if space remains.
    # Zero the split's top margin so it does not stack with the group photo's
    # bottom margin (14.5pt). Deadlines is a full-width band; Z1 is on page 1.
    christina = (
        '<div class="christina-rail">'
        + art(photo_christina, credit=PHOTO_CREDIT_CROPPED)
        + "</div>"
    )
    beside = stack(render_piece(book), render_piece(camp))
    top = cols_left_rail(
        stack(render_piece(spirit), club, march),
        stack(
            art(photo_group, credit=PHOTO_CREDIT),
            split(christina, beside, cls="beside-photo"),
        ),
    )
    dead_left = table(["Date", "What's due"], dead_rows[:2], ["0.72in", None], numcol=0)
    dead_right = table(["Date", "What's due"], dead_rows[2:], ["0.72in", None], numcol=0)
    deadlines_w = box("Deadlines", split(dead_left, dead_right, widths=[1, 1]), note=dead_note, cls="w3 deadlines-band")
    page2 = page(
        dateline("Page Two", "Club Calendar &amp; Notes &nbsp;·&nbsp; Vol. I — No. 9", first=False)
        + "\n"
        + top
        + "\n"
        + deadlines_w
        + "\n"
        + footer(9),
        cls="fit",
    )

    title = "En Garde Gazette — Vol. I No. 9 — December 1, 2026"
    extra = (
        ".beside-photo { margin-top: 0; }"
        ".christina-rail { width: 2.42in; margin-top: 0; }"
        ".christina-rail > .art { margin-top: 0; }"
        ".beside-photo .c > .art { margin-top: 0; }"
        ".beside-photo .c > .kicker:first-child { margin-top: 0; }"
        ".beside-photo .rail-block + .rail-block { margin-top: var(--gap-block); }"
        ".deadlines-band { margin-top: 0; }"
    )
    return document(title, [page1, page2], extra_css=extra)


def main():
    name = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--arrangement=")), None)
    f = REPO / ISSUE / "recipe" / "arrangement.json"
    if name is None and f.is_file():
        import json as _json
        name = _json.loads(f.read_text(encoding="utf-8")).get("arrangement")
    name = name or DEFAULT_ARRANGEMENT
    print(f"arrangement: {name}; lengths: {lengths_for(ISSUE) or 'all standard'}")
    for key, variants in (
        ("lead", LEAD),
        ("spirit", SPIRIT),
        ("party", PARTY),
        ("march-nac", MARCH),
        ("by-the-book", BOOK),
        ("winter-camp", CAMP),
    ):
        text = copy_length(key, variants, lengths_for(ISSUE))
        print(f"  {key}: {LENGTH_CHOICES.get(key)} {words(text)}w")
    write_issue(ISSUE, build(name))
    print(f"length choices: {LENGTH_CHOICES}")


if __name__ == "__main__":
    main()

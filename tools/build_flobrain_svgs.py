"""Builds the FloBrain case-study diagrams as SVG files in assets/flobrain-svg/.
Run: python3 tools/build_flobrain_svgs.py
All copy is plain English with no em dashes."""
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(__file__).resolve().parent.parent / "assets" / "flobrain-svg"
OUT.mkdir(parents=True, exist_ok=True)

SANS = 'font-family="Geist, &quot;Helvetica Neue&quot;, Arial, sans-serif"'
MONO = 'font-family="&quot;Geist Mono&quot;, ui-monospace, Menlo, monospace"'
INK, SUB, FAINT, LINE = "#1C1B1E", "#5E5A66", "#8A8592", "#E2DDEF"
P, PSOFT, PINK = "#7661E9", "#EEEAFC", "#49398F"


def t(x, y, s, size=14, w=400, fill=INK, anchor="start", mono=False, extra=""):
    fam = MONO if mono else SANS
    return f'<text x="{x}" y="{y}" {fam} font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'


def svg(name, w, h, body, cls="case-graphic", alt=""):
    src = f"assets/flobrain-svg/{name}"
    head = (f'<svg class="{cls}" data-source="{src}" data-alt="{esc(alt)}" aria-hidden="true" focusable="false" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none" xmlns="http://www.w3.org/2000/svg">')
    (OUT / name).write_text(head + "\n" + "\n".join(body) + "\n</svg>\n")


# ---------- 00 User flow (arrows draw in via flobrain-case.js) ----------
def user_flow():
    cols, W = [304, 624, 944], 220
    ai = [("Recommend teammates", "by the skills the project needs"), ("Find shared times", "slots when everyone is free"), ("Draft an outline", "phases and tasks from the brief")]
    pp = [("Invite teammates", "the person chooses who"), ("Book the kickoff", "nothing is booked until “Book”"), ("Add chosen tasks", "switch off what doesn’t fit")]
    b = ['<rect width="1440" height="540" rx="28" fill="#FBFAFE"/>',
         '<rect x="24" y="24" width="1392" height="200" rx="16" fill="#F4F1FB" style="stroke:#B9AEF5;stroke-width:1.5;stroke-dasharray:7 6"/>',
         t(48, 56, "AI PREPARES", 12, 500, "#5A48C8", mono=True, extra='letter-spacing="1"'),
         '<rect x="24" y="256" width="1392" height="200" rx="16" fill="#FFFFFF" style="stroke:#E2DDEF;stroke-width:1.5"/>',
         t(48, 288, "PEOPLE COMMIT", 12, 500, SUB, mono=True, extra='letter-spacing="1"')]
    for x in cols:
        cx = x + W / 2
        b.append(f'<path data-arrow-reveal="M{cx} 174V316" d="M{cx} 176V314" style="stroke:{P};stroke-width:2;stroke-dasharray:6 6"/>')
    for x, (a, s) in zip(cols, ai):
        b.append(f'<rect x="{x}" y="74" width="{W}" height="100" rx="10" fill="#FFFFFF" style="stroke:{P};stroke-width:1.5;stroke-dasharray:6 5"/>')
        b += [t(x + 16, 106, a, 16, 600), t(x + 16, 130, s, 13, 400, SUB)]
    b.append(f'<rect x="48" y="328" width="156" height="76" rx="38" fill="#FFFFFF" style="stroke:{INK};stroke-width:2"/>')
    b.append(t(126, 371, "“I have a project”", 15, 600, anchor="middle"))
    for x, (a, s) in zip(cols, pp):
        b.append(f'<rect x="{x}" y="316" width="{W}" height="100" rx="10" fill="#FFFFFF" style="stroke:{INK};stroke-width:2"/>')
        b += [t(x + 16, 348, a, 16, 600), t(x + 16, 372, s, 13, 400, SUB)]
    b.append(f'<rect x="1264" y="328" width="136" height="76" rx="38" fill="{INK}"/>')
    b += [t(1332, 362, "“We have", 15, 600, "#FFFFFF", "middle"), t(1332, 381, "a kickoff”", 15, 600, "#FFFFFF", "middle")]
    for x0, x1 in [(204, 304), (524, 624), (844, 944), (1164, 1264)]:
        b.append(f'<path d="M{x0+2} 366H{x1-4}M{x1-12} 358L{x1-4} 366L{x1-12} 374" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    b += [f'<rect x="24" y="486" width="30" height="20" rx="4" fill="#FFFFFF" style="stroke:{P};stroke-width:1.5;stroke-dasharray:5 4"/>',
          t(64, 501, "AI suggestion: only a draft", 14, 400, "#3B3742"),
          f'<rect x="284" y="486" width="30" height="20" rx="4" fill="#FFFFFF" style="stroke:{INK};stroke-width:2"/>',
          t(324, 501, "A person confirms it", 14, 400, "#3B3742"),
          t(524, 501, "Rule: a suggestion is never a commitment until a person confirms it.", 14, 600)]
    svg("00-user-flow.svg", 1440, 540, b, alt="User flow from I have a project to we have a kickoff. AI recommends teammates, finds shared times and drafts an outline; each suggestion drops to a step where a person invites teammates, books the kickoff and adds chosen tasks.")


# ---------- 07 Placement explorations (low-fi, grayscale) ----------
def placement():
    G1, G2, G3, G4 = "#F2F2F0", "#DCDCD8", "#BDBDB8", "#6F6F6A"
    b = ['<rect width="1440" height="560" rx="28" fill="#FAFAF8"/>']
    opts = [("A", "Full page", False, "Hides the project you are asking about."),
            ("B", "Popup", False, "Covers the work; the list scrolls in a small window."),
            ("C", "Side panel", True, "Project and suggestions stay on screen together.")]
    for i, (k, name, chosen, why) in enumerate(opts):
        x0 = 40 + i * 460
        y0 = 70
        b.append(t(x0, 46, f"{k}  {name.upper()}", 13, 600, INK if chosen else SUB, mono=True, extra='letter-spacing="1"'))
        # screen frame
        b.append(f'<rect x="{x0}" y="{y0}" width="420" height="300" rx="10" fill="#FFFFFF" style="stroke:{G3};stroke-width:1.5"/>')
        b.append(f'<rect x="{x0}" y="{y0}" width="80" height="300" rx="10" fill="{G1}"/>')
        for j in range(5):
            b.append(f'<rect x="{x0+14}" y="{y0+40+j*22}" width="{44 if j!=4 else 52}" height="8" rx="4" fill="{G3 if (k=="A" and j==4) or (k!="A" and j==1) else G2}"/>')
        b.append(f'<rect x="{x0+96}" y="{y0+14}" width="150" height="14" rx="7" fill="{G1}" style="stroke:{G2};stroke-width:1"/>')
        if k == "A":
            b.append(f'<rect x="{x0+96}" y="{y0+46}" width="120" height="14" rx="4" fill="{G3}"/>')
            for j in range(3):
                yy = y0 + 76 + j * 68
                b.append(f'<rect x="{x0+96}" y="{yy}" width="300" height="56" rx="8" fill="#FFFFFF" style="stroke:{G2};stroke-width:1.5"/>')
                b.append(f'<circle cx="{x0+122}" cy="{yy+28}" r="14" fill="{G2}"/>')
                b.append(f'<rect x="{x0+146}" y="{yy+16}" width="100" height="8" rx="4" fill="{G3}"/><rect x="{x0+146}" y="{yy+32}" width="140" height="7" rx="3.5" fill="{G2}"/>')
                b.append(f'<rect x="{x0+330}" y="{yy+18}" width="52" height="20" rx="5" style="stroke:{G4};stroke-width:1.5" fill="#FFFFFF"/>')
            b.append(t(x0 + 246, y0 + 296 - 8, "no project in view", 11, 400, FAINT, "middle", mono=True))
        else:
            b.append(f'<rect x="{x0+96}" y="{y0+46}" width="170" height="16" rx="4" fill="{G3}"/>')
            b.append(f'<rect x="{x0+96}" y="{y0+80}" width="{170 if k=="C" else 300}" height="80" rx="8" fill="{G1}" style="stroke:{G2};stroke-width:1"/>')
            b.append(f'<rect x="{x0+96}" y="{y0+176}" width="{170 if k=="C" else 300}" height="90" rx="8" fill="{G1}" style="stroke:{G2};stroke-width:1"/>')
            if k == "B":
                b.append(f'<rect x="{x0+150}" y="{y0+64}" width="210" height="190" rx="10" fill="#FFFFFF" style="stroke:{G4};stroke-width:2"/>')
                b.append(f'<rect x="{x0+162}" y="{y0+78}" width="70" height="9" rx="4.5" fill="{G3}"/>')
                for j in range(2):
                    yy = y0 + 100 + j * 64
                    b.append(f'<rect x="{x0+162}" y="{yy}" width="170" height="54" rx="7" fill="#FFFFFF" style="stroke:{G2};stroke-width:1.5"/>')
                    b.append(f'<circle cx="{x0+184}" cy="{yy+27}" r="12" fill="{G2}"/><rect x="{x0+204}" y="{yy+18}" width="80" height="7" rx="3.5" fill="{G3}"/>')
                b.append(f'<rect x="{x0+344}" y="{y0+100}" width="5" height="40" rx="2.5" fill="{G4}"/>')
                b.append(f'<path d="M{x0+354} {y0+170}V{y0+210}M{x0+348} {y0+202}L{x0+354} {y0+210}L{x0+360} {y0+202}" stroke="{G4}" stroke-width="1.5" stroke-linecap="round" fill="none"/>')
            else:
                b.append(f'<rect x="{x0+282}" y="{y0+1}" width="137" height="298" fill="#FFFFFF" style="stroke:{INK};stroke-width:2"/>')
                b.append(f'<rect x="{x0+294}" y="{y0+16}" width="64" height="9" rx="4.5" fill="{G4}"/>')
                for j in range(3):
                    yy = y0 + 40 + j * 70
                    b.append(f'<rect x="{x0+292}" y="{yy}" width="117" height="60" rx="7" fill="#FFFFFF" style="stroke:{G3};stroke-width:1.5"/>')
                    b.append(f'<circle cx="{x0+310}" cy="{yy+20}" r="10" fill="{G2}"/><rect x="{x0+326}" y="{yy+15}" width="60" height="7" rx="3.5" fill="{G3}"/>')
                    b.append(f'<rect x="{x0+352}" y="{yy+38}" width="46" height="14" rx="4" style="stroke:{G4};stroke-width:1.2" fill="#FFFFFF"/>')
                b.append(f'<rect x="{x0+292}" y="{y0+268}" width="117" height="20" rx="10" style="stroke:{G3};stroke-width:1.2" fill="#FFFFFF"/>')
        # verdict
        mark = "✓" if chosen else "✕"
        col = P if chosen else "#9B4A3F"
        b.append(f'<circle cx="{x0+14}" cy="{y0+332}" r="13" fill="{col}"/>')
        b.append(t(x0 + 14, y0 + 337, mark, 15, 700, "#FFFFFF", "middle"))
        b.append(t(x0 + 36, y0 + 337, ("Chosen" if chosen else "Rejected"), 15, 600, col))
        b.append(t(x0, y0 + 368, why, 14, 400, "#3B3742"))

    svg("07-placement-explorations.svg", 1440, 560, b, alt="Three low-fidelity layouts: AI Buddy as a full page that hides the project (rejected), as a popup that covers the project and scrolls in a small window (rejected), and as a right-side panel that keeps the project visible (chosen).")


# ---------- 08 Score to countable skills (mid-fi, annotated) ----------
def chip(x, y, label, kind):
    w = 12 + len(label) * 7.6 + (44 if kind == "related" else 0)
    if kind == "match":
        r = f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="6" fill="{PSOFT}"/>'
        c = PINK
    elif kind == "related":
        r = f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="6" fill="#FFFFFF" style="stroke:{P};stroke-width:1.2;stroke-dasharray:4 3"/>'
        c = PINK
    else:
        r = f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="6" fill="#FFFFFF" style="stroke:{LINE};stroke-width:1.2"/>'
        c = SUB
    out = r + t(x + 8, y + 17.5, label, 12.5, 500, c)
    if kind == "related":
        out += f'<rect x="{x + w - 50:.0f}" y="{y+6}" width="44" height="14" rx="3" fill="#F1F0F4"/>' + t(x + w - 28, y + 16.5, "RELATED", 8.5, 600, SUB, "middle", mono=True)
    return out, w


def callout(n, x, y):
    return f'<circle cx="{x}" cy="{y}" r="12" fill="{P}"/>' + t(x, y + 4.5, str(n), 12, 700, "#FFFFFF", "middle")


def score_to_skills():
    H = 760
    b = [f'<rect width="1440" height="{H}" rx="28" fill="#FBFAFE"/>']
    def card(x, y, h, name, role, initials, col):
        return [f'<rect x="{x}" y="{y}" width="400" height="{h}" rx="14" fill="#FFFFFF" style="stroke:{LINE};stroke-width:1.5"/>',
                f'<circle cx="{x+40}" cy="{y+42}" r="20" fill="{col}"/>', t(x + 40, y + 47, initials, 13, 600, "#FFFFFF", "middle"),
                t(x + 72, y + 38, name, 17, 600), t(x + 72, y + 58, role, 13, 400, SUB)]
    # BEFORE
    b.append(t(60, 60, "DURING THE INTERNSHIP", 12, 600, SUB, mono=True, extra='letter-spacing="1"'))
    b += card(60, 80, 214, "Daniel Shaw", "Brand & Motion", "DS", "#E86C7E")
    b += [t(440, 116, "94%", 24, 700, P, "end"), t(440, 134, "match", 12, 400, FAINT, "end")]
    b.append(f'<rect x="80" y="148" width="360" height="56" rx="8" fill="#F6F4FB"/>')
    b += [t(94, 171, "Recommended because he knows Motion and After", 13, 400, "#3B3742"), t(94, 190, "Effects, and built the Podcast Opening Clip last sprint.", 13, 400, "#3B3742")]
    xx = 80
    for lab in ["Motion", "After Effects", "Brand"]:
        sx, w = chip(xx, 216, lab, "other"); b.append(sx); xx += w + 8
    b.append(t(80, 270, "Away until 1 PM \u00b7 2 active tasks", 12, 400, FAINT))
    b += card(60, 310, 130, "Clara Grant", "UX Engineer", "CG", "#5FC9B0")
    b += [t(440, 346, "88%", 24, 700, P, "end"), t(440, 364, "match", 12, 400, FAINT, "end")]
    b.append(f'<rect x="80" y="382" width="360" height="38" rx="8" fill="#F6F4FB"/>')
    b.append(t(94, 406, "Recommended because she runs UX Research and led\u2026", 13, 400, "#3B3742"))
    b.append(f'<path d="M452 112 C 500 112, 500 180, 520 180" stroke="#9B4A3F" stroke-width="1.5" fill="none" stroke-dasharray="4 4"/>')
    b += [t(528, 172, "What does 94% mean?", 15, 600, "#9B4A3F"),
          t(528, 192, "A precise number made the AI look", 13, 400, "#3B3742"),
          t(528, 210, "more certain than it was, and gave", 13, 400, "#3B3742"),
          t(528, 228, "people nothing to check.", 13, 400, "#3B3742")]
    b.append(f'<path d="M780 300 H 850 M842 292 L850 300 L842 308" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    # AFTER
    ax = 900
    b.append(t(ax, 60, "AFTER MY REVIEW", 12, 600, P, mono=True, extra='letter-spacing="1"'))
    y = 80
    b += card(ax, y, 316, "Clara Grant", "UX Engineer", "CG", "#5FC9B0")
    for i in range(3):
        b.append(f'<circle cx="{ax+26+i*13}" cy="{y+92}" r="4.5" fill="{P if i<2 else "#E3E0EE"}"/>')
    b.append(t(ax + 72, y + 97, "Matches 2 of 3 skills this project needs", 14, 400, INK))
    b.append(callout(1, ax + 428, y + 92))
    b.append(f'<rect x="{ax+20}" y="{y+114}" width="360" height="40" rx="8" fill="#F6F4FB"/>')
    b.append(t(ax + 34, y + 139, "Recommended because she runs UX Research and led\u2026", 13, 400, "#3B3742"))
    xx = ax + 20
    for lab, k in [("UX Research", "match"), ("Copywriting", "match"), ("Figma", "other"), ("HTML/CSS", "other")]:
        sx, w = chip(xx, y + 168, lab, k); b.append(sx); xx += w + 8
    b.append(callout(2, ax + 428, y + 181))
    b += [t(ax + 20, y + 226, "\u270e  Listed by Clara", 12.5, 600, "#3B3742"), t(ax + 150, y + 226, "UX Research, Figma, HTML/CSS", 12.5, 400, FAINT),
          t(ax + 20, y + 250, "\u21b3  From 2 projects", 12.5, 600, "#3B3742"), t(ax + 150, y + 250, "MoodChanger, FloBrain V2 \u00b7 Copywriting", 12.5, 400, FAINT)]
    b.append(callout(3, ax + 428, y + 238))
    b.append(t(ax + 20, y + 292, "Online \u00b7 3 active tasks", 12, 400, FAINT))
    y = 414
    b += card(ax, y, 196, "Daniel Shaw", "Brand & Motion", "DS", "#E86C7E")
    for i in range(3):
        b.append(f'<circle cx="{ax+26+i*13}" cy="{y+92}" r="4.5" fill="{P if i<1 else "#E3E0EE"}"/>')
    b.append(t(ax + 72, y + 97, "Matches 1 of 3 skills", 14, 400, INK))
    b.append(t(ax + 222, y + 97, "+1 related", 12, 400, FAINT))
    xx = ax + 20
    for lab, k in [("Motion", "match"), ("After Effects", "related"), ("Brand", "other")]:
        sx, w = chip(xx, y + 116, lab, k); b.append(sx); xx += w + 8
    b.append(callout(4, ax + 428, y + 129))
    b.append(t(ax + 20, y + 172, "Away until 1 PM \u00b7 2 active tasks", 12, 400, FAINT))
    notes = [(1, "A count of the project\u2019s needed skills, not a score."),
             (2, "Only exact matches count (filled chips)."),
             (3, "Each skill shows its source: listed by the person, or inferred from past projects."),
             (4, "A related skill is shown with a dashed outline but kept out of the count.")]
    for i, (n, sx) in enumerate(notes):
        yy = 646 + i * 26
        b.append(callout(n, ax + 12, yy - 5))
        b.append(t(ax + 32, yy, sx, 13, 400, "#3B3742"))
    b += [t(60, 480, "Still open", 13, 600, INK),
          t(60, 502, "The count treats every skill as equally important", 13, 400, "#3B3742"),
          t(60, 522, "and ignores timing, so availability and workload", 13, 400, "#3B3742"),
          t(60, 542, "stay on the card.", 13, 400, "#3B3742")]
    svg("08-score-to-skills.svg", 1440, H, b, alt="Annotated before and after. Before: Daniel Shaw 94% match and Clara Grant 88% match. After: Clara matches 2 of 3 needed skills with filled chips and a source for each skill; Daniel matches 1 of 3 plus one related skill shown with a dashed outline and not counted.")


# ---------- 09 Testing setup and findings to iterations ----------
def testing():
    b = ['<rect width="1440" height="660" rx="28" fill="#FBFAFE"/>']
    b.append(t(48, 58, "TEST SETUP", 12, 600, SUB, mono=True, extra='letter-spacing="1"'))
    groups = [("2 FloLabs colleagues", "had not worked on FloBrain", "Unmoderated · written feedback"),
              ("2 classmates", "outside the project", "Moderated · sessions I observed")]
    for i, (a, s, m) in enumerate(groups):
        x = 48 + i * 330
        b.append(f'<rect x="{x}" y="76" width="310" height="96" rx="12" fill="#FFFFFF" style="stroke:{LINE};stroke-width:1.5"/>')
        b += [t(x + 18, 108, a, 17, 600), t(x + 18, 130, s, 13, 400, SUB), t(x + 18, 156, m, 12.5, 500, P, mono=True)]
    b.append(f'<rect x="720" y="76" width="672" height="96" rx="12" fill="{PSOFT}"/>')
    b += [t(742, 108, "Task: plan a project kickoff in the prototype", 16, 600, PINK),
          t(742, 132, "Conditions differed, so I treat results as feedback,", 13, 400, "#3B3742"),
          t(742, 152, "not comparable measurements.", 13, 400, "#3B3742")]
    # table
    y0 = 214
    b.append(t(48, y0, "WHAT TESTERS RAN INTO", 12, 600, SUB, mono=True, extra='letter-spacing="1"'))
    b.append(t(560, y0, "WHAT I CHANGED", 12, 600, P, mono=True, extra='letter-spacing="1"'))
    b.append(t(1180, y0, "STATUS", 12, 600, SUB, mono=True, extra='letter-spacing="1"'))
    rows = [
        ("1", ["Skill sources were unclear: one tester couldn’t tell", "“Listed by” from “From 2 projects.”"],
         ["People: a “Where skills come from” note above", "the recommendations explains both sources."], "Built"),
        ("2", ["Invite acceptance wasn’t visible: should I wait", "for teammates to accept before booking?"],
         ["Schedule: an attendance list above the times", "shows who accepted and who is pending."], "Built"),
        ("3", ["Schedule context was missing: where does", "availability come from, and what range is it?"],
         ["Schedule: a “How free time is found” box lists", "sources, date and hour range, time zone, last sync."], "Built"),
        ("", ["Booking still doesn’t show whether a meeting is", "tentative while invites are pending."],
         ["Mark meetings tentative or confirmed, then test", "whether booking should wait for acceptance."], "Next"),
    ]
    for i, (n, f, c, st) in enumerate(rows):
        y = y0 + 22 + i * 96
        b.append(f'<rect x="48" y="{y}" width="1344" height="84" rx="12" fill="#FFFFFF" style="stroke:{LINE};stroke-width:1.5"/>')
        if n:
            b.append(callout(n, 76, y + 42))
        else:
            b.append(f'<circle cx="76" cy="{y+42}" r="12" fill="#FFFFFF" style="stroke:{FAINT};stroke-width:1.5;stroke-dasharray:3 3"/>')
        b += [t(102, y + 37, f[0], 14, 400 if n else 400, INK if n else SUB), t(102, y + 58, f[1], 14, 400, INK if n else SUB)]
        b.append(f'<path d="M500 {y+42} H 536 M528 {y+34} L536 {y+42} L528 {y+50}" stroke="{P if n else FAINT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
        b += [t(560, y + 37, c[0], 14, 500 if n else 400, INK if n else SUB), t(560, y + 58, c[1], 14, 500 if n else 400, INK if n else SUB)]
        if st == "Built":
            b.append(f'<rect x="1180" y="{y+29}" width="72" height="26" rx="13" fill="{PSOFT}"/>' + t(1216, y + 46.5, "Built", 12.5, 600, PINK, "middle"))
        else:
            b.append(f'<rect x="1180" y="{y+29}" width="72" height="26" rx="13" fill="#FFFFFF" style="stroke:{FAINT};stroke-width:1.2;stroke-dasharray:4 3"/>' + t(1216, y + 46.5, "Next", 12.5, 600, SUB, "middle"))
    b.append(t(48, 640, "These revisions have not been re-tested yet.", 12, 400, FAINT, mono=True))
    svg("09-testing-findings.svg", 1440, 660, b, alt="Test setup: two FloLabs colleagues gave unmoderated written feedback and two classmates did moderated sessions, planning a kickoff in the prototype. Three findings, each linked to a built change: a note explaining skill sources, an attendance list showing accepted and pending invites, and a box explaining how free time is found. Next: mark meetings tentative or confirmed.")


# ---------- 10 Revised Schedule panel (mid-fi) ----------
def schedule_revision():
    b = ['<rect width="1440" height="600" rx="28" fill="#FBFAFE"/>']
    # panel
    x0, y0 = 60, 40
    b.append(f'<rect x="{x0}" y="{y0}" width="460" height="520" rx="16" fill="#FFFFFF" style="stroke:{LINE};stroke-width:1.5"/>')
    b += [t(x0 + 24, y0 + 40, "FINDING A TIME FOR", 11, 600, SUB, mono=True, extra='letter-spacing="1"'),
          t(x0 + 24, y0 + 68, "Design Meeting", 18, 600), t(x0 + 24, y0 + 90, "45 min · 5 people · this week", 13, 400, SUB)]
    # attendance list
    ay = y0 + 116
    b.append(f'<rect x="{x0+20}" y="{ay}" width="420" height="190" rx="12" fill="#FFFFFF" style="stroke:{P};stroke-width:2"/>')
    b += [t(x0 + 36, ay + 28, "ATTENDANCE", 11, 600, PINK, mono=True, extra='letter-spacing="1"'), t(x0 + 424, ay + 28, "accepted and pending", 12, 400, FAINT, "end")]
    people = [("You", "Organizer", "org"), ("Teammate A", "Accepted", "ok"), ("Teammate B", "Pending", "pend"), ("Teammate C", "Accepted", "ok"), ("Teammate D", "Pending", "pend")]
    for i, (nm, st, k) in enumerate(people):
        yy = ay + 52 + i * 27
        b.append(f'<circle cx="{x0+46}" cy="{yy-5}" r="8" fill="#E3E0EE"/>')
        b.append(t(x0 + 62, yy, nm, 13.5, 500))
        if k == "ok":
            b.append(f'<rect x="{x0+340}" y="{yy-16}" width="84" height="20" rx="10" fill="#E3F4EA"/>' + t(x0 + 382, yy - 2, "ACCEPTED", 9.5, 600, "#2F7A4F", "middle", mono=True))
        elif k == "pend":
            b.append(f'<rect x="{x0+340}" y="{yy-16}" width="84" height="20" rx="10" fill="#FFF3DC"/>' + t(x0 + 382, yy - 2, "PENDING", 9.5, 600, "#97660F", "middle", mono=True))
        else:
            b.append(f'<rect x="{x0+340}" y="{yy-16}" width="84" height="20" rx="10" fill="#F1F0F4"/>' + t(x0 + 382, yy - 2, "ORGANIZER", 9.5, 600, SUB, "middle", mono=True))
    b.append(callout(1, x0 + 440, ay))
    # free time box
    fy = ay + 210
    b.append(f'<rect x="{x0+20}" y="{fy}" width="420" height="150" rx="12" fill="#FFFFFF" style="stroke:{P};stroke-width:2"/>')
    b.append(t(x0 + 36, fy + 28, "HOW FREE TIME IS FOUND", 11, 600, PINK, mono=True, extra='letter-spacing="1"'))
    for i, (k, v) in enumerate([("Sources", "Each person’s connected calendar"), ("Range", "Date range and working hours searched"), ("Time zone", "Shown in your time zone"), ("Updated", "When calendars last synced")]):
        yy = fy + 56 + i * 24
        b += [t(x0 + 36, yy, k, 13, 600, "#3B3742"), t(x0 + 130, yy, v, 13, 400, SUB)]
    b.append(callout(2, x0 + 440, fy))
    # notes
    nx = 600
    b.append(t(nx, 90, "WHAT CHANGED AFTER TESTING", 12, 600, P, mono=True, extra='letter-spacing="1"'))
    notes = [(1, "Attendance list", ["Shows who has accepted and who is still pending,", "before anyone presses Book. Answers “should I wait", "for teammates to accept?” (Finding 2)."]),
             (2, "How free time is found", ["Names the calendar sources, the date and hour range,", "the time zone, and when calendars last synced.", "Answers “where does availability come from?” (Finding 3)."])]
    for i, (n, h, lines) in enumerate(notes):
        y = 140 + i * 150
        b.append(callout(n, nx + 12, y - 5))
        b.append(t(nx + 34, y, h, 18, 600))
        for j, l in enumerate(lines):
            b.append(t(nx + 34, y + 28 + j * 22, l, 14, 400, "#3B3742"))
    b += [t(nx, 470, "Unchanged: three suggested times, the earliest all-free slot marked", 13, 400, SUB),
          t(nx, 490, "Best, and nothing is booked until a person presses Book.", 13, 400, SUB),
          t(nx, 540, "Simplified diagram of the revised panel. Names replaced with placeholders.", 12, 400, FAINT, mono=True)]
    svg("10-schedule-after-testing.svg", 1440, 600, b, alt="Simplified Schedule panel after testing: an attendance list marks each invitee as accepted or pending before booking, and a box explains how free time is found: calendar sources, date and hour range, time zone and last sync.")


if __name__ == "__main__":
    user_flow(); placement(); score_to_skills(); testing(); schedule_revision()
    for f in sorted(OUT.glob("0[0789]-*.svg")) + sorted(OUT.glob("10-*.svg")):
        s = f.read_text(); assert "—" not in s, f
        print(f.name, len(s))

"""Rebuilds the story part of flobrain.html (hero through reflection) from reusable blocks.
Blocks are read from the current page the first time and cached in tools/flobrain_blocks.pkl."""
import pickle, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "flobrain.html"
CACHE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tools" / "flobrain_blocks.pkl"
B = pickle.load(open(CACHE, "rb"))
s = PAGE.read_text()

ARROW = '<svg class="link-arrow arrow-right" width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M4 12H20M20 12L14 6M20 12L14 18" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
BACK = '<svg class="link-arrow arrow-left" width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path d="M4 12H20M20 12L14 6M20 12L14 18" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HINT = f'<span class="image-expand-hint" aria-hidden="true">View larger {ARROW}</span>'


def img(src, w, h, alt, cap="", cls="wide"):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return (f'<figure class="{cls}"><button class="image-expand" type="button" aria-label="Enlarge image: {alt}">'
            f'<img width="{w}" height="{h}" loading="lazy" decoding="async" src="{src}" alt="{alt}">{HINT}</button>{c}</figure>')



def sk(src, alt, cap):
    return (f'<figure><button class="image-expand" type="button" aria-label="Enlarge image: {alt}">'
            f'<img width="2000" height="1414" loading="lazy" decoding="async" src="{src}" alt="{alt}">{HINT}</button><figcaption>{cap}</figcaption></figure>')
sketches = ('<div class="sketches">'
  + sk("assets/flobrain-hd/process/sketch-full-page.png", "Hand sketch: AI Buddy as a full page replacing the project view.", "<strong>\u2715 Full page.</strong> AI Buddy takes over the screen, so you can't see the project while asking who should join it.")
  + sk("assets/flobrain-hd/process/sketch-popup.png", "Hand sketch: AI Buddy as a popup over the project page.", "<strong>\u2715 Popup.</strong> Covers the project, and the list has to scroll inside a small window.")
  + sk("assets/flobrain-hd/process/sketch-side-panel.png", "Hand sketch: AI Buddy as a side panel next to the project.", "<strong>\u2713 Chosen: side panel.</strong> The project stays visible next to the suggestions; close it when you need focus.")
  + '</div><p class="trio-cap">Placement sketches, redrawn from my internship notes.</p>')

def pair(before, after, alt_b, alt_a):
    one = lambda lbl, src, alt: (f'<figure><div class="pair-lbl">{lbl}</div><button class="image-expand" type="button" aria-label="Enlarge image: {alt}">'
                                 f'<img width="744" height="1122" loading="lazy" decoding="async" src="{src}" alt="{alt}">{HINT}</button></figure>')
    return '<div class="pair2">' + one("Before testing", before, alt_b) + one("After testing", after, alt_a) + '</div>'

flow_svg = (ROOT / "assets/flobrain-svg/00-user-flow.svg").read_text()
flow_alt = re.search(r'data-alt="([^"]*)"', flow_svg).group(1)

def decision(n, title, parts, media):
    ps = "".join(f'<p class="dec-part"><b>{k}.</b> {v}</p>' for k, v in parts)
    return f'<h3><span class="decision-number">Decision {n}</span>{title}</h3>\n{ps}\n{media}\n'

d3 = B["d3"].replace('d3-outline-panel_PLACEHOLDER.png', 'd3-outline-panel.png').replace('width="760" height="1592"', 'width="760" height="1268"')
d3 = re.sub(r'<figcaption[^>]*>.*?</figcaption>', '<figcaption style="text-align:center">Every task starts selected; tap one to leave it out.</figcaption>', d3, flags=re.S)
comp = B["comp"].replace("<span>During the internship: a score.</span><br><span>After: the skills behind it.</span>",
                         "<span>The real screens: during the internship, a score.</span><br><span>After my review, the skills behind it.</span>")
sty = B["sty"].replace("scrolly/outline_PLACEHOLDER.png", "scrolly/outline.png")
fig01 = B["fig01"]
fig02 = B["fig02"]
fig05 = B["fig05"]

story = f'''<section class="case-hero case-container"><a class="back-link" href="index.html#work">{BACK} All work</a>

<div class="case-eyebrow">AI Product Design · Human-AI Interaction</div><h1 data-decrypted-title>FloBrain</h1>
<p class="tagline">From an early product idea to an end-to-end interactive prototype of an AI team workspace. My design concept was selected from six intern proposals.</p>

<dl class="meta meta-6">
  <div><dt>Role</dt><dd>Product Design Intern</dd></div>
  <div><dt>Team</dt><dd>Sole designer of my concept · worked from my manager's brief and PRD</dd></div>
  <div><dt>Timeline</dt><dd>Summer 2026, about 1 month · revised after testing</dd></div>
  <div><dt>Project type</dt><dd>Internship · AI product, interactive prototype</dd></div>
  <div><dt>Status</dt><dd>Product in development at FloLabs</dd></div>
  <div><dt>Outcome</dt><dd>Selected from 6 proposals · tested with 4 people</dd></div>
</dl>

<ol class="arc" aria-label="Project arc">
  <li><span>01</span><b>Product idea</b>My manager's brief and PRD for one remote-team workspace.</li>
  <li><span>02</span><b>My design concept</b>One of six intern proposals, and the one selected.</li>
  <li><span>03</span><b>End-to-end prototype</b>People, Schedule and Outline in one AI panel.</li>
  <li><span>04</span><b>Tested and revised</b>Four testers; People and Schedule revised.</li>
</ol>

<p class="principle"><strong>AI prepares. People commit.</strong> A suggestion is never a commitment until a person confirms it.</p>

<a class="cta" href="https://serina-zou.github.io/flobrain/FloBrain.dc.html" target="_blank" rel="noopener">View the prototype {ARROW}</a>
<p class="scope-note">Inviting, booking and adding tasks are demonstrated in the prototype. None of them is connected to a real calendar or task list.</p>

{B["hero_video"]}

</section>
<div class="case-container story-layout"><aside class="story-nav"><nav aria-label="Case study sections"><a href="#problem">Problem</a><a href="#process">Process</a><a href="#ai-and-people">AI &amp; People</a><a href="#decisions">Key Decisions</a><a href="#testing">Testing</a><a href="#final-design">Final Design</a><a href="#reflection">Reflection</a></nav></aside><div class="story-content">

<section id="problem" class="story-section"><h2>Problem</h2>
<p>FloLabs is a remote team. We planned in Notion, talked in Discord and met on Zoom. Starting a project meant three separate jobs: finding people with the right skills, finding a time that works, and turning the discussion into a plan. Each job sent you to a different app.</p>
<p>My manager wanted one workspace that brought this together, one FloLabs could later offer to other companies.</p>
{fig01}
<h3 class="minor">Who did what</h3>
<ul class="who">
<li><b>My manager</b> set the product idea and wrote the brief and PRD.</li>
<li><b>Six interns</b>, me among them, each proposed a design concept. The team selected mine.</li>
<li><b>I</b> mapped the flow, decided where AI acts and where a person decides, designed the UI and built the interactive prototype. After the internship, I ran the testing and made the revisions.</li>
</ul>
</section>

<section id="process" class="story-section"><h2>How it took shape</h2>
<p>I mapped the flow first, compared where AI Buddy should live, then worked in grayscale before the final styling.</p>
<figure class="wide"><button class="image-expand" type="button" aria-label="Enlarge image: {flow_alt}">{flow_svg}{HINT}</button><figcaption>Early user flow: every step from "I have a project" to "we have a kickoff," sorted into what AI prepares and what a person commits. <em>Redrawn for this case study.</em></figcaption></figure>
<div class="trio">
{img("assets/flobrain-hd/process/midfi-people.png", 880, 1672, "Mid-fidelity People tab in grayscale, with 94% and 88% match scores.", "People, internship version with match scores", "")}
{img("assets/flobrain-hd/process/midfi-schedule.png", 880, 1676, "Mid-fidelity Schedule tab in grayscale with an availability grid and three suggested times.", "Schedule", "")}
{img("assets/flobrain-hd/process/midfi-outline.png", 880, 1464, "Mid-fidelity Outline tab in grayscale with phases and tasks.", "Outline", "")}
</div>
<p class="trio-cap">Mid-fidelity AI panel before the final styling. <em>Rebuilt in Figma from my notes.</em></p>
</section>

<section id="ai-and-people" class="story-section"><h2>How AI and people split the work</h2>
<ul>
  <li><strong>AI prepares:</strong> recommends teammates by skill, finds times that work, drafts a project outline.</li>
  <li><strong>People commit:</strong> invite teammates, book the meeting, add tasks.</li>
</ul>
{fig02}
{sty}
</section>

<section id="decisions" class="story-section"><h2>Key decisions</h2>
{decision(1, "Show the skills, not a score", [
 ("The problem", "My first version gave each recommended teammate a match score, like 94%."),
 ("Why it needed to change", "When I reviewed it after the internship, I couldn't say what 94% meant. A precise number made the AI look more certain than it was, and gave people nothing to check."),
 ("What changed", "Each card now counts how many of the project's needed skills a person covers. Only exact matches count. A related skill, like After Effects for a Motion need, is shown with a dashed outline but not counted. Each skill shows its source: listed by the person, or inferred from their past projects."),
 ("Remaining risk", "The count treats every skill as equally important and ignores timing, so availability and workload stay on the card. It is where you start, not the answer.")],
 img("assets/flobrain-svg/08-score-to-skills.svg", 1440, 760, "Annotated before and after: percentage match scores replaced by a count of matched skills, with skill sources and a related skill shown but not counted.", "Annotated before and after.", cls="wide bleed") + "\n" + comp)}
{decision(2, "Show the calendar, not just the answer", [
 ("The problem", "Any meeting time is a trade-off about who can come. A single AI answer would hide that trade-off."),
 ("Why it matters", "Sometimes a slot with one person missing is fine, and sometimes that person is the one you need. Only a person knows which."),
 ("What I designed", "Three suggested times, with the earliest all-free slot marked Best, and everyone's availability as a grid. A slot that doesn't work for everyone says who is missing. Nothing is booked until a person presses Book."),
 ("Remaining risk", "Testers still asked where the availability came from. I added that after testing.")], B["d2"])}
{decision(3, "Nothing lands until you add it", [
 ("The problem", "If an AI-drafted plan went straight into the task list, it would create work nobody agreed to."),
 ("Why it matters", "Tasks commit people's time, and the AI should never commit anyone."),
 ("What I designed", "The Outline tab drafts phases and tasks from a short brief. Any task can be switched off first, and the button counts what's left, so you know exactly what you're adding before you press it."),
 ("Remaining risk", "The outline isn't connected to a real task list yet.")], d3)}
{decision(4, "Keep AI next to the work", [
 ("The problem", "AI Buddy had to show people, times and a plan without pulling you away from the project it was helping with."),
 ("Why it matters", "You can't judge who should join a project if you can't see the project."),
 ("What I designed", "I compared three placements. A full page hid the project. A popup covered it and was too small for what AI Buddy needed to show. A right-side panel keeps both on screen and closes when you need focus."),
 ("Result", "The panel became the home for People, Schedule and Outline.")],
 sketches+ "\n" + fig05 + "\n" + B["panelvid"])}
</section>

<section id="testing" class="story-section"><h2>Testing &amp; validation</h2>
<p>After the internship, I asked four people to plan a project kickoff in the prototype.</p>
<div class="stats">
<div><b>4</b><span>testers: 2 FloLabs colleagues who hadn't worked on FloBrain, and 2 classmates</span></div>
<div><b>3 of 4</b><span>said suggestions like these would save time finding teammates</span></div>
<div><b>2 of 4</b><span>would treat them as a starting point and still double-check, which is what I designed for</span></div>
</div>
{img("assets/flobrain-svg/09-testing-findings.svg", 1440, 660, "Test setup and the three findings, each linked to the change it caused, plus one next step.", "Test setup, findings and the change each one caused.", cls="wide bleed")}
<h3 class="minor">The changes in the prototype</h3>
<p><b>Finding 1.</b> \u2460 A "Where skills come from" note above the recommendations explains both sources.</p>
{pair("assets/flobrain-hd/testing/people-before.png", "assets/flobrain-hd/testing/people-after-annotated.png", "People tab before testing.", "People tab after testing, with the Where skills come from note marked 1.")}
<p><b>Findings 2 and 3.</b> \u2460 An attendance list shows who accepted and who is pending before anyone books. \u2461 A "How free time is found" box names the calendar sources, date and hour range, time zone and last sync.</p>
{pair("assets/flobrain-hd/testing/schedule-before.png", "assets/flobrain-hd/testing/schedule-after-annotated.png", "Schedule tab before testing.", "Schedule tab after testing, with an attendance list marked 1 and a How free time is found box marked 2.")}
<p class="note">Four informal testers can show usability problems like these. They can't show how much people at a larger company would trust AI recommendations.</p>
</section>

{B["final"]}

<section id="outcome" class="story-section"><h2>Outcome</h2>
<p>My design concept was selected from six intern proposals, and FloLabs is developing the product. FloLabs is still working out the MVP and business model, so there is no launch data yet.</p>
</section>

<section id="reflection" class="story-section"><h2>Reflection</h2>
<div class="refl">
<div><h3>What worked</h3><p>Sorting every step into "AI prepares" or "a person commits" gave me one rule to check each screen against.</p></div>
<div><h3>Limitations</h3><p>Four informal testers under different conditions. The matched-skills count treats every skill as equally important and ignores timing. Nothing is connected to a real calendar or task list.</p></div>
<div><h3>What I would do next</h3><p>Mark meetings tentative or confirmed while invites are pending, test whether booking should wait for acceptance, and re-test the revised People and Schedule with more people.</p></div>
</div>
</section></div></div>'''

i = s.index('<section class="case-hero')
j = s.index('</section></div></div>') + len('</section></div></div>')
s = s[:i] + story + s[j:]

CSS = '''<style id="fb-rebuild">
.case-hero .meta.meta-6{grid-template-columns:repeat(3,minmax(0,1fr))}
.case-hero .meta dt{display:block;font-family:var(--case-mono);font-weight:500;font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#77717f;margin-bottom:6px}
.case-hero .meta dd{margin:0;color:#3f3b46}
.arc{list-style:none;margin:34px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border-top:1px solid var(--case-line)}
.arc li{position:relative;padding:16px 22px 0 0;font-size:14px;line-height:1.5;color:#5e5a66}
.arc li span{display:block;font-family:var(--case-mono);font-size:11px;color:var(--case-accent);margin-bottom:6px}
.arc li b{display:block;font-size:16px;color:#1c1b1e;font-weight:600;margin-bottom:4px}
.arc li:not(:last-child)::after{content:"";position:absolute;top:-4px;right:22px;width:7px;height:7px;border-top:1.5px solid #9a93a8;border-right:1.5px solid #9a93a8;transform:rotate(45deg)}
.case-hero .principle{font-size:clamp(20px,2vw,26px);line-height:1.4;letter-spacing:-.02em;color:#343139;border-left:3px solid var(--case-accent);background:#f1edf9;padding:22px 26px;border-radius:0 8px 8px 0;margin:32px 0 28px}
.case-hero .principle strong{color:#49398f}
.scope-note{font-size:13px!important;color:#77717f!important;margin:12px 0 0!important}
.story-section h3.minor{font-size:18px;margin:36px 0 10px}
.who{padding-left:20px}.who li{margin-bottom:8px}
.dec-part{margin:0 0 12px!important}.dec-part b{color:#1c1b1e}
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:30px 0 0;align-items:start}
.trio figure{margin:0}.trio figcaption{font-size:13px}
.trio-cap{font-size:13px!important;color:#77717f!important;margin:12px 0 30px!important}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px;margin:22px 0 10px}
.stats b{display:block;font-size:40px;letter-spacing:-.04em;font-weight:500;color:#49398f;line-height:1.1}
.stats span{display:block;font-size:14px;line-height:1.55;color:#55515d;margin-top:6px}
.sketches{display:grid;grid-template-columns:1fr 1fr;gap:22px 18px;margin:28px 0 0}.sketches figure{margin:0}.sketches figure:last-child{grid-column:1/-1}.sketches figcaption{font-size:13px}
.pair2{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:18px 0 26px}.pair2 figure{margin:0}.pair-lbl{font-family:var(--case-mono);font-size:11px;letter-spacing:.06em;text-transform:uppercase;color:#7a7186;margin-bottom:10px}
.refl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;margin-top:16px}
.refl h3{font-family:var(--case-mono);font-weight:500;font-size:11px!important;letter-spacing:.07em;text-transform:uppercase;color:#35323d;margin:0 0 8px!important}
.refl p{margin:0;font-size:15px;line-height:1.65;color:#55515d}
@media(min-width:1200px){.story-section figure.bleed{width:calc(100% + 130px)}}@media(min-width:1380px){.story-section figure.bleed{width:calc(100% + 250px)}}
@media(max-width:900px){.arc{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:18px}.arc li:nth-child(2)::after{display:none}}
@media(max-width:700px){.case-hero .meta.meta-6,.stats,.refl{grid-template-columns:1fr;gap:20px}.trio{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;padding-bottom:8px}.trio>figure{flex:0 0 72%;scroll-snap-align:start}.sketches,.pair2{grid-template-columns:1fr}.arc{grid-template-columns:1fr}.arc li::after{display:none}}
</style>'''
s = re.sub(r'<style id="fb-rebuild">.*?</style>', '', s, flags=re.S)
s = s.replace('</head>', CSS + '</head>', 1)
s = s.replace('content="FloBrain: Serina Zou', 'content="FloBrain: Serina Zou', 1)
PAGE.write_text(s)
text = re.sub(r'<(script|style|svg)[\s\S]*?</\1>', '', s)
text = re.sub(r'<[^>]+>', ' ', text)
print("em dashes in visible text:", text.count('—'))
print("bytes", len(s))

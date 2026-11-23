#!/usr/bin/env python3
"""Build the arXiv Check checkmark-and-status mockup.

Writes checkmark-status.html: arXiv Check's To-Do Queue with one submission
open in the editor, as the tool is today, with only the checkmark messaging
changed. Beside each checkmark it shows the status and what the status means
for the next announcement, and pressing the checkmark shows a toast that says
the status has not changed.

The markup copies the live tool's elements and classes (from a page saved in
a browser, November 2026), and check.css is the live tool's stylesheet, so the
copy looks like the tool. check.css holds only the rules this page uses: the
rest, including styles for parts of the tool this page does not show, was
removed. A rule the page needs later is copied from the live tool, never the
whole stylesheet. Every paper, person, address and ID is made up:
names from mockups/NAMES.md, submission IDs above 9,000,000, addresses at
example.org. Comments and warnings that would show how a submission is judged
are placeholders.

Run it after changing anything here:

    python3 mockups/internal/arxiv-check/checkmark-status/build.py
"""
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICONS = json.loads((HERE / "icons.json").read_text())
YOU = "Lena Hartmann"


def esc(s):
    return html.escape(str(s), quote=True)


def icon(name, cls="", label=None, hidden=False, style=None):
    """An inline icon, drawn from the sprite at the top of the page."""
    vb = ICONS[name][0]
    a = f' class="{cls}"' if cls else ""
    a += f' aria-label="{esc(label)}"' if label else ' aria-hidden="true"'
    if hidden:
        a += ' style="visibility: hidden;"'
    elif style:
        a += f' style="{style}"'
    return (f'<svg stroke="currentColor" fill="currentColor" stroke-width="0" viewBox="{vb}"{a}'
            f' height="1em" width="1em"><use href="#ic-{name}"></use></svg>')


def sprite():
    syms = "".join(f'<symbol id="ic-{n}" viewBox="{vb}">{inner}</symbol>' for n, (vb, inner) in ICONS.items())
    return f'<svg aria-hidden="true" style="position:absolute;width:0;height:0;overflow:hidden">{syms}</svg>'


# ── Made-up data ────────────────────────────────────────────────────────────

CATS = {
    "cs.MA": "Multiagent Systems", "eess.SY": "Systems and Control", "math.OC": "Optimization and Control",
    "cs.RO": "Robotics", "cs.AI": "Artificial Intelligence", "cs.GT": "Computer Science and Game Theory",
    "econ.TH": "Theoretical Economics", "cs.LG": "Machine Learning", "physics.app-ph": "Applied Physics",
    "cs.NE": "Neural and Evolutionary Computing", "cs.SY": "Systems and Control",
}

# Status codes: scheduled, held-mod, held-admin-reject, held-admin-other.
STATUS = {
    "scheduled": dict(css="scheduled", icon="status-scheduled", span="status-scheduled-auto",
                      rich="Scheduled for announcement", radio="scheduled-auto"),
    "held-mod": dict(css="held-mod", icon="status-held-mod", span="status-held-mod-discussion",
                     rich="Held for <b>Moderation</b>", radio="held-mod-discussion"),
    "held-admin-reject": dict(css="held-admin", icon="status-held-admin", span="status-held-admin-reject",
                              rich="Held for <b>Editor rejection</b>", radio="held-admin-reject"),
    "held-admin-other": dict(css="held-admin", icon="status-held-admin", span="status-held-admin-other",
                             rich="Held for <b>Editor - other issue</b>", radio="held-admin-other"),
}

# The proposal: what each status means for the next announcement, beside the
# checkmark. One sentence per status; the same words everywhere.
MEANING = {
    "scheduled": "Will be in the next announcement",
    "held-mod": "Will not be announced until the hold is released",
    "held-admin-reject": "Will not be announced while the editors have it",
    "held-admin-other": "Will not be announced while the editors have it",
}
NO_PRIMARY_MEANING = "Cannot be announced without a primary category"
# In a queue row there is room for one short line under the checkmark.
# The line breaks in a fixed place, so the note fits the narrow column without
# moving the counts beside it.
SHORT = {"scheduled": "Will be<br>announced", "held-mod": "Will not be<br>announced",
         "held-admin-reject": "Will not be<br>announced", "held-admin-other": "Will not be<br>announced"}

# Moderator rows: (name, article viewed, checkmarked, viewed).
SUBS = [
    dict(id="9104582", when="11/17/26, 2:04 PM",
         title="Decentralized Charging Schedules for Electric Bus Fleets with Multi-Agent Reinforcement Learning",
         authors=["Ingrid Solheim", "Omari Kipruto", "Nadia Rahimi", "Bastien Carrigou"],
         comment="14 pages, 6 figures",
         abstract="Electric bus fleets recharge at a small number of depot chargers, and a schedule that is good for one bus is often bad for the fleet. We model each bus as an agent that bids for charging slots, and train the agents with multi-agent reinforcement learning under a shared energy budget. On simulated timetables for three mid-sized cities, the learned schedules cut peak grid load by 18% and missed no departures. We release the simulator and the trained policies, and we report the cases where the learned schedules do worse than a hand-tuned rule.",
         primary="cs.MA", secondary=["eess.SY", "math.OC"], proposals=[],
         scores=[("cs.MA", "0.64"), ("eess.SY", "0.41"), ("math.OC", "0.22"), ("cs.LG", "0.09")],
         status="held-mod", mine=False,
         mods=[("cs.MA", [(YOU, 0, 0, 1), ("Jonas Brekke", 0, 0, 1)]),
               ("eess.SY", [("Priya Raghunathan", 1, 1, 1)]),
               ("math.OC", [("Matthias Lindgaard", 0, 0, 0)])],
         viewers=3, article=1, log=[("Priya Raghunathan", "11/18/26 9:12 AM"), ("Jonas Brekke", "11/18/26 4:40 PM")]),
    dict(id="9104617", when="11/17/26, 6:51 PM",
         title="Emergent Communication Protocols in Cooperative Warehouse Robots",
         authors=["Yuna Seo", "Henrik Saltvedt"], comment="9 pages, 4 figures",
         abstract="Robots that share a warehouse floor must agree on who moves first at every crossing. We let teams of simulated robots learn a discrete signalling protocol from scratch and study what the signals come to mean. The learned protocols resolve crossings 31% faster than a fixed right-of-way rule, and the meaning of each signal stays stable when the team grows from four robots to sixteen.",
         primary="cs.MA", secondary=["cs.RO"], proposals=[],
         scores=[("cs.MA", "0.58"), ("cs.RO", "0.47"), ("cs.AI", "0.12")],
         status="scheduled", mine=False,
         mods=[("cs.MA", [(YOU, 0, 0, 0), ("Jonas Brekke", 1, 0, 1)]),
               ("cs.RO", [("Saskia Vermeulen-Ruiz", 1, 1, 1)])],
         viewers=2, article=1, log=[("Saskia Vermeulen-Ruiz", "11/18/26 11:05 AM")]),
    dict(id="9104653", when="11/18/26, 8:17 AM",
         title="Thermal Limits of Passive Cooling for Rooftop Battery Storage in Microgrids",
         authors=["Leandro Bettencourt", "Chiamaka Ezeobi"], comment="11 pages",
         abstract="Rooftop battery banks in community microgrids are often cooled only by airflow, which limits how hard they can be charged on hot days. We measure cell temperatures in two installations over one summer and fit a thermal model that predicts when passive cooling stops being enough. A dispatch rule that uses the model keeps every cell below its rated temperature while giving up less than 4% of stored energy.",
         primary=None, secondary=[], proposals=["eess.SY", "cs.MA"],
         scores=[("eess.SY", "0.52"), ("physics.app-ph", "0.31"), ("cs.MA", "0.13")],
         status="held-mod", mine=False,
         mods=[("eess.SY", [("Priya Raghunathan", 0, 0, 1)]),
               ("cs.MA", [(YOU, 0, 0, 0), ("Jonas Brekke", 0, 0, 0)])],
         viewers=1, article=0, log=[("Priya Raghunathan", "11/18/26 2:30 PM")]),
    dict(id="9104701", when="11/18/26, 1:42 PM",
         title="Benchmarks for Multi-Agent Negotiation: A Survey",
         authors=["Teodor Vasilache"], comment="38 pages",
         abstract="We collect the benchmarks that have been used to evaluate automated negotiation between agents and compare what each one measures. We group them by the kind of negotiation they model, the information each agent has, and how they score an outcome, and we list the questions that no current benchmark can answer.",
         primary="cs.MA", secondary=["cs.AI"], proposals=[],
         scores=[("cs.MA", "0.61"), ("cs.AI", "0.44"), ("cs.GT", "0.20")],
         status="held-admin-reject", mine=False,
         mods=[("cs.MA", [(YOU, 0, 0, 1), ("Jonas Brekke", 1, 1, 1)]),
               ("cs.AI", [("Anika Holmberg", 0, 0, 1)])],
         viewers=3, article=1, log=[("Jonas Brekke", "11/19/26 10:02 AM"), ("Anika Holmberg", "11/19/26 1:15 PM")]),
    dict(id="9104722", when="11/19/26, 9:33 AM",
         title="Consensus Under Communication Delays in Swarms of Underwater Gliders",
         authors=["Mei-Ling Chou", "Arvid Hellqvist", "Kwame Asante"], comment="16 pages, 7 figures",
         abstract="Underwater gliders can only exchange messages when they surface, so a swarm must agree on a plan with delays of hours between rounds. We give a consensus protocol that tolerates these delays and prove that it converges when each glider surfaces at least once in every window of fixed length. Field trials with six gliders reached agreement on a survey pattern within four surfacing cycles.",
         primary="cs.MA", secondary=["cs.RO", "eess.SY"], proposals=[],
         scores=[("cs.MA", "0.55"), ("cs.RO", "0.49"), ("eess.SY", "0.30")],
         status="scheduled", mine=True,
         mods=[("cs.MA", [(YOU, 1, 1, 1), ("Jonas Brekke", 0, 0, 1)]),
               ("cs.RO", [("Saskia Vermeulen-Ruiz", 1, 1, 1)]),
               ("eess.SY", [("Priya Raghunathan", 0, 0, 0)])],
         viewers=3, article=2, log=[("Saskia Vermeulen-Ruiz", "11/19/26 3:48 PM")]),
    dict(id="9104760", when="11/19/26, 4:05 PM",
         title="Learning Fair Allocation Rules for Shared Electric Scooters",
         authors=["Paloma Iriarte", "Rui Takamatsu"], comment="12 pages, 5 figures",
         abstract="Operators of shared electric scooters decide each night where to place their fleet, and the usual rules favor the neighborhoods that already ride the most. We learn placement rules that trade revenue against a fairness target set by the city, and show how the trade-off changes with the size of the fleet. In data from one city, a 5% loss in revenue doubles the number of trips that start in the least-served districts.",
         primary="cs.MA", secondary=["cs.GT", "econ.TH"], proposals=[],
         scores=[("cs.MA", "0.48"), ("cs.GT", "0.46"), ("econ.TH", "0.27")],
         status="held-mod", mine=True,
         mods=[("cs.MA", [(YOU, 1, 1, 1), ("Jonas Brekke", 0, 0, 0)]),
               ("cs.GT", [("Kenji Morikawa", 0, 0, 0)]),
               ("econ.TH", [("Natalia Ostrowicz", 0, 0, 0)])],
         viewers=1, article=1, log=[(YOU, "11/20/26 10:21 AM")]),
]


def checks(s):
    """How many moderators have checkmarked it, you included."""
    return sum(m[2] for _, ms in s["mods"] for m in ms)


def email(name):
    first, *rest = name.lower().replace("-", "").split()
    return f"{first[0]}{rest[-1] if rest else first}@example.org"


def short(title):
    return title if len(title) <= 25 else title[:25] + "…"


# ── Shared pieces ───────────────────────────────────────────────────────────

def statusicon(st):
    c = STATUS[st]["css"]
    label = {"scheduled": "Scheduled for announcement", "held-mod": "Held for Moderation"}.get(st, "Held for the Editors")
    return icon(STATUS[st]["icon"], f"statusicon status-{c} ", label=label)


def status_summary(st):
    d = STATUS[st]
    return (f'<div id="status-summary"><span>{statusicon(st)}'
            f'<span id="{d["span"]}">{d["rich"]}</span></span></div>')


def checkoff(s, where):
    """The checkmark: a checkbox and its label, as the live tool draws it.
    where is "row" or "editor"."""
    n = checks(s)
    mine = s["mine"]
    sid = f'check-{s["id"]}' + ("-editor" if where == "editor" else "")
    cls = "checkoff align-self-center mr-3" if where == "editor" else "checkoff "
    msg = f'Uncheckmark "{short(s["title"])}"' if mine else f'Checkmark "{short(s["title"])}"'
    count_label = "No one has checkmarked" if n == 0 else f"{n} checkmarked"
    desc = f' aria-describedby="status-note-{s["id"]}-{where}"'
    return (f'<div class="{cls}" data-check="{s["id"]}">'
            f'<input id="{sid}" type="checkbox"{" checked" if mine else ""}{desc}>'
            f'<label for="{sid}" id="{sid}-lbl" class="{"checked" if mine else ""}">'
            f'<span class="sr-only">{esc(msg)}</span>'
            f'<span role="img" aria-label="{count_label}" class="activity-bug {" zero" if n == 0 else ""} badge-pill badge badge-light">{n}</span>'
            f'{icon("check-circle" if mine else "circle", "checkoff-icon")}'
            f'</label></div>')


def status_note(s, where):
    """The proposal: the status beside the checkmark, and what it means for
    the next announcement."""
    st = s["status"]
    if where == "row":
        # The row already shows the status icon at its start; beside the
        # checkmark it says only whether the submission will be announced.
        return (f'<div class="status-note status-note-row status-{STATUS[st]["css"]}" id="status-note-{s["id"]}-row" data-note="{s["id"]}">'
                f'{statusicon(st)} <span class="status-note-meaning">{SHORT[st]}</span></div>')
    meaning = NO_PRIMARY_MEANING if (st == "held-mod" and not s["primary"]) else MEANING[st]
    return (f'<div class="status-note status-note-editor status-{STATUS[st]["css"]}" id="status-note-{s["id"]}-editor" data-note="{s["id"]}">'
            f'<span class="status-note-name">{statusicon(st)} {STATUS[st]["rich"]}</span>'
            f'<span class="status-note-meaning">{meaning}</span></div>')


def bugs(s, team=False):
    v, a, c = s["viewers"], s["article"], len(s["log"])
    article = ("No one has viewed the article" if a == 0 else
               "1 user has viewed the article" if a == 1 else f"{a} users have viewed the article")
    return (f'<span role="img" aria-label="{v} viewers" class="activity-bug  badge-pill{" team" if team else ""} badge badge-dark">{icon("eye")}{v}</span>'
            f'<span role="img" aria-label="{article}" class="activity-bug {" zero" if a == 0 else ""} badge-pill badge badge-light">{icon("file")}{a}</span>'
            f'<span role="img" aria-label="{c} comment{"" if c == 1 else "s"}" class="activity-bug  badge-pill badge badge-light">{icon("comment")}{c}</span>')


def locks(cls):
    return (f'<ul class="locks-display {cls}" role="group" aria-label="Users who have locked this submission for editing">'
            f'<li class="lock-display "><span class="lock-icon flip-h">{icon("lock")}</span>'
            f'<span class="lock-display-msg">You</span></li></ul>')


def authors(s):
    out = []
    for i, a in enumerate(s["authors"]):
        if i == 0:
            out.append(f'<li><span class="submitter"><span>{icon("submitter", label="Submitter")}<span>{esc(a)}</span></span></span></li>')
        else:
            out.append(f'<li><span>{esc(a)}</span></li>')
    return f'<div class="author-wrap"><ul class="authors" aria-label="authors" role="group">{"".join(out)}</ul></div>'


def category_summary(s, label="Categories and Proposals"):
    cats = [f'<li><b>{s["primary"]}</b></li>' if s["primary"] else '<li><b>No Primary</b></li>']
    cats += [f'<li>{c}</li>' for c in s["secondary"]]
    props = "".join(f'<li><b>{c}</b></li>' for c in s["proposals"])
    return (f'<ul class="category-summary" aria-label="{label}" role="group">'
            f'<li><ul class="category-list">{"".join(cats)}</ul></li>'
            + (f'<li><ul class="proposal-list">{props}</ul></li>' if props else "") + '</ul>')


# ── The queue ───────────────────────────────────────────────────────────────

def header():
    return f'''<header id="universal-admin-header" role="navigation" class="navbar navbar-expand-lg navbar-light">
  <a class="app-brand navbar-brand" href="#"><span class="sr-only">arXiv Check</span><img src="check-logotype.png" class="app-logo" alt="arXiv Check"></a>
  <button aria-controls="universal-admin-nav" type="button" aria-label="Toggle navigation" class="navbar-toggler collapsed"><span class="navbar-toggler-icon"></span></button>
  <div class="navbar-collapse collapse" id="universal-admin-nav">
    <div class="ml-3 mr-auto justify-content-center navbar-nav" style="gap: 1rem;">
      <a class="active" href="#" aria-current="page"><div class="nav-link active">To-Do Queue</div></a>
      <div class="nav-item dropdown"><a aria-haspopup="true" aria-expanded="false" id="sharednav-section-1" href="#" class="dropdown-toggle nav-link" role="button">Resources</a></div>
      <a href="#" class="nav-link">User Guide</a>
      <a href="#" class="nav-link">Give Feedback</a>
    </div>
    <div class="navbar-nav"><a href="#" class="nav-link">What’s New</a></div>
    <div id="account-menu"><div class="dropdown">
      <button aria-haspopup="true" aria-expanded="false" id="account-menu-toggle" type="button" class="no-caret dropdown-toggle btn btn-link">
        <div class="d-inline-flex align-items-center">{YOU}{icon("user-circle", "ml-1 mt-0")}</div>
      </button>
    </div></div>
  </div>
</header>'''


def queue_header():
    filters = [("ppsl-filter", "Proposal"), ("any_cat-filter", "Category"), ("type-filter", "Type"),
               ("status-filter", "Status"), ("checked-filter", "Checkmarked By")]
    f = "".join(f'<div role="menu" class="queuefilter dropdown btn-group"><button aria-haspopup="true" aria-expanded="false" id="{i}" type="button" class="dropdown-toggle btn btn-link btn-sm">{t}</button></div>' for i, t in filters)
    return (f'<header id="queue-header" class="d-md-flex justify-content-between align-items-top">'
            f'<div><span id="queue_count">{len(SUBS)} submissions</span></div>'
            f'<div><div class="d-flex justify-content-end">{f}</div></div></header>')


def pagers(sort):
    ul = (f'<ul aria-label="Page navigation" role="navigation" class="d-flex justify-content-center mb-3 pagination">'
          f'<li class="pgr pgr-prev page-item disabled"><span class="page-link" disabled=""><span aria-hidden="true"><span class="sr-only">Previous Page</span>{icon("angle-left")}</span><span class="sr-only">Previous</span></span></li>'
          f'<li class="pgr page-item active"><span class="page-link">1<span class="sr-only">(current)</span></span></li>'
          f'<li class="pgr pgr-next page-item disabled"><span class="page-link" disabled=""><span aria-hidden="true"><span class="sr-only">Next Page</span>{icon("angle-right")}</span><span class="sr-only">Next</span></span></li></ul>')
    ctrls = (f'<div class="sort-ctrls"><div role="menu" class="mr-2 dropdown btn-group"><button aria-haspopup="true" aria-expanded="false" id="queue-sort-dropdown" type="button" class="dropdown-toggle btn btn-sort btn-sm">Sort by: Priority Score</button></div>'
             f'<div role="group" class="btn-group btn-group-toggle"><label aria-label="High-Low" class="btn active btn-sort btn-sm"><input name="reverse" type="radio" autocomplete="off" value="forward" checked="">{icon("sort-down")}</label>'
             f'<label aria-label="Low-High" class="btn btn-sort btn-sm"><input name="reverse" type="radio" autocomplete="off" value="reversed">{icon("sort-up")}</label></div></div>') if sort else ""
    return f'<div class="pagers-row{" with-sort-ctrls" if sort else ""} row"><div class="col-pagers col">{ul}</div>{ctrls}</div>'


def row(s, selected):
    st = s["status"]
    t = esc(s["title"])
    scores = "".join(f'<li>{c}<small>{v}</small></li>' for c, v in s["scores"])
    note = status_note(s, "row")
    return f'''<li aria-labelledby="header-{s["id"]}" class="submission{" selected" if selected else ""} card" data-sub="{s["id"]}" data-status="{st}" data-primary="{1 if s["primary"] else 0}">
  <div class="card-horizontal">
    <div class="has-edge status-{STATUS[st]["css"]} card-header">
      <div class="no-gutters row">
        <div id="header-{s["id"]}" class="header-mainline col"><span class="submission-type-badge sub-type-new badge">new</span><span class="submission-id">{s["id"]}</span></div>
        <div class="col-break"></div>
        <div class="header-date col"><span class="submit_time">{s["when"]}</span></div>
        <div class="header-buttons col">{statusicon(st)}<span><button aria-label="Score details for &quot;{t}&quot;" type="button" class="text-secondary btn btn-link btn-sm">{icon("score-details")}</button></span><span><a href="#" aria-label="Article PDF for &quot;{t}&quot; (opens in new window)" class="view-article btn btn-link">{icon("file-pdf")}</a></span></div>
      </div>
    </div>
    <div class="card-body">
      <h2 class="h5 submission-title"><span>{t}</span></h2>
      {authors(s)}
      <div class="categories-classifier-wrap">{category_summary(s)}<ul class="classifier" aria-label="Classifier Scores" role="group">{scores}</ul></div>
      <a href="?id={s["id"]}" class="edit-submission btn btn-secondary btn-block" data-open="{s["id"]}"><span class="sr-only">Edit "{t}"</span></a>
    </div>
    <div class="undifferentiated card-footer">
      <div class="edit-single-contain"><a href="#" class="edit-submission-single btn btn-secondary btn-block">{icon("external-link")}<span class="sr-only">Edit "{t}" in a new window</span></a></div>
      <div class="activity-row row no-gutters">
        <div class="col"><div class="lock-slot-sm">{locks("mr-2 d-md-none") if selected else ""}</div></div>
        <div class="col-auto"><div class="activity-bugs ">{bugs(s)}</div></div>
        <div class="activity-rh col">{checkoff(s, "row")}{note}<div class="lock-slot">{locks("d-none d-md-block") if selected else ""}</div></div>
      </div>
    </div>
  </div>
</li>'''


# ── The editor ──────────────────────────────────────────────────────────────

def sidebar_panel(title, body):
    pid = title.replace(" ", "-") + "-panel"
    return f'''<div class="sidebar-panel-wrap">
  <div class="align-items-baseline row"><div class="col-12"><h3 class="sidebar-header h6"><button aria-expanded="true" aria-controls="{pid}" type="button" class="text-left btn btn-link btn-block">{icon("caret-down")}{title}</button></h3></div></div>
  <div class="sidebar-panel-inner collapse show" id="{pid}">{body}</div>
</div>'''


def moderators(s):
    cats = []
    for cat, ms in s["mods"]:
        proposal = cat in s["proposals"]
        lis = []
        for name, art, chk, view in ms:
            acts = (icon("file", "mod-activity-icon", label="Article viewed by this moderator") if art else icon("file", "mod-activity-icon", hidden=True)) + \
                   (icon("user-check", "mod-activity-icon", label="Checkmarked by this moderator") if chk else icon("user-check", "mod-activity-icon", hidden=True)) + \
                   (icon("eye", "mod-activity-icon", label="Viewed by this moderator") if view else icon("eye", "mod-activity-icon", hidden=True))
            lis.append(f'<li class="list-inline-item d-block"><div class="mod-activity ">{acts}</div><a href="mailto:{email(name)}">{esc(name)}</a></li>')
        badge = f'<span class="badge badge-light">{len(ms)}</span>' + ('<span class="text-muted ml-1">Proposal</span>' if proposal else "")
        cats.append(f'''<li class="mt-3">
  <div class="align-items-baseline mb-1 row"><header class="col"><h4 class="h6 {"" if proposal else "font-weight-bold"}">{cat}<small class="ml-2">{badge}</small></h4></header>
  <div class="col-auto"><button aria-label="Copy {cat} emails" title="Copy {cat} emails" type="button" class="btn btn-outline-primary btn-sm">{icon("envelope")}</button></div></div>
  <ul class="list-inline">{"".join(lis)}</ul>
</li>''')
    return (f'<div class="moderators-panel card"><div class="card-body"><div class="small">'
            f'<button aria-label="Copy all" title="Copy all" type="button" class="btn btn-outline-primary btn-sm">{icon("envelope")}Copy all</button>'
            f'<ul id="related-mods-cats" class="list-unstyled mb-0">{"".join(cats)}'
            f'<div id="mod-activity-bg"><span class="activity-col-bg"></span><span class="activity-col-bg"></span><span class="activity-col-bg"></span></div></ul>'
            f'</div></div></div>')


def panel(key, title, open_, summary, body):
    caret = icon("caret-down" if open_ else "caret-right", "mr-1 small")
    return f'''<div class="panel-wrap panel-{key}-wrap card border-light">
  <div class="panel-header card-header"><button aria-expanded="{"true" if open_ else "false"}" aria-controls="panel-{key}" type="button" class="panel-toggle-btn btn btn-primary btn-block"><h3 class="panel-toggle mb-0 h6">{caret}{title}</h3>{f'<div class="panel-summary text-truncate">{summary}</div>' if summary else ""}</button></div>
  <div class="panel-body card-body"><div id="panel-{key}" class="panel-inner collapse{" show" if open_ else ""}">{body}</div></div>
</div>'''


def pill(cat, suffix, caption=None, buttons="", disable=False):
    cid = f'cat-{cat.replace(".", "_")}-{suffix}'
    cap = f"<small>{caption}</small>" if caption else ""
    cls = "category-pill" + (" proposal" if caption == "Proposal" else "") + (" disable" if disable else "") + (" has-caption" if caption else "") + " badge badge-pill badge-light"
    return (f'<span role="group" aria-labelledby="{cid}" class="{cls}"><span id="{cid}" class="cat-label">{cat}'
            f'<span class="sr-only">{CATS.get(cat, cat)}</span>{cap}</span>{buttons}</span>')


def categories_body(s):
    b2 = lambda: '<button aria-label="Propose as primary" type="button" class="btn btn-outline-secondary btn-sm">1</button><button aria-label="Propose as secondary" type="button" class="btn btn-outline-secondary btn-sm">2</button>'
    prim = (pill(s["primary"], "1", buttons=f'<button aria-label="Reject category" type="button" class="btn btn-outline-secondary btn-sm">{icon("times")}</button>'
                 '<button aria-label="Reject category as primary; move to secondary" type="button" class="btn btn-outline-secondary btn-sm">2!</button>')
            if s["primary"] else "")
    secs = "".join(pill(c, "2", buttons=f'<button aria-label="Reject category" type="button" class="btn btn-outline-secondary btn-sm">{icon("times")}</button>') for c in s["secondary"])
    props = "".join(pill(c, "p-1", caption="Proposal") for c in s["proposals"])
    used = {s["primary"], *s["secondary"], *s["proposals"]}
    scores = "".join(pill(c, "s-1", caption=v, disable=c in used, buttons="" if c in used else b2()) for c, v in s["scores"])
    select = lambda which: (f'<div class="cats-select cats-{which}ary"><select class="form-control mockup-select" aria-label="Propose new {"primary" if which == "1" else "secondary"} category">'
                            f'<option>Propose new...</option></select></div>')
    return f'''<div class="clearfix"><a class="float-right mb-2" href="#">Explore Categories</a></div>
<div class="panel category-panel bordered card">
  <div id="cats-current-1ary" class="cats-current cats-1ary" role="group" aria-labelledby="cats-current-1ary-header"><h4 id="cats-current-1ary-header" class=" h6">Primary</h4>{prim or "<b>No Primary</b>"}</div>
  <div id="cats-current-2ary" class="cats-current cats-2ary" role="group" aria-labelledby="cats-current-2ary-header"><h4 id="cats-current-2ary-header" class=" h6">Secondary</h4><span class="pillset">{secs}</span></div>
  <div id="cats-proposed-1ary" class="cats-proposed cats-1ary pillset" role="group" aria-label="Primary Proposals">{props}</div>
  <div id="cats-proposed-2ary" class="cats-proposed cats-2ary pillset" role="group" aria-label="Secondary Proposals"></div>
  {select("1")}{select("2")}
</div>
<div id="cats-scores"><h4 class=" h6">Classifier Scores</h4><div class="classifier pillset" aria-label="Classifier Scores" role="group">{scores}</div></div>'''


def log_body(s):
    entries = "".join(f'<div class="logentry list-group-item"><strong class="logname">{esc(n)}</strong> <small class="logdate text-muted">{d}</small>'
                      f'<div class="comment-body"><p>Comment will display here.</p></div></div>' for n, d in s["log"])
    return f'''<div class="panel activity-panel card">
  <form class="m-2"><div class="custom-control custom-switch custom-control-inline"><input type="checkbox" id="newest-first" class="custom-control-input"><label title="" for="newest-first" class="custom-control-label">Newest on top</label></div></form>
  <div id="log" class="list-group list-group-flush">{entries}</div>
  <div id="new-comment-control" class="form-group"><label class="form-label" for="new-comment">New comment</label><textarea id="new-comment" class="form-control"></textarea></div>
</div>'''


def status_body(s):
    st = s["status"]
    def radio(code, label_html, outline):
        d = STATUS[code]
        on = code == st
        disabled = code == "scheduled" and not s["primary"]
        return (f'<label id="{d["radio"]}" class="status-radio btn{" active" if on else ""}{" disabled" if disabled else ""} btn-outline-{outline}">'
                f'<input name="sub-status" type="radio" autocomplete="off" value="{code}"{" checked" if on else ""}{" disabled" if disabled else ""}>'
                f'<span class="status-radio-label">{label_html}</span></label>')
    noprim = ('<p class="disabled-feedback text-muted">Submission can\'t be released without a primary category.</p>'
              if not s["primary"] else "")
    return f'''<div class="panel status-panel  card"><div class="card-body"><form novalidate="" class="was-validated"><div class="row">
  <div class="col-lg-3 mb-3"><h4 class=" h6">{icon("status-scheduled", "statusicon status-scheduled ")} Scheduled</h4>{radio("scheduled", '<span class="sr-only">Release</span>for announcement', "scheduled")}{noprim}</div>
  <div class="col-lg-3 mb-3"><h4 class=" h6">{icon("status-held-mod", "statusicon status-held-mod ")} Hold for Moderators</h4>{radio("held-mod", "for moderation", "held-mod")}</div>
  <div class="col-lg-6"><h4 class=" h6">{icon("status-held-admin", "statusicon status-held-admin ")} Send to Editors</h4><div role="group" class="btn-group">{radio("held-admin-reject", '<span class="sr-only">Send to Editors</span>for rejection', "held-admin")}{radio("held-admin-other", '<span class="sr-only">Send to Editors</span>for other issue', "held-admin")}</div></div>
</div></form></div></div>'''


def dialog(s, i):
    t = esc(s["title"])
    n = len(SUBS)
    note = status_note(s, "editor")
    summary_card = f'''<div class="admin-summary card"><div class="card-body">
  <span class="submission-type-badge sub-type-new badge">new</span><span class="submission-id">{s["id"]}</span>
  <button aria-label="Copy submission link" title="Copy submission link" type="button" class="btn btn-outline-primary btn-sm" style="margin-left: 5px;">{icon("clipboard")}Copy URL</button><br>
  <span class="submit_time">{s["when"]} EST</span>
  <ul class="summary-list"><li>{category_summary(s, "Categories")}</li><li>{status_summary(s["status"])}</li></ul>
  <div class="d-flex justify-content-between justify-content-md-start flex-wrap" style="gap: 0.25rem; line-height: normal;">{bugs(s, team=True)}</div>
</div></div>'''
    submitter = f'''<div class="submitter-panel card"><div class="card-body">
  <span class="submitter"><span>{icon("submitter", label="Submitter")}<span>{esc(s["authors"][0])}</span></span></span><br>
  <div class="small"><div class="active-subs"><span id="active-subs-headline">1 active submission</span><ul class="active-subs-links list-unstyled ml-3 mb-1" aria-labelledby="active-subs-headline"><li>submit/{s["id"]}</li></ul></div>
  <div class="basic-history">2 owned, 0 rejected</div></div>
</div></div>'''
    sub_panel = f'''<div class="panel submission-basic-panel  card"><div class="card-body">
  <h2 class="h5 submission-title"><span>{t}</span></h2>
  {authors(s)}
  <div id="submission-details"><div id="subinfo-submitter_comments" class="no-gutters flex-nowrap row"><div class="detail-label col-sm-2 col-3">Comment:</div><div class="col-sm-10 col-9">{s["comment"]}</div></div></div>
  <button aria-expanded="false" type="button" class="btn btn-link">{icon("caret-right")}Abstract</button>
  <span><a href="#" aria-label="Article PDF for &quot;{t}&quot; (opens in new window)" class="view-article btn btn-link">{icon("file-pdf", "mr-1")}Article</a></span>
  <p class="abstract"><span>{esc(s["abstract"])}</span><button class="btn btn-link corner-expand">[expand]</button></p>
</div></div>'''
    log_summary = f'<div id="activity-summary"><span class="activity-bug " role="img" aria-label="{len(s["log"])} entries">{icon("comment")}{len(s["log"])} entries</span></div>'
    return f'''<div class="modal-dialog admin-editor-dialog " data-sub="{s["id"]}">
<div class="modal-content">
  <div id="editor-header" class="shadow-sm editing-header modal-header" style="transition: background-color 0.3s;">
    <div class="d-flex align-items-center" style="gap: 0.5rem;">
      <div class="input-group"><div class="dropdown"><button aria-haspopup="true" aria-expanded="false" id="dropdown-basic" type="button" class="lock-state-button dropdown-toggle btn btn-success">{icon("edit")}Editing</button></div></div>
      <button aria-label="Refresh" type="button" class="text-nowrap btn btn-light">{icon("refresh")}Refresh</button>
    </div>
    <div class="d-flex align-items-center"><div id="current-queue" class="shaded-region"><div id="name-pos-progress">
      <div id="name-and-pos"><span id="current-queue-name">Todo Queue</span><span id="current-queue-position">{i + 1}/{n}</span></div>
      <div class="progress" style="height: 4px;"><div role="progressbar" class="progress-bar bg-primary" aria-valuenow="{i + 1}" aria-valuemin="0" aria-valuemax="{n}" style="width: {100 * (i + 1) / n:.3f}%;"><span class="sr-only">{i + 1}/{n}</span></div></div>
    </div></div></div>
    <div id="nav-buttons">
      {note}{checkoff(s, "editor")}
      <div id="nav-save-buttons" class="shaded-region with-header">
        <small id="save-buttons-header">{icon("save")}Save and</small>
        <button aria-label="Save and Edit Next" type="button" class="btn btn-primary" data-action="next">Edit Next{icon("angle-right")}</button>
        <button aria-label="Save and Close" type="button" class="btn btn-secondary" data-action="close">{icon("back", style="transform: scale(-1, 1);")}Back to Queue</button>
      </div>
      <button aria-label="Cancel" type="button" class="btn btn-light" data-action="cancel">{icon("times")}</button>
    </div>
  </div>
  <div class="modal-body" id="editor-body"><div class="container-fluid"><div class="row">
    <div id="editor-sidebar" class="col-md-3">
      <div class="sidebar-panel-inner"><div id="editor-info" class="sr-only">Editing new submission {s["id"]}</div>{summary_card}</div>
      {sidebar_panel("Submitter", submitter)}
      {sidebar_panel("Related Moderators", moderators(s))}
    </div>
    <div id="editor-main" class="col-md-9">
      {panel("submission", "Submission", True, "", sub_panel)}
      {panel("categories", "Categories", False, category_summary(s), categories_body(s))}
      {panel("log", "Activity Log", False, log_summary, log_body(s))}
      {panel("status", "Status", True, status_summary(s["status"]), status_body(s))}
    </div>
  </div></div></div>
</div>
</div>'''


# ── The page ────────────────────────────────────────────────────────────────

def page():
    first = SUBS[0]
    rows = "\n".join(row(s, i == 0) for i, s in enumerate(SUBS))
    templates = "\n".join(f'<template id="editor-{s["id"]}">{dialog(s, i)}</template>' for i, s in enumerate(SUBS))
    return f'''<!doctype html>
<!-- Mockup: arXiv Check with the status shown beside the checkmark. Moderators read a checkmark
     as "this will be announced". It is not: a checkmark says that one moderator has no more work
     to do on a submission for now, and only the status decides whether it is announced. The page
     is arXiv Check as it is today, with only these changes: beside each checkmark, the status and
     a line that says what it means for the next announcement; and a toast after the checkmark is
     pressed, saying that the status has not changed.
     Built by build.py from the live tool's markup and stylesheet (check.css, trimmed to the
     rules this page uses). The script
     (mockup.js) opens and closes the editor, presses the checkmark, chooses a status and
     opens or closes the panels; nothing is saved. ?id= opens another submission.
     Internal tools. Every paper, person, address and ID on this page is made up (mockups/NAMES.md).
     Do not edit this file by hand: change build.py and run it. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>arXiv Check - Todo: {first["id"]}</title>
<link rel="stylesheet" href="https://arxiv.github.io/design-system/docs/fonts.css">
<link rel="stylesheet" href="check.css">
<link rel="stylesheet" href="mockup.css">
</head>
<body class="modal-open" style="overflow: hidden;">
{sprite()}
<div id="root" aria-hidden="true">
<div id="toastarea" aria-live="polite"></div>
<button type="button" class="sr-only sr-only-focusable btn btn-primary">Skip to main content</button>
{header()}
<div id="wrapper" tabindex="-1" class="container-fluid"><div id="main-content" class="row"><section id="queue" class="col">
{queue_header()}
<div id="submission-list">
{pagers(True)}
<ul aria-label="Submissions">
{rows}
</ul>
{pagers(False)}
</div>
</section></div></div>
</div>
<div class="fade modal-backdrop show"></div>
<div role="dialog" aria-modal="true" class="fade modal-fullscreen-xl modal show" tabindex="-1" aria-labelledby="editor-info" style="display: block; padding-left: 0px;">
{dialog(first, 0)}
</div>
{templates}
<script src="mockup.js" defer></script>
</body>
</html>
'''


if __name__ == "__main__":
    (HERE / "checkmark-status.html").write_text(page(), encoding="utf-8")
    print("wrote checkmark-status.html")

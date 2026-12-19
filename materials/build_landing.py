#!/usr/bin/env python3
"""Write index.html for learn-explainable-ai-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("🙋", G, "Four people ask a loan model why. Sort their questions before any method: one decision or the whole model, and what the rules ask for.", ["Who asks", "Local and global", "The rules"], None),
 "a2": ("🔀", G, "Shuffle one column at a time and see what the model loses. Then rebuild the model without income and see what happens to the column most related to it.", ["Shuffling", "Related columns", "Ranking"], None),
 "a3": ("🧮", Y, "Exact Shapley values for one decision, from all 64 combinations. Change the comparison group and the reasons change.", ["Shapley values", "Comparison group", "Impossible applicants"], "the main exercise"),
 "a4": ("📈", Y, "The average curve as one column slides, and the individual curves it hides, including the points no real applicant could have.", ["Partial dependence", "Individual curves", "Extrapolation"], None),
 "a5": ("🎚️", O, "The smallest change that would flip a decline, and the applicants for whom no realistic change exists.", ["Counterfactuals", "Recourse", "The notice"], None),
 "a6": ("🔍", O, "Attention, written reasoning and model internals, explanations that can be gamed, and a review of an explanation vendor.", ["Language models", "Faithfulness", "Review"], "final review"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), []
SHORT = {"a1": "Who asks", "a2": "Importance", "a3": "Shapley values", "a4": "Partial dependence", "a5": "Counterfactuals", "a6": "LLMs and misleading"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"Session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "Explainable\nAI", "centerColor": "#2A2170", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    paths = "\n".join([
        path("🌱 New to explanations", [(f"S{i}", L[f"a{i}"]) for i in range(1, 7)], "in order, one or two a week"),
        path("⚖️ I review or sign off models", [("S1", L["a1"]), ("S3", L["a3"]), ("S5", L["a5"]), ("S6", L["a6"])], "who asks, reasons, recourse, the review"),
        path("🛠️ I build models", [("S2", L["a2"]), ("S3", L["a3"]), ("S4", L["a4"])], "importance, Shapley values, partial dependence"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Why a model said what it said, and when the explanation misleads: importance by shuffling, exact Shapley values, partial dependence, counterfactuals and explaining language models. Six hands-on sessions on a constructed lender.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Explainable AI with Phoebe">
<meta property="og:description" content="Why a model said what it said, and when the explanation misleads: importance by shuffling, exact Shapley values, partial dependence, counterfactuals and explaining language models. Six hands-on sessions on a constructed lender.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-explainable-ai-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-explainable-ai-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Explainable AI with Phoebe">
<meta name="twitter:description" content="Why a model said what it said, and when the explanation misleads: importance by shuffling, exact Shapley values, partial dependence, counterfactuals and explaining language models. Six hands-on sessions on a constructed lender.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-explainable-ai-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Explainable AI with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Data science</div>
    <h1>Explainable <span class="accent">AI</span></h1>
    <p class="sub">For analysts and data scientists who have to explain a model, and the risk, compliance and product people who receive the explanation. Learn why a model gave an output, compute the explanation yourself, and learn where it can mislead: related columns, the comparison group behind every reason, averages that hide groups, changes nobody can make, and written reasoning that does not match what drove the answer. Five sessions run on a live loan model of a constructed lender. No code needed.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="5">5</b><span>live exercises</span></div>
      <div class="stat"><b data-count="64">64</b><span>combinations, computed exactly</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🧾</h2>
      <p class="plede">Each session ends with one page for a model you work with. The worked example is Corbel Credit, a constructed small lender with 2,000 applicants and one loan model.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>building</span>
      <span><i style="background:#FB923C"></i>checked and explained</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Bring a model you build, review or are being sold, or use Corbel's.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The lender is made up, and the papers and the rules are real. Here is which is which.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Corbel Credit, its applicants, its two models and its vendor</td><td>Constructed for teaching, and labelled on the pages</td></tr>
      <tr><td>The starter: 2,000 applicants, a notice template and an explanation review</td><td>Yours to keep and change. The CSV file opens in any spreadsheet app and holds the same applicants as the exercises. <a href="https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter">Read the starter</a></td></tr>
      <tr><td>Results of the exercises</td><td>Calculated in your browser from the constructed applicants, and matched by a separate Python program. They show how the methods behave, not how any real lender or model performs. Nothing on these pages is legal advice</td></tr>
      <tr><td>The papers, US and EU rules, and the quotes</td><td>Read at the original source on 19 December 2026</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">All six sessions at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-explainable-ai-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Next: <a href="https://phoebefu6.github.io/learn-model-risk-with-phoebe/">Model Risk ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()

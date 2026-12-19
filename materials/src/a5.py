from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'


def slider(y, name, x0, x1, v0, v1, said):
    """one column moved alone: name, a track, where it starts, where it ends, the score it reaches"""
    d = 10 if x1 > x0 else -10
    return [label(170, y + 4, name, "L"), bar(260, y - 4, 260, 8, "tint"),
            dot(x0, y, 7, "soft"), dot(x1, y, 8, "mint"), arrow(x0 + d, y - 16, x1 - d, y - 16),
            label(x0, y + 24, v0, "S", "middle"), label(x1, y + 24, v1, "S", "middle"), label(546, y + 4, said, "S")]


def T(s):
    """score to y on the gauge in a5a: 70 at y=50, 6px a point"""
    return 50 + (70 - s) * 6


def can(y, said):
    return [bar(110, y + 4, 90, 8, "tint"), dot(150, y + 8, 6, "mint"), label(212, y + 12, said, "S")]


def fixed(y, said):
    return [brick(110, y, 70, 26, "soft"), label(192, y + 18, said, "S")]


def count(y, name, n, fill="soft"):
    w = round(n * 0.396, 1)
    return [label(470, y + 15, name, "S"), bar(590, y, w, 22, fill), label(round(596 + w), y + 15, str(n), "R" if fill == "mint" else "S")]


PAGE = dict(
 level=3, accent="change the decision", aud=["Analysts, data scientists, risk and compliance reviewers, product owners", "No code: the exercise runs in the page"],
 agenda=["The smallest change that flips a decision, changes a person can make, and the assumptions underneath", "Find what would change the decision"],
 desc="A counterfactual explanation answers the applicant's real question: what would have to be different for a yes? Find the smallest change for three declined applicants, keep only the changes a person can actually make, and add a \"what would change it\" line to the notice.",
 sub="The applicant from session 1 asked why they were declined instead of approved. Sessions 2 to 4 answered with columns, shares and curves. This session answers in the applicant's own terms: the smallest change that would turn the decline into an approval. Then it asks whether the applicant could ever make that change.",
 intro_h2="Where this session sits",
 intro="Session 4 found a step in Corbel's model: below one income line, high debt costs extra. This session asks what each declined applicant would need to change to cross the approval line at 60. The example is <strong>Corbel Credit, a constructed small lender</strong>; its applicants and its model are made up for teaching. The papers and rules quoted are real and were read on 19 December 2026. Nothing here is legal advice. A <strong>counterfactual</strong> is the smallest change to an applicant's columns that flips the decision. <strong>Recourse</strong> is a change the person can actually make.",
 win="You leave with a \"what would change it\" line for a decline notice that names a change the applicant can make, the limits you used to call it realistic, and the model version it came from.",
 parts=[
  dict(covers="the smallest change", h2="What is the smallest change that flips it?", mins=5,
   lede="Take one declined applicant. Move one column at a time, keep the other five as they applied, and stop at the first value that reaches 60. That value is a counterfactual. It answers \"what would have to be different?\" without opening the model.",
   fig=fig("a5a", 290, "Applicant 1262, score 54.1, declined. Three sliders, each moved alone. Income from 50k to 63k reaches a score of 60.3. Loan amount from 19k down to 15k reaches 61.6. Debt ratio from 35% down to 29% reaches 60.7. A gauge on the right shows the score at 54.1, under a dashed approval line at 60.", "three different single changes, each one just enough to cross 60", [
     person(40, 70, "mint"), label(62, 160, "Applicant 1262", "B", "middle"), label(62, 178, "score 54.1", "S", "middle"), label(62, 196, "declined", "R", "middle"),
     *slider(70, "Income", 347, 459, "50k", "63k", "alone: score 60.3"),
     *slider(140, "Loan amount", 416, 347, "19k", "15k", "alone: score 61.6"),
     *slider(210, "Debt ratio", 416, 354, "35%", "29%", "alone: score 60.7"),
     bar(770, T(70), 24, T(40) - T(70), "white"), bar(770, round(T(54.1), 1), 24, round(T(40) - T(54.1), 1), "soft"),
     line(758, T(60), 806, T(60), dash=True), label(752, T(60) + 4, "approve at 60", "S", "end"), label(752, round(T(54.1) + 4, 1), "54.1 now", "S", "end"),
     label(782, 38, "score", "S", "middle"),
     label(40, 280, "Constructed Corbel numbers, Model A. Each column is moved alone; the other five stay as applied.", "N")]),
   cards=[("live", "The smallest change", 3, "<p>Sandra Wachter, Brent Mittelstadt and Chris Russell proposed this kind of explanation in 2017. Counterfactual explanations \"describe the smallest change to the world that can be made to obtain a desirable outcome\". They argued that \"explanations can, in principle, be offered without opening the black box.\" You only need to ask the model for scores. For applicant 1262 in the figure, three different changes each reach 60 on their own.</p>"),
     ("live", "It answers the applicant's question", 3, "<p>Session 1 found that people ask why this happened <em>instead of</em> something else. The applicant asks why they were declined instead of approved. A counterfactual answers exactly that: here is the nearest approved version of your application. Wachter and colleagues name one aim of an explanation as helping a person \"to understand what would need to change in order to receive a desired result in the future, based on the current decision-making model.\" Note the last words: the current model.</p>"),
     ("self", "Different from a Shapley value", 2, "<p>A Shapley value from <a href=\"a3-shap-computed-exactly.html\">session 3</a> says how far each column pushed the score from a comparison group's average. A counterfactual says how far one column would have to move to cross the line. A column can have a large Shapley value and still need a huge change to flip the decision, or a small one. The two answer different questions, and the applicant usually asks the second.</p>")],
   story="<strong>Three answers for one phone call.</strong> Applicant 1262 calls the constructed Corbel complaints team and asks what would get a yes. Income of 63k, a loan of 15k, or a debt ratio of 29% would each do it alone. The complaints team has to choose which to say, or say all three. Each is true of today's model. None says what the applicant can actually do. Constructed Corbel numbers."),
  dict(covers="changes a person can make", h2="Recourse: a change the person can make", mins=5,
   lede="A counterfactual can point at a column nobody can change. Missed payments are in the past. Credit history and years at an address only grow with time. An answer that needs those to change is true about the model and useless to the applicant. Recourse keeps only the changes a person can make, within realistic limits.",
   fig=fig("a5b", 316, "Left: an applicant with three columns drawn as sliders they can move within limits, income up to 30% more, loan amount down to half, debt ratio down to 15%, and three columns drawn as bolted blocks: missed payments, credit history and years at address. Right: a bar chart of Corbel's 757 declined applicants. A realistic change in income alone flips 237 of them, loan amount alone 497, debt ratio alone 552, any one of the three 596. For 161 applicants none of the three works alone within the limits.", "for some declined applicants, no single realistic change is enough", [
     label(40, 34, "WHAT AN APPLICANT CAN CHANGE", "A"),
     person(40, 60, "soft"),
     *can(56, "Income: up to 30% more"), *can(86, "Loan amount: down to half"), *can(116, "Debt ratio: down to 15%"),
     label(110, 172, "FIXED TODAY", "A"),
     *fixed(184, "Missed payments: in the past"), *fixed(218, "Credit history: only grows"), *fixed(252, "Years at address: only grows"),
     line(440, 40, 440, 278, dash=True),
     label(470, 34, "757 DECLINED: ONE REALISTIC CHANGE IN", "A"),
     *count(52, "income alone", 237), *count(88, "loan alone", 497), *count(124, "debt ratio alone", 552),
     *count(160, "any one of them", 596), *count(196, "none of them", 161, "mint"),
     label(470, 248, "161 of 757 is 21%: the notice has no realistic", "S"), label(470, 264, "single change to offer them.", "S"),
     label(40, 306, "Constructed Corbel numbers, Model A. The limits are the exercise's; each column is moved alone.", "N")]),
   cards=[("live", "Recourse", 3, "<p>Berk Ustun, Alexander Spangher and Yang Liu wrote in 2019: \"When a person is denied a loan by a credit score, for example, they should be able to alter its input variables in a way that guarantees approval. Otherwise, they will be denied the loan as long as the model is deployed.\" They call this recourse, \"the ability of a person to change the decision of a model by altering actionable input variables (e.g., income vs. age or marital status).\" They found that \"recourse can be significantly affected by standard practices in model development\".</p>"),
     ("live", "Several options, each one possible", 3, "<p>Ramaravind Mothilal, Amit Sharma and Chenhao Tan argued in 2020 that good counterfactuals need \"feasibility of the counterfactual actions given user context and constraints, and diversity among the counterfactuals presented.\" Feasible means the person could do it. Diverse means more than one route: applicant 1262 has three. Their open-source tool, DiCE, searches for several at once. In Corbel's data, 161 declined applicants have no single realistic route at all, and the notice should not pretend otherwise.</p>"),
     ("self", "Where to go is not how to get there", 2, "<p>Amir-Hossein Karimi, Bernhard Schoelkopf and Isabel Valera wrote in 2021: \"counterfactual explanations inform an individual where they need to get to, but not how to get there.\" Columns are linked in the world. Debt ratio is debt as a share of income, so a rise in income lowers it too. A model can also have steps: session 4 found an income line below which high debt costs extra, so a small rise in income can make the score jump. The slider moves one number; a person changes their life.</p>")],
   story="<strong>The same rule for every applicant.</strong> Corbel's constructed data scientist wrote the limits down before running a single search: income up to 30% more, the loan down to half, debt ratio down to 15%, and three columns fixed. The credit risk lead signed them. Without a written rule, the search could offer anything the model accepts, including an applicant with no missed payments in the past. Constructed."),
  dict(covers="hidden assumptions and the notice", h2="Hidden assumptions, and the line in the notice", mins=5,
   lede="A decline notice lists the main reasons, as <a href=\"a1-who-is-asking.html\">session 1</a> read in Regulation B. <a href=\"a3-shap-computed-exactly.html\">Session 3</a> showed that the reasons depend on what they are compared with. A \"what would change it\" line goes one step further. It also carries assumptions that are easy to miss.",
   fig=fig("a5c", 300, "A notice letter on the left with one added line, marked pale amber: what would change the decision. Arrows lead to three hidden assumptions. One: the change maps to a real action, drawn as a slider leading to a person. Two: the model stays the same, drawn as a grid that changes after a retrain. Three: more is always better, drawn as a curve with a step in it crossing the line at 60.", "a \"what would change it\" line rests on assumptions the letter does not state", [
     doc(40, 56, 120, 170, "white", 8), bar(52, 196, 96, 14, "mint"),
     label(40, 250, "The notice, with a", "L"), label(40, 266, "\"what would change it\" line", "L"),
     arrow(166, 190, 252, 70), arrow(166, 200, 252, 152), arrow(166, 210, 252, 232),
     box(258, 40, 320, 60, "The change maps to an action", ["\"Lower your debt ratio\": pay what, and by when?"]),
     box(258, 120, 320, 60, "The model stays the same", ["A retrain next month can move the line."]),
     box(258, 200, 320, 60, "More is always better", ["A step means a small change can flip it."]),
     bar(600, 64, 80, 8, "tint"), dot(660, 68, 6, "mint"), arrow(692, 68, 760, 68), person(772, 40, "soft", 0.7),
     cells(600, 124, 4, 2, 22, 14, {(0, 1): "soft"}), arrow(696, 150, 744, 150), cells(756, 124, 4, 2, 22, 14, {(1, 2): "soft"}),
     line(600, 224, 850, 224, dash=True), path("M600 254 C640 252 680 248 712 246 L716 212 C760 208 810 204 850 202", color="#3B2F8F", w=2.4),
     label(40, 292, "Three of the assumptions Barocas, Selbst and Raghavan list (2020), drawn as a toy. Dashed line: 60.", "N")]),
   cards=[("live", "The same trait as principal reasons", 3, "<p>Solon Barocas, Andrew Selbst and Manish Raghavan compared counterfactuals with the reasons US credit law asks for. In 2020 they wrote that both \"explain a decision by highlighting a set of features deemed most relevant--and withholding others.\" Both \"seem to automate compliance with the law. But they are far more complex and subjective than they appear.\" Among the hidden assumptions they list: that \"the underlying model is stable over time, monotonic, and limited to binary outcomes.\" Monotonic means more of a column always moves the score the same way.</p>"),
     ("live", "Do counterfactuals give recourse? Both sides", 3, "<p>Yes, in a useful sense: Wachter and colleagues (2017) aim to show \"what would need to change\"; Ustun and colleagues (2019) build tools that guarantee recourse for linear models; Mothilal and colleagues (2020) add feasibility and diversity. Not by themselves: Karimi and colleagues (2021) \"caution against the use of counterfactual explanations as a recommendable set of actions for recourse\", and Barocas and colleagues (2020) say \"the disconnect between features in the model and actions in the real world\" must be understood first. The question is open. Write down which side your notice relies on.</p>"),
     ("self", "What the notice text says", 2, "<p>Regulation B's official interpretation says the reasons \"must relate to and accurately describe the factors actually considered or scored by a creditor.\" It also says: \"A creditor need not describe how or why a factor adversely affected an applicant.\" So a \"what would change it\" line is not something the quoted text asks for. If you add one, it must come from the same model version that made the decision, and it should name the date it stops being true.</p>")],
   story="<strong>A target that moved.</strong> In a constructed Corbel case, an applicant was told in March which debt ratio would have been enough. They paid down a card and reapplied in May. The model had been retrained in April, and the same debt ratio now scored just under 60. The March line was true about the March model. The notice had not said so, and the complaints team had to explain the difference. Constructed.")],
 demo=dict(h2="Find what would change the decision", lede="Use the exercise to find the smallest single changes for three of Corbel's declined applicants, check them against the realistic limits, then add a \"what would change it\" line to a decline notice.",
  fig=fig("a5d", 236, "Four steps: move one column at a time, check the limits and the fixed columns, answer four questions, write the notice line.", "move it, check it, answer, write it down", [
     bar(40, 50, 110, 8, "tint"), dot(80, 54, 6, "mint"), bar(40, 74, 110, 8, "tint"), dot(120, 78, 6, "soft"), bar(40, 98, 110, 8, "tint"), dot(60, 102, 6, "soft"),
     label(95, 156, "Move one column", "L", "middle"), label(95, 174, "6 min", "S", "middle"), arrow(164, 78, 206, 78),
     brick(220, 44, 90, 30, "soft"), brick(220, 84, 90, 30, "soft"),
     label(265, 156, "Limits and locks", "L", "middle"), label(265, 174, "5 min", "S", "middle"), arrow(324, 78, 366, 78),
     cells(380, 40, 2, 4, 32, 18, {(0, 1): "mint", (2, 1): "mint"}), label(412, 156, "Four questions", "L", "middle"), label(412, 174, "4 min", "S", "middle"), arrow(458, 78, 500, 78),
     doc(514, 34, 66, 84, "mint", 4), label(547, 156, "The notice line", "L", "middle"), label(547, 174, "7 min", "S", "middle"),
     label(30, 222, "A change the applicant cannot make is not an answer they can use.", "N")]),
  widget='    <div id="xai-bench" data-mode="counterfactual"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Move one column.</strong> Six minutes. In <em>Find what would change the decision</em>, choose <em>Low income, high debt (1294)</em>. Move only the <em>Income</em> slider until the decision reads Approve, and write the value. Press <em>Reset</em>, then do the same with <em>Loan amount</em>, then <em>Debt ratio</em>. Watch the score as income rises: does it climb smoothly?", "★ Applicant 1294, after you have tried", """
Income      36k to 45k   (score 76.9)
Loan amount 11k to 8k    (score 63.0)
Debt ratio  50% to 47%   (score 61.4)

Income does not climb smoothly:
44k scores 58.4, 45k scores 76.9.
At 45k the extra debt penalty stops.
A step in the model, not a slope."""),
   ("<strong>Limits and locks.</strong> Five minutes. Choose <em>Large loan for the income (1313)</em>, then <em>Three missed payments (1192)</em>. For each, try the sliders, then press <em>Show the smallest single changes</em>. Write which changes are realistic and which are too far. Look at the three columns marked <em>Fixed today</em>.", "★ Two applicants, after you have tried", """
1313  Income  62k to 79k  realistic
      Loan    35k to 28k  realistic
      Debt    30% to 24%  realistic

1192  No column alone works within
      the limits. Without limits:
      income 111k, loan 6k, debt 12%.
      At half the loan (7k) the score
      is 59.8: just short. The three
      missed payments are fixed."""),
   ("<strong>Four questions.</strong> Four minutes. Answer the four questions under the exercise from what it shows. Then press <em>Check my answers</em>.", "★ The answers, after you have tried", """
1 45k
2 28k
3 0   (no realistic single change)
4 12%"""),
   ("<strong>The notice line.</strong> Seven minutes. Open <code>adverse-action-notice-template.md</code> from <a href=\"https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter\">the starter</a>, or use paper. Fill it for applicant 1313 and add one line under the reasons: \"What would change it\". Name a change they can make, the limits you used, and the model version. Then write the same line for a declined case in a model you know, or say plainly that no realistic single change exists. Ask a partner whether the applicant could act on it.", "★ Applicant 1313's line, after you have tried", """
What would change it: with the same
income and debts, a loan of 28k or
less would have been approved.
Limits used: loan down to half,
income up to 30% more, debt ratio
down to 15%. Past missed payments,
credit history and years at address
are not counted as changes.
Model A, version of this decision.
True for this model only.""")],
  bad=("A line the applicant cannot use", "What would change it: have a longer\ncredit history and no missed payments\nin the last two years.\nLimits used: not recorded.\nModel version: not recorded.\n\nWhich of these could the applicant do\nbefore reapplying next month?")),
 scripts=SCRIPTS,
 home_h2="Before session 6", home=["Take one declined case from a model you know. Find the smallest change in one column that flips it, and ask whether the person could make it.", "List the columns of that model that a person cannot change. Write who decided the list.", "Write the realistic limits for the columns a person can change, and ask one colleague whether they agree.", "Read the abstract of Barocas, Selbst and Raghavan, 2020. Mark the assumption your model is most likely to break."],
 quiz=[dict(q="A counterfactual tool tells a declined applicant: \"with no missed payments in the last two years, you would be approved.\" What is wrong with it?", a=1, o=["It names only one column", "It is true of the model, but the applicant cannot change the past", "It should give a score, not a change", "It does not compare with approved applicants"], why="A counterfactual describes the model. Recourse needs a change the person can make. Missed payments are fixed today, so the line offers nothing to act on."),
  dict(q="One declined applicant can reach 60 by a higher income alone, a smaller loan alone, or a lower debt ratio alone. What should the notice line do?", a=3, o=["Pick the change with the largest Shapley value", "Show only the smallest number", "Leave the line out because there is no single answer", "Offer the realistic ones, say each works alone, and name the limits used"], why="Mothilal and colleagues argue for feasibility and diversity: more than one possible route. Saying each works alone and naming the limits keeps the line honest."),
  dict(q="Corbel retrains its model every month. What does that mean for a \"what would change it\" line sent today?", a=0, o=["It is true of today's model, so record the model version and say it may not hold after a retrain", "Nothing, because counterfactuals do not depend on the model", "It must be sent again every month", "It becomes a principal reason under the rule"], why="Wachter and colleagues tie the counterfactual to \"the current decision-making model\". Barocas and colleagues list stability over time as a hidden assumption.")],
 sources=[(1, "The smallest change; explanations without opening the black box; what would need to change", "Wachter S, Mittelstadt B, Russell C, Counterfactual Explanations without Opening the Black Box, Harvard Journal of Law &amp; Technology, 2018 (arXiv 1711.00399, 2017). Read 19 December 2026"), (1, "Recourse: altering actionable input variables", "Ustun B, Spangher A, Liu Y, Actionable Recourse in Linear Classification, FAT* 2019 (abstract)"), (1, "Where they need to get to, but not how to get there", "Karimi AH, Schoelkopf B, Valera I, Algorithmic Recourse: from Counterfactual Explanations to Interventions, FAccT 2021 (abstract)"), (1, "Feasibility and diversity; DiCE", "Mothilal RK, Sharma A, Tan C, Explaining machine learning classifiers through diverse counterfactual explanations, FAT* 2020 (abstract)"), (1, "Hidden assumptions behind counterfactuals and principal reasons", "Barocas S, Selbst AD, Raghavan M, FAT* 2020 (abstract)"), (1, "Reasons describe the factors actually scored; how or why need not be described", "12 CFR Part 1002, Supplement I, comments 9(b)(2)-2 and 9(b)(2)-3"), (1, "Every counterfactual and count in the exercise and figures", "Calculated in the page from the constructed applicants; a separate Python program gives the same results"), (0, "Corbel Credit, its applicants, its limits and its team", "Constructed for teaching")],
 cheat=[("Counterfactual", "The smallest change that flips it."), ("Recourse", "A change the person can make."), ("Fixed columns", "The past, and what only grows."), ("Limits", "Write them down before you search."), ("Steps", "A small change can make a big jump."), ("The notice line", "Name the change, the limits, the version.")],
 next="Sessions 1 to 5 built explanations you computed yourself. Session 6 turns to explanations other people sell and other models write: how an explanation can be gamed, what attention maps and written reasoning in language models do and do not show, and how to review a vendor's pitch.")

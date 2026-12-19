from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'


def X(v):
    """score to x for figure a3a: 30 at x=440, 10px a point"""
    return 440 + (v - 30) * 10


def step(y, name, lo, hi, fill, val, cls="S"):
    return [label(300, y + 16, name, "S"), bar(X(lo), y, max(3, X(hi) - X(lo)), 20, fill), label(X(hi) + 6, y + 16, val, cls)]


def group(x, n, head, avg, debt, adds):
    return [*[person(x + i * 30, 46, "soft", 0.6) for i in range(n)],
            label(x, 120, head, "B"), label(x, 138, "average " + avg, "S"),
            label(x, 166, "debt ratio 30%: " + debt, "L"), label(x, 184, "bars add up to " + adds, "S")]


PAGE = dict(
 level=3, accent="computed exactly", aud=["Analysts, data scientists, risk and compliance reviewers, product owners", "No code: the exercise runs in the page"],
 agenda=["Where Shapley values come from, why the comparison group decides the answer, and what they cannot see", "Read an explanation, then change what it is compared with"],
 desc="Shapley values split the gap between a comparison group's average score and one applicant's score among the columns. Compute them exactly for a six-column loan model, and watch the reasons change when the comparison group changes.",
 sub="A Shapley value shares out one decision among the columns that produced it. The method comes from game theory and has a tidy promise: the shares always add up. The catch is in the starting point. Every Shapley value answers \"compared with whom?\", and a different answer to that question gives different reasons. This session computes them exactly, then changes the comparison.",
 intro_h2="Where this session sits",
 intro="Session 2 ranked columns for the whole model. This session explains one decision at a time, the local question from session 1. The example is <strong>Corbel Credit, a constructed small lender</strong>; its applicants and its model are made up for teaching. The papers and rules quoted are real and were read on 19 December 2026. Nothing here is legal advice. A <strong>Shapley value</strong> is one column's share of the gap between a comparison group's average score and this applicant's score. A <strong>comparison group</strong>, also called a baseline, is the set of applicants the score is compared with.",
 win="You leave with an explanation you computed and can defend: the reasons for one decision, the comparison group written next to them, and a check that they add up.",
 parts=[
  dict(covers="where Shapley values come from", h2="Sharing out one decision", mins=5,
   lede="Lloyd Shapley wrote in 1953 about a team that earns a payout together: how should it be shared? His answer: add the players one at a time in every possible order, record what each one adds when they join, and average. With six columns there are 64 combinations, few enough to compute every one.",
   fig=fig("a3a", 316, "Left: a grid of 64 small squares, one for each combination of six columns. Right: a waterfall for applicant 1313, a large loan for the income. It starts at the all-applicant average, 63.7. Loan amount pulls it down 20.1 points, missed payments adds 6.4, income adds 6.3, credit history takes 3.2, debt ratio adds 2.7, years at address takes 2.1, and it ends at 53.8, under the approval line at 60.", "every combination, averaged: the bars always add up", [
     label(40, 34, "64 COMBINATIONS", "A"),
     cells(40, 52, 8, 7, 22, 22, {(r, c): "soft" for r in range(7) for c in range(8) if (r * 8 + c) % 5 == 0}),
     label(40, 248, "Each column is added to every", "S"), label(40, 264, "combination that lacks it", "S"),
     arrow(226, 140, 280, 140),
     label(300, 34, "APPLICANT 1313, AGAINST ALL APPLICANTS", "A"),
     *step(48, "average of all", 30, 63.7, "soft", "63.7"),
     *step(76, "loan amount 35k", 43.6, 63.7, "mint", "-20.1"),
     *step(104, "missed payments 0", 43.6, 50.0, "soft", "+6.4"),
     *step(132, "income 62k", 50.0, 56.3, "soft", "+6.3"),
     *step(160, "history 6 years", 53.1, 56.3, "mint", "-3.2"),
     *step(188, "debt ratio 30%", 53.1, 55.8, "soft", "+2.7"),
     *step(216, "address 0 years", 53.7, 55.8, "mint", "-2.1"),
     *step(244, "declined at", 30, 53.8, "red", "53.8", "R"),
     line(X(60), 42, X(60), 270, dash=True), label(X(60) - 4, 288, "approve at 60", "S", "middle"),
     label(40, 306, "Constructed Corbel numbers. The bar scale starts at 30. Pale amber: pulls the score down.", "N")]),
   cards=[("live", "What the number means", 3, "<p>For applicant 1313, loan amount's Shapley value against all applicants is -20.1 points. It means: averaged over every combination of the other columns, swapping this applicant's loan of 35k in for the comparison group's loans lowers the score by 20.1 points. Scott Lundberg and Su-In Lee's 2017 method, SHAP, \"assigns each feature an importance value for a particular prediction.\" Most software estimates the values. With six columns the page computes all 64 combinations exactly.</p>"),
     ("live", "The bars always add up", 3, "<p>Start at the comparison group's average, 63.7. Add the six bars. You land on this applicant's score, 53.8. This is the promise that made the method popular. Lundberg and Lee report \"a unique solution in this class with a set of desirable properties.\" The promise holds for whichever comparison group you choose, which is where the trouble starts.</p>"),
     ("self", "From one decision to the whole model", 2, "<p>Compute the values for every applicant and you can look across them: which columns push scores around most, and for whom. Lundberg and colleagues argued in 2020 that \"combining many high-quality local explanations allows us to represent global structure\". For tree models, the method and its fast version are covered in <a href=\"https://phoebefu6.github.io/learn-ensemble-methods-with-phoebe/\">Ensemble Methods</a>.</p>")],
   story="<strong>A reason against, on an approved file.</strong> Applicant 1214 was approved with 61.0, just over the line. Against approved applicants, their missed payment costs 13.5 points and their loan costs 11.0, while a low debt ratio adds 11.4. If the model were retrained and this applicant fell under 60, those same bars would become the reasons on their notice. Constructed Corbel numbers."),
  dict(covers="the comparison group decides", h2="Compared with whom?", mins=5,
   lede="A Shapley value shares out a gap, and the gap depends on where you start. Start from all applicants and the gap is one size. Start from approved applicants and it is bigger. The same column can be a reason for or against, depending on that choice.",
   fig=fig("a3b", 356, "Three comparison groups for the same applicant, 1313. All applicants, average 63.7: debt ratio of 30% adds 2.7 points, and the bars add up to minus 9.9. Approved applicants, average 75.9: the same debt ratio takes 1.1 points, bars add up to minus 22.1. One typical approved applicant, average 77.4: debt ratio takes 1.0 point, bars add up to minus 23.6. Arrows from all three point to the applicant, score 53.8.", "same applicant, same model, three sets of reasons", [
     *group(40, 6, "All applicants", "63.7", "+2.7", "-9.9"),
     *group(320, 5, "Approved applicants", "75.9", "-1.1", "-22.1"),
     *group(600, 1, "One typical approved applicant", "77.4", "-1.0", "-23.6"),
     arrow(120, 200, 400, 262), arrow(400, 200, 430, 256), arrow(660, 200, 470, 262),
     person(418, 262, "mint"), label(476, 302, "Applicant 1313, score 53.8", "B"),
     label(40, 348, "Constructed Corbel numbers. Each group of 200 is drawn from Corbel's applicants.", "N")]),
   cards=[("live", "The regulator chose a comparison too", 3, "<p>Regulation B's official interpretation describes ways to pick a declined applicant's reasons. One is \"to identify the factors for which the applicant's score fell furthest below the average score for each of those factors achieved by applicants whose total score was at or slightly above the minimum passing score.\" That is a comparison group: people who only just passed. Choosing it is a decision, and it belongs on the record next to the reasons.</p>"),
     ("live", "Many Shapley values", 3, "<p>Mukund Sundararajan and Amir Najmi showed in 2020 that there is \"a multiplicity of ways in which the Shapley value is operationalized\", and that \"These give very different results, rendering the uniqueness result meaningless.\" The tidy promise holds inside one choice. It does not tell you which choice is right. Write the comparison group on every explanation you ship.</p>"),
     ("self", "Pick the group from the question", 2, "<p>Go back to the question from session 1. An applicant asking \"why was I declined instead of approved?\" is comparing themselves with approved applicants. A data scientist asking \"what makes this case unusual?\" is comparing with everyone. Pick the group that matches the question, then say which one you picked.</p>")],
   story="<strong>A reason that changes sign.</strong> Applicant 1313's debt ratio is 30%. Against all applicants it adds 2.7 points: it is better than average. Against approved applicants it takes 1.1 points: it is slightly worse than theirs. Nothing about the applicant or the model changed. Only the comparison did. Constructed Corbel numbers, computed in the exercise below."),
  dict(covers="what Shapley values cannot see", h2="Related columns and impossible applicants", mins=5,
   lede="To measure one column's part, the method swaps this applicant's value in for the comparison group's, while keeping the others' values for the rest. When two columns move together, like income and loan amount, some of those mixed applicants could never exist. The model still scores them, and the explanation is built partly from those scores.",
   fig=fig("a3c", 300, "Applicant 1313 has income 62k and loan 35k. A comparison applicant has income 21k and loan 11k. Mixing them gives a made-up applicant with income 21k and loan 35k: a loan larger than a year's income. No real Corbel applicant has a loan above 95% of income. The mixed applicant is marked in red.", "the method scores people who could not exist", [
     person(40, 50, "mint"), box(100, 52, 176, 60, "Applicant 1313", ["income 62k, loan 35k"], fill="white"),
     person(40, 170, "soft"), box(100, 172, 176, 60, "From the group", ["income 21k, loan 11k"], fill="white"),
     arrow(286, 82, 400, 126), arrow(286, 202, 400, 160),
     person(414, 110, "red"), box(474, 112, 196, 60, "Mixed, then scored", ["income 21k, loan 35k"], fill="red", stroke="#991B1B"),
     label(474, 196, "Loan is 167% of income.", "R"), label(474, 214, "Highest among real applicants: 95%.", "S"),
     label(40, 290, "Constructed Corbel numbers. The comparison applicant is a real row of the all-applicant group.", "N")]),
   cards=[("live", "Two ways to drop a column", 3, "<p>Dominik Janzing and colleagues observed \"some confusion on which probability distribution is the right one for dropped features\". One way keeps the mix realistic by only borrowing values that fit this applicant's other columns. The other mixes freely, as the exercise does. Janzing and colleagues argued in 2020 that \"unconditional rather than conditional expectations provide the right notion of dropping features\", which is the free mix.</p>"),
     ("live", "The other side", 3, "<p>Others say the free mix explains a model by asking it about people who do not exist. Elizabeth Kumar and colleagues wrote in 2020 that the fixes \"necessarily induce further complexity, such as the need for causal reasoning\", and that Shapley values \"do not provide explanations which suit human-centric goals of explainability.\" Both sides have a point. Know which kind your software computes, and test it on a related pair of columns like income and loan.</p>"),
     ("self", "An explanation is not a cause", 2, "<p>A Shapley value describes the model, not the world. -20.1 points for loan amount does not mean a smaller loan would cause the applicant to repay. It means the model's score would move. Whether changing something changes what happens is a causal question; see <a href=\"https://phoebefu6.github.io/learn-causal-inference-with-phoebe/\">Causal Inference</a>. Session 5 asks what the applicant could actually change.</p>")],
   story="<strong>Same tool, two settings.</strong> The software a constructed Corbel data scientist used offered both ways of dropping a column. Their plan: compute the reasons for one applicant both ways and put them side by side. Where the two disagree is where the explanation leans on applicants who could not exist. That comparison costs one afternoon and goes in the model file.")],
 demo=dict(h2="Read an explanation, then change what it is compared with", lede="Explain three of Corbel's decisions in the exercise. Check that each explanation adds up, change the comparison group and watch the reasons move, then write the reasons for one notice with the comparison group named on it.",
  fig=fig("a3d", 236, "Four steps: read one explanation, change the comparison, answer four questions, write the notice reasons.", "read it, move the start, check it, write it down", [
     person(40, 44, "mint"), bar(96, 50, 60, 14, "soft"), bar(96, 70, 40, 14, "mint"), bar(96, 90, 52, 14, "soft"),
     label(98, 156, "Read one", "B", "middle"), label(98, 174, "6 min", "S", "middle"), arrow(170, 78, 212, 78),
     person(226, 44, "soft", 0.7), person(258, 44, "soft", 0.7), person(290, 44, "soft", 0.7), label(270, 156, "Change the start", "L", "middle"), label(270, 174, "6 min", "S", "middle"), arrow(334, 78, 376, 78),
     cells(390, 40, 2, 4, 32, 18, {(0, 1): "mint", (2, 1): "mint"}), label(422, 156, "Four questions", "L", "middle"), label(422, 174, "4 min", "S", "middle"), arrow(466, 78, 508, 78),
     doc(524, 34, 66, 84, "mint", 4), label(557, 156, "The notice reasons", "L", "middle"), label(557, 174, "6 min", "S", "middle"),
     label(30, 222, "An explanation without its comparison group is half an explanation.", "N")]),
  widget='    <div id="xai-bench" data-mode="shap"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Read one.</strong> Six minutes. In the exercise, choose <em>Low income, high debt (1294)</em> and <em>All applicants</em>. Write the two bars that pull the score down most and the two that push it up most. Check the line under the chart: do the bars add up to the gap?", "★ Applicant 1294 against all applicants, after you have tried", """
Pull down: debt ratio 50%  -26.0
           income 36k      -12.2
Push up:   history 18 yrs  +11.2
           loan 11k        +10.6
Group average 63.7, score 53.0.
The six bars add up to -10.7."""),
   ("<strong>Change the start.</strong> Six minutes. Keep the same applicant. Press <em>Approved applicants</em>, then <em>One typical approved applicant</em>. For each, write the group average, the sum of the bars, and any bar that changes a lot.", "★ The same applicant, three starts, after you have tried", """
                All    Approved  Typical
Group average   63.7   75.9      77.4
Bars add up    -10.7  -22.9     -24.5
Missed payments +6.0   +1.5      0.0
Income         -12.2  -10.6    -15.8

No missed payments looks good next to
everyone; next to one typical approved
applicant, who also has none, it adds
nothing."""),
   ("<strong>Four questions.</strong> Four minutes. Answer the four questions under the exercise from what it shows. Then press <em>Check my answers</em>.", "★ The answers, after you have tried", """
1 Debt ratio
2 +6.0
3 0.0
4 -35.9  (score 40.0 minus the approved
          average 75.9)"""),
   ("<strong>The notice reasons.</strong> Six minutes. Choose <em>Three missed payments (1192)</em> and <em>Approved applicants</em>. Open <code>adverse-action-notice-template.md</code> from <a href=\"https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter\">the starter</a>, or use paper. Write up to four reasons in words the applicant can read, and fill in the \"Compared with\" column. Ask a partner whether each reason is specific to this applicant.",)],
  bad=("Reasons with no starting point", "Reason 1: missed payments  -45.6\nReason 2: credit history  +6.8\nCompared with: not recorded\nModel version: not recorded\n\nWhat would the applicant make of the second reason?")),
 scripts=SCRIPTS,
 home_h2="Before session 4", home=["Find an explanation chart your team or a vendor uses. Write down which comparison group it uses. If you cannot find out, that is the finding.", "Pick two related columns in a model you know, like income and loan. Ask whether your software mixes them freely.", "Write one sentence for each person on your session 1 map saying which comparison group fits their question.", "Read the abstract of Sundararajan and Najmi, 2020. It is eight sentences long."],
 quiz=[dict(q="An explanation tool shows that a column adds +4.0 points for one applicant. What is the first thing to ask?", a=2, o=["Whether +4.0 is large", "Which model library computed it", "Compared with which group: the average it starts from", "Whether it was computed exactly or estimated"], why="Every Shapley value is a share of the gap from a comparison group's average. Change the group and the same column can change sign."),
  dict(q="For applicant 1313, the bars add up to -9.9 against all applicants and -22.1 against approved applicants. Why?", a=0, o=["The two groups have different average scores, so there is a different gap to share", "The model was retrained between the two", "One of them is computed wrongly", "Approved applicants have more columns"], why="The sum is always the score minus the group's average: 53.8 - 63.7 and 53.8 - 75.9."),
  dict(q="Income and loan amount move together. What can go wrong when Shapley values mix them freely?", a=3, o=["The bars stop adding up", "Income gets no value at all", "The computation becomes too slow", "The model is asked to score applicants who could not exist, and the explanation includes those scores"], why="Freely mixing a large loan with a small income creates a ratio no real applicant has. The model still returns a score, and the explanation uses it.")],
 sources=[(1, "Sharing a payout by averaging contributions", "Shapley LS, A Value for n-Person Games, Contributions to the Theory of Games II, Princeton University Press, 1953 (cited, not quoted)"), (1, "An importance value for a particular prediction; a unique solution", "Lundberg SM, Lee SI, A Unified Approach to Interpreting Model Predictions, NeurIPS 2017 (arXiv 1705.07874). Read 19 December 2026"), (1, "Combining local explanations into global structure", "Lundberg SM et al., Nature Machine Intelligence 2(1), 2020 (abstract)"), (1, "The applicants at or slightly above the minimum passing score", "12 CFR Part 1002, Supplement I, comment 9(b)(2)-5"), (1, "Many ways to operationalise the Shapley value; very different results", "Sundararajan M, Najmi A, The Many Shapley Values for Model Explanation, ICML 2020 (abstract)"), (1, "Unconditional expectations as the right way to drop features", "Janzing D, Minorics L, Bloebaum P, AISTATS 2020 (abstract)"), (1, "Problems with Shapley values; causal reasoning; human-centric goals", "Kumar IE et al., ICML 2020 (abstract)"), (1, "Every Shapley value, sum and comparison in the exercise", "Calculated in the page from the constructed applicants; a separate Python program gives the same results"), (0, "Corbel Credit, its applicants and its team", "Constructed for teaching")],
 cheat=[("Shapley value", "One column's share of the gap."), ("The gap", "Score minus the group's average."), ("Adds up", "Always, for the group you chose."), ("Compared with whom", "Write it next to every reason."), ("Related columns", "Free mixing scores impossible people."), ("Not a cause", "It describes the model, not the world.")],
 next="A Shapley value explains one applicant at one point. Session 4 slides one column across its whole range for everyone and looks at the average curve: partial dependence, and the individual curves it hides.")

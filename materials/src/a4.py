from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'

RED, REDINK, FAINTC, MIDC, AMBER, INKC = "#FCA5A5", "#991B1B", "#C9C5E8", "#4A3FB5", "#92400E", "#1B1838"


def circ(x, y, r, fill, stroke=None):
    """a filled circle in any colour (dot() only takes the named fills)"""
    return path(f"M{x - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0 Z", fill=fill, color=stroke)


# ---- figure a4a: the recipe, then Corbel's income line (average of 200 applicants, income 20k to 140k) ----
INCOME_LINE = "M450.0 205.2 L466.0 194.4 L482.0 185.4 L498.0 178.1 L514.0 171.7 L530.0 161.4 L546.0 156.6 L562.0 152.2 L578.0 148.4 L594.0 144.9 L610.0 141.8 L626.0 139.0 L642.0 136.5 L658.0 134.1 L674.0 131.9 L690.0 129.9 L706.0 128.2 L722.0 126.4 L738.0 124.9 L754.0 123.6 L770.0 122.0 L786.0 120.7 L802.0 119.6 L818.0 118.5 L834.0 117.4"
SCORES = [40, 22, 50, 30, 44, 18]


def recipe():
    out = []
    for i, h in enumerate(SCORES):
        x = 40 + i * 40
        out += [person(x, 40, "soft", 0.55), bar(x, 84, 24, 12, "mint"), bar(x + 6, 152 - h, 12, h, "soft")]
    return out


# ---- figure a4b: a toy, two kinds of stall ----
UP = [(195, 95), (205, 80), (185, 105), (210, 90)]
DOWN = [(95, 195), (85, 210), (105, 190), (80, 200)]


def toy_lines(x0, x1):
    out = [path(f"M{x0} {a} L{x1} {b}", color=AMBER, w=1.8) for a, b in UP]
    out += [path(f"M{x0} {a} L{x1} {b}", color=MIDC, w=1.8) for a, b in DOWN]
    return out


def axes(x0, x1):
    return [line(x0, 58, x0, 220), line(x0, 220, x1, 220), label(x0, 50, "sales", "S"), label((x0 + x1) / 2, 238, "temperature", "S", "middle")]


def cone(x, y):
    return [path(f"M{x} {y + 8} L{x + 20} {y + 8} L{x + 10} {y + 38} Z", fill="mint"), circ(x + 10, y + 2, 9, FAINTC)]


def bowl(x, y):
    return [path(f"M{x} {y + 14} L{x + 30} {y + 14} Q{x + 30} {y + 32} {x + 15} {y + 32} Q{x} {y + 32} {x} {y + 14} Z", fill="soft"),
            path(f"M{x + 9} {y + 9} Q{x + 5} {y + 4} {x + 9} {y}"), path(f"M{x + 19} {y + 9} Q{x + 15} {y + 4} {x + 19} {y}")]


# ---- figure a4c: two constructed applicants, each set to the 25 incomes on the line ----
GRID = list(range(20, 145, 5))


def gx(g):
    return 300 + (g - 20) * 4


def row(y, who, what, bad, count, fill):
    return [person(40, y - 24, fill), label(96, y - 6, who, "B"), label(96, y + 12, what, "S"),
            *[circ(gx(g), y, 5, RED if g in bad else FAINTC, REDINK if g in bad else MIDC) for g in GRID],
            label(796, y + 4, count, "R")]


PAGE = dict(
 level=3, accent="averages that hide", aud=["Analysts, data scientists, risk and compliance reviewers, product owners", "No code: the exercise runs in the page"],
 agenda=["Partial dependence, the individual curves under it, and points no applicant could have", "Partial dependence against the individual curves"],
 desc="Partial dependence shows how a model's average score moves as one column slides across its range. Learn the recipe, see how individual curves show groups that the average hides, and count the impossible applicants behind the line.",
 sub="Session 2 asked which columns matter. This session asks how they matter: as income goes up, what happens to the score? The usual picture is one smooth average line. It is easy to read and easy to misread. An average of people who go different ways can describe none of them, and some of the points behind it are people who could not exist.",
 intro_h2="Where this session sits",
 intro="Session 3 explained one decision. This session goes back to the whole model, the global question, and asks how the score moves with one column. The example is <strong>Corbel Credit, a constructed small lender</strong>; its applicants and its model are made up for teaching. The papers quoted are real and were read on 19 December 2026. <strong>Partial dependence</strong> is the average score as one column is set to each value for everyone. An <strong>individual curve</strong> is the same thing for one applicant.",
 win="You leave with a partial dependence check you can run on a model you know: the average line, the individual curves under it, the groups you split by, and the share of points no real person could have.",
 parts=[
  dict(covers="partial dependence", h2="Set everyone to one value, then average", mins=5,
   lede="Take 200 of Corbel's applicants. Give every one of them an income of 20k, keep everything else as it is, score them all and average. Do it again at 25k, at 30k, and so on up to 140k. Join the averages and you have the partial dependence of the score on income.",
   fig=fig("a4a", 350, "Left: six applicants, each given the same amber income card, each with their own score bar; the scores are averaged into one amber dot. An arrow carries the dot to one point on a line chart. Right: the average score of 200 Corbel applicants as everyone's income is set from 20k to 140k. It rises from 43.1 to 83.0 and crosses the approval line at 60 between 40k and 45k.", "set everyone to one value, score, average, repeat", [
     label(40, 30, "THE RECIPE, FOR ONE VALUE", "A"),
     *recipe(),
     arrow(276, 124, 304, 116), dot(316, 112, 9, "mint"), label(316, 140, "average", "S", "middle"),
     arrow(330, 110, 568, 143),
     label(40, 186, "1. Give all 200 the same income, say 60k", "L"),
     label(40, 204, "2. Score every one of them", "L"),
     label(40, 222, "3. Average: one point on the line", "L"),
     label(40, 240, "4. Repeat for each income, 20k to 140k", "L"),
     label(40, 274, "Amber cards: the one column changed.", "S"),
     label(40, 290, "Bars under each person: their own score.", "S"),
     label(450, 30, "INCOME, AVERAGE OF 200 APPLICANTS", "A"),
     line(450, 76, 450, 300), line(450, 300, 840, 300),
     label(442, 304, "0", "S", "end"), label(442, 84, "100", "S", "end"),
     line(450, 168, 834, 168, dash=True), label(834, 186, "approve at 60", "S", "end"),
     path(INCOME_LINE, color=MIDC, w=3.5),
     dot(578, 148.4, 6, "mint"),
     label(458, 226, "43.1", "S"), label(834, 106, "83.0", "S", "end"),
     *[label(x, 318, t, "S", "middle") for t, x in (("20k", 450), ("60k", 578), ("100k", 706), ("140k", 834))],
     label(642, 338, "income given to everyone (k a year)", "S", "middle"),
     label(40, 338, "Constructed Corbel numbers.", "N")]),
   cards=[("live", "Reading the line", 3, "<p>For Corbel's model, the average score rises from 43.1 when everyone is given 20k to 83.0 when everyone is given 140k. The line says: across these 200 applicants, the model gives higher scores for higher income, on average. It is a <strong>global</strong> picture, about the model. It is not a promise about any one applicant, and it is not a cause. It describes the model, not the world.</p>"),
     ("live", "The word to notice is average", 3, "<p>Goldstein and colleagues described these plots in 2015 as helping \"visualize the average partial relationship between the predicted response and one or more features.\" Each point hides 200 scores. When those 200 scores move the same way, the average is a fair summary. When they move different ways, it is not, and nothing on the plot warns you. Part 2 opens the average up.</p>"),
     ("self", "Pick the range from the data", 2, "<p>Slide the column only over values real applicants have. Corbel's exercise uses income from 20k to 140k, debt ratio from 6% to 69% and loan amount from 2k to 80k. Beyond the edges of the data the model is guessing. Part 3 shows that even inside the edges, some of the points are not real.</p>")],
   story="<strong>Tools came with the model.</strong> Friedman's 2001 paper introduced gradient boosting, and with it ways to read the result. Its abstract says: \"Special enhancements are derived for the particular case where the individual additive components are regression trees, and tools for interpreting such \"TreeBoost\" models are presented.\" Partial dependence plots are usually traced to this paper. Reading the model was part of the method from the start, not an extra added later."),
  dict(covers="individual curves", h2="The average can describe no one", mins=5,
   lede="Draw one line per applicant instead of one average: set that applicant to each value, score, and join the points. That is an individual curve. When groups of applicants go different ways, the average can sit between them and match none.",
   fig=fig("a4b", 350, "A toy example in two charts. Left: one flat average line of sales against temperature, which suggests temperature does not matter. Right: the same average with the individual lines under it. Four ice-cream stalls sell more as it warms; four soup stalls sell less. The flat average matches neither group.", "a flat average can hide two groups going opposite ways", [
     label(60, 30, "AVERAGE ONLY", "A"),
     *axes(60, 380),
     path("M60 145 L380 145.6", color=INKC, w=4),
     label(60, 270, "The average is flat.", "B"),
     label(60, 288, "Temperature seems not to matter.", "S"),
     label(470, 30, "AVERAGE AND EVERY STALL", "A"),
     *axes(470, 770),
     *toy_lines(470, 770),
     path("M470 145 L770 145.6", color=INKC, w=4),
     label(778, 96, "ice cream", "B"), label(778, 149, "average", "L"), label(778, 206, "soup", "I"),
     *cone(474, 252), label(508, 276, "ice-cream stalls: sell more as it warms", "S"),
     *bowl(470, 296), label(508, 322, "soup stalls: sell less as it warms", "S"),
     label(60, 342, "A toy example, made up for this figure. Not Corbel numbers.", "N")]),
   cards=[("live", "Individual curves", 3, "<p>Goldstein and colleagues proposed plots of individual conditional expectation, ICE for short, our individual curves. In their words, they \"refine the partial dependence plot by graphing the functional relationship between the predicted response and the feature for individual observations.\" They explain why: \"In the presence of substantial interaction effects, the partial response relationship can be heterogeneous. Thus, an average curve, such as the PDP, can obfuscate the complexity of the modeled relationship.\" An <strong>interaction</strong> means one column's effect depends on another. To obfuscate is to hide.</p>"),
     ("live", "Corbel's model has a rule like this", 3, "<p>Corbel's Model A has one rule that applies only to applicants with income under 45k, so it treats them differently from everyone else. 76 of the 200 applicants in the plot are under 45k. In the exercise, the individual curves of those 76 are drawn in amber. Before you read any average line in the exercise, look at the curves under it and see whether the amber ones go their own way.</p>"),
     ("self", "Split by a column you suspect", 2, "<p>Forty lines are easy to read; two hundred are not. Once the individual curves suggest groups, split the average by the column that seems to separate them and draw one line per group. Say how many applicants are in each group, so a reader can judge whether a small group's line is worth trusting.</p>")],
   story="<strong>One sentence under the chart.</strong> A constructed Corbel credit risk lead put the average debt ratio line into a board pack with one sentence under it: higher debt, lower score. True on average. Before the pack went out, the model validator asked for the same chart with the individual curves, coloured by income under 45k, and a count of each group. The exercise below draws that chart."),
  dict(covers="points no applicant could have", h2="Points no applicant could have", mins=5,
   lede="Setting everyone to one income keeps each applicant's own loan. A person with a 6k loan set to 140k income, or one with a 30k loan set to 20k, is not someone Corbel has seen. The model still scores them, and the average includes them. On Corbel's income line, 20.0% of the points are applicants who could not exist.",
   fig=fig("a4c", 300, "Two constructed applicants, each set to the 25 incomes on the income line, from 20k to 140k. Applicant 1097 has income 28k and a 6k loan: at 55k income and above, the loan is under 12% of income, which no real applicant has, so 18 of 25 points are red. Applicant 1879 has income 51k and a 30k loan: at 20k to 30k income, the loan is above 95% of income, so 3 of 25 points are red.", "the line is partly built from people who could not exist", [
     label(40, 30, "TWO APPLICANTS, EACH SET TO THE 25 INCOMES ON THE LINE", "A"),
     *row(80, "Applicant 1097", "income 28k, loan 6k", set(range(55, 145, 5)), "18 of 25", "soft"),
     *row(156, "Applicant 1879", "income 51k, loan 30k", {20, 25, 30}, "3 of 25", "soft"),
     line(294, 190, 786, 190),
     *[label(gx(g), 208, t, "S", "middle") for t, g in (("20k", 20), ("60k", 60), ("100k", 100), ("140k", 140))],
     label(540, 226, "income given to this applicant (k a year)", "S", "middle"),
     circ(306, 252, 5, RED, REDINK), label(318, 256, "a loan below 12% or above 95% of income: no real Corbel applicant has one", "S"),
     label(40, 290, "Constructed Corbel applicants. Across all 200 applicants and 25 incomes, 20.0% of the points are red.", "N")]),
   cards=[("live", "The pitfall, in the authors' words", 3, "<p>Apley and Zhu wrote in 2020 that \"PD plots involve a serious pitfall if the predictor variables are far from independent\". The plots \"require extrapolation of the response at predictor values that are far outside the multivariate envelope of the training data, which can render the PD plots unreliable.\" The multivariate envelope is the region where real combinations of columns lie. Their alternative, accumulated local effects (ALE) plots, \"do not require this unreliable extrapolation with correlated predictors.\"</p>"),
     ("live", "The other side", 3, "<p>Hooker, Mentch and Zhou warned in 2021 that shuffle-style methods \"can vastly over-emphasize correlated features in both variable importance measures and partial dependence plots.\" Janzing and colleagues argued in 2020, writing about Shapley values, that \"unconditional rather than conditional expectations provide the right notion of dropping features\": to learn what a model does with one column, change only that column, as partial dependence does. And Apley and Zhu found the simple fix, plotting only real combinations, can \"produce substantially biased and misleading results when the predictors are dependent\". The argument is not settled. Say which plot you drew.</p>"),
     ("self", "Count, then report", 2, "<p>For each partial dependence plot you ship, count the points whose combination of columns no real applicant has, and print the share under the chart. Corbel's rule for real is a loan between 12% and 95% of income. If you need a second plot, Apley and Zhu note that ALE plots are \"far less computationally expensive than PD plots.\"</p>")],
   story="<strong>A second plot, with code.</strong> Apley and Zhu published their method in 2020 with an R package, ALEPlot. A constructed Corbel data scientist's plan for the income line: draw partial dependence and ALE side by side, print the share of impossible points under the first, and explain in one sentence any place where the two disagree.")],
 demo=dict(h2="Partial dependence against the individual curves", lede="Read three average lines in the exercise, open the individual curves under one of them, split it by income under 45k, and count the impossible points on each. Then plan the same check for a model you know. The output is a partial dependence check: the line, the curves, the groups and the share of impossible points.",
  fig=fig("a4d", 236, "Four steps: read the average lines, add the individual curves and split them, answer four questions, write a check for your own model.", "average, open it up, check it, write it down", [
     line(40, 40, 40, 118), line(40, 118, 140, 118), path("M44 104 C70 96 96 74 136 60", color=MIDC, w=3),
     label(90, 156, "Read the average", "B", "middle"), label(90, 174, "6 min", "S", "middle"), arrow(156, 80, 198, 80),
     line(212, 40, 212, 118), line(212, 118, 312, 118),
     path("M216 60 L308 112", color=AMBER, w=1.6), path("M216 54 L308 106", color=AMBER, w=1.6), path("M216 66 L308 84", color=MIDC, w=1.6), path("M216 72 L308 90", color=MIDC, w=1.6),
     label(262, 156, "Open it up", "L", "middle"), label(262, 174, "6 min", "S", "middle"), arrow(328, 80, 370, 80),
     cells(384, 40, 2, 4, 32, 18, {(0, 1): "mint", (2, 1): "mint"}), label(416, 156, "Four questions", "L", "middle"), label(416, 174, "4 min", "S", "middle"), arrow(460, 80, 502, 80),
     doc(518, 34, 66, 84, "mint", 4), label(551, 156, "Your check", "L", "middle"), label(551, 174, "6 min", "S", "middle"),
     label(30, 222, "Never ship an average line you have not opened up.", "N")]),
  widget='    <div id="xai-bench" data-mode="pdp"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Read the average.</strong> Six minutes. In the exercise, press <em>Income</em> and <em>Average only</em>. Write the average at the left end, at the right end, and the share of impossible points. Then press <em>Debt ratio</em>, then <em>Loan amount</em>, and write the same three numbers for each.", "★ Three average lines, after you have tried", """
              left   right  impossible
Income        43.1   83.0   20.0%
Debt ratio    84.2   19.7    0.0%
Loan amount   95.1   23.4   49.2%

Debt ratio is the only line with no
impossible points: setting debt does
not change the loan or the income."""),
   ("<strong>Open it up.</strong> Six minutes. Press <em>Debt ratio</em>, then <em>Average and 40 applicants</em>. Amber lines are applicants with income under 45k. Then press <em>Split by income under 45k</em>. Write where each group's line starts and ends, and what the single average line missed.", "★ The debt ratio line, split, after you have tried", """
Debt ratio 6% to 69%
Under 45k (76)     85.6 to  5.9
45k or more (124)  83.4 to 28.2
Average            84.2 to 19.7

At 60% debt: under 45k 14.4,
45k or more 36.3, average 28.0.
The extra penalty for debt above 38%
applies only under 45k income. The
average sits between the two groups
and matches neither."""),
   ("<strong>Four questions.</strong> Four minutes. Answer the four questions under the exercise from what it shows. Then press <em>Check my answers</em>.", "★ The answers, after you have tried", """
1 Income under 45k
2 14.4
3 49.2%
4 Debt ratio"""),
   ("<strong>Your check.</strong> Six minutes. Open <code>corbel-applicants.csv</code> from <a href=\"https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter\">the starter</a>, or use paper, and find the lowest and highest loan as a share of income: that is what real looks like at Corbel. Then pick one column of a model you know at work. Write: the range you would slide it over, a group you expect to go its own way and why, the related column that could make some points impossible, and how you would count them. Ask a partner which group they would split by first.",)],
  bad=("An average line shipped alone", "Partial dependence, debt ratio\nAverage line only\nIndividual curves: not drawn\nGroups split: none\nImpossible points: not counted\nConclusion: every applicant's score\nfalls the same way as debt rises.\n\nWho does this line describe?")),
 scripts=SCRIPTS,
 home_h2="Before session 5", home=["Find a partial dependence plot your team or a vendor uses. Ask whether anyone has looked at the individual curves under it.", "For one column in a model you know, name a group you expect to respond differently, and say why.", "Write the rule for a real combination of two related columns in your data, as Corbel's loan-to-income range does.", "Read the abstract of Goldstein and colleagues, 2015. Note what they say an average curve can do."],
 quiz=[dict(q="The average partial dependence line for a column is almost flat. What should you do before saying the column does not matter?", a=1, o=["Check the model's accuracy on a test set", "Look at the individual curves: groups may move opposite ways and cancel out", "Slide the column over a wider range of values", "Average over more applicants to steady the line"], why="A flat average can be two groups going opposite ways. Goldstein and colleagues: an average curve can obfuscate the relationship when there are interactions."),
  dict(q="On a partial dependence plot, many points pair the column's value with other columns no real person has. What does that mean for the line?", a=3, o=["The line is wrong and must be deleted", "The model was trained on bad data", "Nothing: the model can score any input it is given", "Part of the line comes from scores for people who could not exist, so read it with care there"], why="Apley and Zhu: the plot extrapolates outside the region of real data, which can make it unreliable. Count the share and print it; consider an ALE plot alongside."),
  dict(q="What is one point on a partial dependence line?", a=0, o=["The average score when every applicant is given that one value", "The score of the most typical applicant at that value", "The share of applicants who have that value", "How much one applicant's score changes at that value"], why="Set everyone to the value, score them all, average. The individual curve is the same recipe for one applicant.")],
 sources=[(1, "Gradient boosting and tools for interpreting it", "Friedman JH, Greedy function approximation: A gradient boosting machine, The Annals of Statistics 29(5), 2001 (abstract only). Read 19 December 2026"), (1, "The average partial relationship; individual curves; an average can obfuscate", "Goldstein A, Kapelner A, Bleich J, Pitkin E, Journal of Computational and Graphical Statistics 24(1), 2015 (abstract)"), (1, "The extrapolation pitfall; accumulated local effects", "Apley DW, Zhu J, Journal of the Royal Statistical Society Series B 82(4), 2020 (arXiv abstract and journal summary)"), (1, "Over-emphasis of correlated features in partial dependence plots", "Hooker G, Mentch L, Zhou S, Statistics and Computing 31(6), 2021 (abstract)"), (1, "Unconditional expectations as the right way to drop features", "Janzing D, Minorics L, Bloebaum P, AISTATS 2020 (abstract)"), (1, "Every line, group and impossible share in the exercise", "Calculated in the page from the constructed applicants; a separate Python program gives the same results"), (0, "Corbel Credit, its applicants and its team", "Constructed for teaching")],
 cheat=[("Partial dependence", "Set everyone to one value, score, average."), ("Individual curve", "The same recipe for one applicant."), ("Interaction", "One column's effect depends on another."), ("Split", "One line per group you suspect, with counts."), ("Impossible points", "Count them; print the share."), ("ALE", "An alternative that avoids extrapolation.")],
 next="Partial dependence shows how the score moves on average. Session 5 turns back to one declined applicant and asks the practical question: what is the smallest change that would flip the decision, and could they actually make it?")

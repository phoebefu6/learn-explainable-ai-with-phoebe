from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'

# ---- figure a2a: a toy table of six people, one column shuffled ----
BEFORE = [1, 3, 2, 5, 4, 6]          # dots on each amber card, top to bottom
AFTER = [5, 1, 6, 2, 3, 4]           # the same cards after one shuffle
RIGHT_BEFORE = [1, 1, 1, 0, 1, 1]    # 5 of 6 decisions right
RIGHT_AFTER = [1, 0, 1, 0, 1, 0]     # 3 of 6 decisions right


def circ(x, y, r, fill, stroke=None):
    """a filled circle in any colour (dot() only takes the named fills)"""
    return path(f"M{x - r} {y} a{r} {r} 0 1 0 {2 * r} 0 a{r} {r} 0 1 0 {-2 * r} 0 Z", fill=fill, color=stroke)


RED, REDINK, DARK = "#FCA5A5", "#991B1B", "#3B2F8F"


def ry(i):
    return 60 + i * 36


def card(x, y, n):
    out = [box(x, y, 44, 24, "", [], fill="mint", rx=4)]
    out += [dot(x + 7 + k * 6, y + 12, 2.2, "pri") for k in range(n)]
    return out


def toy_rows():
    out = []
    for i in range(6):
        y = ry(i)
        out += [person(40, y - 2, "soft", 0.4),
                circ(78, y + 12, 6, DARK if RIGHT_BEFORE[i] else RED, None if RIGHT_BEFORE[i] else REDINK),
                bar(94, y + 2, 36, 20, "soft"), bar(136, y + 2, 36, 20, "soft"),
                *card(180, y, BEFORE[i]),
                *card(330, y, AFTER[i]),
                bar(386, y + 2, 36, 20, "soft"), bar(428, y + 2, 36, 20, "soft"),
                circ(484, y + 12, 6, DARK if RIGHT_AFTER[i] else RED, None if RIGHT_AFTER[i] else REDINK)]
        j = AFTER.index(BEFORE[i])
        out.append(line(228, y + 12, 326, ry(j) + 12))
    return out


# ---- figure a2b: thermometers and shoes ----
def thermo(x, y, fill):
    return [box(x, y, 16, 70, "", [], fill="white", rx=8), bar(x + 5, y + 26, 6, 42, "pri"), dot(x + 8, y + 80, 11, fill)]


def shoe(x, y):
    return [path(f"M{x} {y+34} L{x} {y+8} C{x} {y+2} {x+6} {y} {x+12} {y+4} L{x+30} {y+14} C{x+44} {y+20} {x+70} {y+20} {x+84} {y+26} C{x+92} {y+29} {x+94} {y+34} {x+94} {y+34} Z", fill="soft")]


def ruler(x, y, w=100):
    out = [box(x, y, w, 16, "", [], fill="white", rx=3)]
    out += [line(x + 8 + k * 12, y, x + 8 + k * 12, y + (8 if k % 2 else 5)) for k in range((w - 10) // 12 + 1)]
    return out


# ---- figure a2c: real Corbel applicants, income against loan, both on doubling scales ----
REAL = [(130.9, 241.4), (130.9, 269.8), (163.9, 192.9), (178.4, 187.3), (185.2, 177.3), (185.2, 213.0), (204.0, 221.3), (209.9, 241.4), (215.6, 187.3), (215.6, 199.0), (215.6, 241.4), (215.6, 254.2), (221.1, 205.7), (226.4, 221.3), (231.6, 150.4), (231.6, 199.0), (231.6, 213.0), (236.6, 172.7), (241.5, 177.3), (246.2, 177.3), (246.2, 213.0), (250.8, 157.1), (259.7, 157.1), (259.7, 164.5), (259.7, 172.7), (259.7, 221.3), (264.0, 138.7), (268.1, 164.5), (268.1, 199.0), (272.2, 144.3), (272.2, 147.3), (272.2, 182.1), (272.2, 192.9), (276.2, 160.7), (276.2, 164.5), (276.2, 187.3), (280.1, 126.4), (280.1, 164.5), (280.1, 182.1), (280.1, 192.9), (283.9, 199.0), (287.6, 150.4), (287.6, 160.7), (287.6, 168.5), (287.6, 172.7), (291.2, 153.7), (291.2, 164.5), (291.2, 168.5), (291.2, 213.0), (294.8, 144.3), (294.8, 182.1), (294.8, 187.3), (298.3, 177.3), (298.3, 192.9), (301.7, 157.1), (305.1, 136.1), (308.4, 150.4), (308.4, 164.5), (311.6, 164.5), (311.6, 192.9), (314.8, 138.7), (314.8, 199.0), (321.0, 128.7), (326.9, 85.0), (326.9, 187.3), (326.9, 205.7), (329.8, 157.1), (329.8, 164.5), (338.3, 187.3), (343.7, 117.9), (348.9, 168.5), (351.5, 126.4), (351.5, 141.5), (351.5, 153.7), (351.5, 182.1), (354.0, 133.5), (359.0, 119.9), (359.0, 153.7), (363.8, 103.5), (363.8, 122.0), (363.8, 160.7), (366.1, 108.6), (366.1, 131.1), (366.1, 136.1), (381.7, 115.9), (381.7, 117.9), (383.9, 164.5), (390.1, 122.0), (392.1, 133.5), (392.1, 187.3), (405.6, 106.8), (416.5, 144.3), (431.5, 128.7), (433.1, 164.5), (440.9, 76.7), (448.3, 91.5)]
MIXED = [(241.5, 269.8), (255.3, 94.3), (259.7, 95.8), (121.5, 150.4), (130.9, 153.7), (268.1, 103.5), (171.3, 147.3), (351.5, 221.3), (236.6, 119.9), (191.7, 90.2), (171.3, 138.7), (215.6, 115.9), (291.2, 95.8), (209.9, 124.2), (394.1, 205.7), (411.1, 213.0)]


PAGE = dict(
 level=2, accent="its traps", aud=["Analysts, data scientists, risk and compliance reviewers, product owners", "No code: the exercise runs in the page"],
 agenda=["Importance by shuffling, related columns, and applicants who could not exist", "Shuffle and re-rank: an importance check"],
 desc="Shuffle one column and count how much accuracy a model loses: that is the column's importance. Learn why related columns share or lose credit, why two equally accurate models can rank columns differently, and why shuffling scores applicants who could not exist.",
 sub="The data scientist's first global question is usually: which columns matter most? The common answer is to shuffle one column at a time and count how much accuracy the model loses. The method is simple and works on any model. It can also mislead in two ways you can learn to spot: related columns, and applicants who could not exist.",
 intro_h2="Where this session sits",
 intro="Session 1 sorted the questions. This session answers a <strong>global</strong> one, about the model as a whole: what does it rely on across all applicants? The example is <strong>Corbel Credit, a constructed small lender</strong>. Its 2,000 applicants, its two models and its people are made up for teaching. The papers quoted are real and were read on 19 December 2026. <strong>Importance by shuffling</strong>, also called permutation importance, is the accuracy a model loses when one column is shuffled.",
 win="You leave with an importance check you can run on a model you know: the ranking, the related columns named next to it, what it was compared with, and what each number does not tell you.",
 parts=[
  dict(covers="importance by shuffling", h2="Shuffle one column, count what is lost", mins=5,
   lede="Take applicants the model has already scored. Shuffle one column, say debt ratio, so each person gets someone else's value. Keep every other column as it was. Score them again. If the model now gets more decisions wrong, it was relying on that column. The accuracy it loses is that column's importance.",
   fig=fig("a2a", 340, "A toy table of six people. Each row has two grey cards for columns that stay put and one amber card for the column being shuffled. Lines show the amber cards changing places between the left copy and the right copy. Before the shuffle, 5 of 6 decisions are right; after it, 3 of 6. On the right, two bars: the part lost is marked in amber and is the column's importance.", "shuffle one column, and the accuracy it costs is its importance", [
     label(40, 40, "BEFORE", "A"), label(330, 40, "AFTER ONE SHUFFLE", "A"),
     *toy_rows(),
     label(40, 290, "Each row is one person. Only the amber cards", "S"), label(40, 306, "change places. Dark dot: right decision. Red: wrong.", "S"),
     label(560, 40, "RIGHT DECISIONS, TOY NUMBERS", "A"),
     label(560, 76, "Before: 5 of 6", "L"), bar(560, 86, 250, 22, "soft"),
     label(560, 140, "After shuffling one column: 3 of 6", "L"), bar(560, 150, 150, 22, "soft"), bar(716, 150, 94, 22, "mint"),
     label(716, 196, "The lost part is the", "B"), label(716, 214, "column's importance", "B"),
     label(560, 252, "Repeat the shuffle a few times", "S"), label(560, 268, "and average the loss.", "S"),
     label(40, 332, "A toy example with six made-up people, drawn for this figure. Not Corbel numbers.", "N")]),
   cards=[("live", "Where the idea comes from", 3, "<p>Breiman described the method in his 2001 paper on random forests. He wrote that \"A forest of trees is impenetrable as far as simple interpretations of its mechanism go.\" His way in: after each tree is built, \"the values of the mth variable in the out-of-bag examples are randomly permuted\", which means shuffled, and the error is measured again. The same idea works on any model today. You only need to be able to score it.</p>"),
     ("live", "What the number means", 3, "<p><strong>Accuracy</strong> here is the share of decisions that matched who repaid. Corbel's loan model gets 68.0% of its 2,000 applicants right. If shuffling one column brings that down by a few points, those points are the column's importance. The number is about this model on these applicants: how much the model leans on the column. It does not say the column causes repayment, or that the model is right to use it. Accuracy is one of several ways to score a model; the others are covered in <a href=\"https://phoebefu6.github.io/learn-model-evaluation-with-phoebe/\">Model Evaluation</a>.</p>"),
     ("self", "Shuffle more than once", 2, "<p>One shuffle is one random draw, so the loss moves a little from draw to draw. Shuffle several times with fixed seeds and average; Corbel's exercise averages five fixed shuffles. A small value below zero means the shuffled column did slightly better by chance: read it as no importance. Use applicants the model was not trained on when you can.</p>")],
   story="<strong>One forest, a thousand trees.</strong> Breiman's 2001 paper showed importance from \"a single run of a forest with 1,000 trees and no test set\". He used the examples each tree had not seen, called out-of-bag, so no separate test set was needed. The output was \"the percent increase in misclassification rate as compared to the out-of-bag rate (with all variables intact).\" That is the recipe in the exercise below: the error with the column intact, against the error with it shuffled."),
  dict(covers="related columns", h2="Related columns split the credit", mins=5,
   lede="Corbel's income and loan amount move together: people with higher incomes tend to borrow more (the correlation of their logarithms is 0.76). When two columns carry related information, the importance each one gets depends on what else is in the model. Importance describes this model. It does not describe the world.",
   fig=fig("a2b", 340, "Two toy examples. Left: two thermometers in the same room, used to decide whether to switch the heating on. A model that reads both gives each a medium bar of importance. A model that reads thermometer A only gives it one long bar. Right: a shoe and a ruler. Will the shoe fit? A model that reads shoe size and foot length gives shoe size a long bar. A model that reads shoe size only gives it a short bar.", "the same column can gain or lose importance when its partner leaves", [
     label(40, 34, "TWO THERMOMETERS, ONE ROOM", "A"),
     *thermo(48, 50, "mint"), *thermo(90, 50, "soft"),
     label(140, 78, "Both read the same air.", "S"), label(140, 96, "Question: switch the heating on?", "S"),
     label(40, 176, "Model that reads both", "L"),
     bar(40, 186, 110, 20, "mint"), label(158, 201, "thermometer A", "S"),
     bar(40, 212, 100, 20, "soft"), label(148, 227, "thermometer B", "S"),
     label(40, 262, "Model that reads A only", "L"),
     bar(40, 272, 220, 20, "mint"), label(268, 287, "thermometer A", "S"),
     line(445, 30, 445, 300, dash=True),
     label(470, 34, "WILL THE SHOE FIT?", "A"),
     *shoe(474, 56), *ruler(474, 112),
     label(600, 78, "Shoe size only means", "S"), label(600, 96, "something next to foot length.", "S"),
     label(470, 176, "Model that reads both", "L"),
     bar(470, 186, 210, 20, "mint"), label(688, 201, "shoe size", "S"),
     bar(470, 212, 190, 20, "soft"), label(668, 227, "foot length", "S"),
     label(470, 262, "Model that reads shoe size only", "L"),
     bar(470, 272, 40, 20, "mint"), label(518, 287, "shoe size", "S"),
     label(40, 332, "Toy examples, made up for this figure. Bar length: accuracy lost when the column is shuffled.", "N")]),
   cards=[("live", "Two models, one set of applicants", 3, "<p>Corbel's data scientist rebuilt the loan model without income and called it Model B. The one in use is Model A. Model B is just as accurate: 68.0%, the same as Model A. Fisher, Rudin and Dominici wrote in 2019 that the important variables for one well-performing model \"may be unimportant for another model.\" Their answer is to report a range over many models that fit equally well: \"model class reliance (MCR) as the range of VI values across all well-performing model in a prespecified class.\" VI means variable importance. The exercise below compares Corbel's two models.</p>"),
     ("live", "A lean towards related columns", 3, "<p>Strobl and colleagues found in 2008 that importance measures in random forests \"show a bias towards correlated predictor variables\", partly from \"the unconditional permutation scheme\": shuffling one column freely, without regard to the columns it moves with. Their fix, <strong>conditional importance</strong>, shuffles a column only among applicants with similar values of its related columns. They report it \"reflects the true impact of each predictor variable more reliably than the original marginal approach.\"</p>"),
     ("self", "Ask which model, then which columns", 2, "<p>Before you read a ranking, write down the pairs of columns that move together, and any related column that was left out of the model. If you can, rebuild the model without one column of a pair and compare the rankings at the same accuracy. Strobl and colleagues had warned in 2007 that built-in forest measures \"are not reliable in situations where potential predictor variables vary in their scale of measurement or their number of categories.\"</p>")],
   story="<strong>Reliance on race, without opening the model.</strong> Fisher, Rudin and Dominici applied model class reliance to criminal records from Broward County, used to predict reoffending, and asked how much well-performing models rely on sex and race. Their point: \"MCR can be used to help inform VI for unknown, proprietary models.\" The idea is that if every model that fits the data well must rely on a column, a closed model that fits as well is likely to rely on it too."),
  dict(covers="applicants who could not exist", h2="Shuffling makes applicants who could not exist", mins=5,
   lede="Shuffling gives each person someone else's income while they keep their own loan. Because the two move together, some of those mixes are people no lender has seen: a large loan on a small income, or a tiny loan on a large one. The model still scores them, and their scores go into the importance.",
   fig=fig("a2c", 360, "A scatter of real Corbel applicants, income across and loan up, both on scales that double at each tick. The real applicants sit in a band between two dashed lines: a loan of 12% of income and a loan of 95% of income. Red dots are the same applicants after their income was shuffled: they land outside the band, where no real applicant is. On the right, two bars: 7.6% of rows are impossible after shuffling income, 8.2% after shuffling loan amount.", "a shuffle mixes columns that belong together, and the model scores the result", [
     label(40, 34, "loan (k)", "S"),
     line(90, 46, 90, 290), line(90, 290, 516, 290),
     *[label(82, y + 4, t, "S", "end") for t, y in (("4", 269.8), ("10", 205.7), ("20", 157.1), ("40", 108.6), ("80", 60.0))],
     *[label(x, 306, t, "S", "middle") for t, x in (("20", 139.8), ("40", 259.7), ("80", 379.6), ("160", 499.5))],
     label(303, 324, "income (k a year)", "S", "middle"),
     line(90, 180.9, 388.5, 60, dash=True), line(179.8, 290, 510, 156.3, dash=True),
     *[circ(x, y, 3.2, "#C9C5E8", "#4A3FB5") for x, y in REAL],
     *[circ(x, y, 4.4, RED, REDINK) for x, y in MIXED],
     label(396, 62, "95% of income", "S"), label(452, 192, "12% of income", "S"),
     label(570, 52, "IMPOSSIBLE AFTER ONE SHUFFLE", "A"),
     label(570, 90, "Income shuffled", "L"), box(570, 100, 182, 22, "", [], fill="red", rx=6), label(760, 116, "7.6%", "R"),
     label(570, 152, "Loan amount shuffled", "L"), box(570, 162, 197, 22, "", [], fill="red", rx=6), label(775, 178, "8.2%", "R"),
     label(570, 222, "Share of the 2,000 shuffled rows with a", "S"), label(570, 238, "loan-to-income ratio no real applicant has.", "S"),
     circ(576, 272, 3.2, "#C9C5E8", "#4A3FB5"), label(588, 276, "a real applicant (one in 20 drawn)", "S"),
     circ(576, 294, 4.4, RED, REDINK), label(588, 298, "after shuffling income, outside the band", "S"),
     label(40, 350, "Constructed Corbel numbers. The dashed lines are the lowest and highest loan-to-income ratios of real applicants.", "N")]),
   cards=[("live", "The case against shuffling", 3, "<p>Hooker, Mentch and Zhou's 2021 paper \"reviews and advocates against the use of permute-and-predict (PaP) methods\". Shuffling one column of a related pair means \"forcing the original model to extrapolate to regions where there is little to no data\": to score people unlike anyone it learned from. They warn that these methods \"can vastly over-emphasize correlated features in both variable importance measures and partial dependence plots.\" Session 4 meets the same problem in partial dependence.</p>"),
     ("live", "The other side", 3, "<p>Not everyone agrees the free shuffle is wrong. Janzing and colleagues argued in 2020, writing about Shapley values, that \"unconditional rather than conditional expectations provide the right notion of dropping features\": to learn what a model does with one column, change only that column. Strobl's conditional shuffle keeps the mixes realistic but answers a different question. Both positions are held by serious researchers, and the argument is not settled. Say which kind you computed.</p>"),
     ("self", "Count the impossible rows", 2, "<p>For a model you know, pick a related pair. Write what real looks like: in Corbel's data, every applicant's loan is between 12% and 95% of their income. Shuffle one column of the pair, and count the rows that fall outside. If the share is large, print it next to the importance, so the reader knows how much of the number comes from people who could not exist.</p>")],
   story="<strong>Two requests back.</strong> A constructed Corbel model validator received an importance chart with no notes. Their reply asked for two things: for income and for loan amount, the share of shuffled rows that no real applicant could have; and the same chart for Model B, built without income. Neither request needs new software, and both change how the chart is read. The exercise below answers them.")],
 demo=dict(h2="Shuffle and re-rank", lede="Shuffle each of Corbel's six columns in the exercise, first under Model A, then under Model B, which was built without income. Compare the two rankings, answer four questions, then plan an importance check for a model you know. The output is an importance check: the ranking, the related columns, and what it was compared with.",
  fig=fig("a2d", 236, "Four steps: rank the columns under Model A, switch to Model B and compare, answer four questions, plan an importance check.", "rank, compare, check, plan", [
     bar(40, 44, 96, 14, "soft"), bar(40, 64, 76, 14, "soft"), bar(40, 84, 56, 14, "mint"), bar(40, 104, 30, 14, "soft"),
     label(88, 156, "Rank under A", "B", "middle"), label(88, 174, "6 min", "S", "middle"), arrow(150, 80, 192, 80),
     bar(206, 44, 60, 14, "soft"), bar(206, 64, 44, 14, "mint"), bar(282, 44, 56, 14, "soft"), bar(282, 64, 12, 14, "mint"),
     label(272, 156, "Switch to B", "L", "middle"), label(272, 174, "6 min", "S", "middle"), arrow(352, 80, 394, 80),
     cells(408, 40, 2, 4, 32, 18, {(0, 1): "mint", (2, 1): "mint"}), label(440, 156, "Four questions", "L", "middle"), label(440, 174, "4 min", "S", "middle"), arrow(484, 80, 526, 80),
     doc(542, 34, 66, 84, "mint", 4), label(575, 156, "Plan a check", "L", "middle"), label(575, 174, "6 min", "S", "middle"),
     label(30, 222, "A ranking without the model it came from and the columns left out is half a ranking.", "N")]),
  widget='    <div id="xai-bench" data-mode="importance"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Rank under Model A.</strong> Six minutes. In the exercise, press <em>Model A (in use)</em>. Write the six columns in the order the chart shows, with the points each one costs when shuffled. Note the accuracy above the chart.", "★ Model A's ranking, after you have tried", """
Accuracy 68.0%
Missed payments    6.32
Debt ratio         4.66
Loan amount        4.43
Income             2.13
Credit history     0.35
Years at address   0.16"""),
   ("<strong>Switch to Model B.</strong> Six minutes. Press <em>Model B (built without income)</em>. Write the new points next to the old ones. Then, under <em>Look closer at</em>, press <em>Income</em> and then <em>Loan amount</em>, and read the line under the chart about impossible applicants.", "★ The two rankings side by side, after you have tried", """
                  A      B
Accuracy        68.0%  68.0%
Missed payments  6.32   6.03
Debt ratio       4.66   5.01
Loan amount      4.43   0.55
Income           2.13   0.00
Credit history   0.35   0.22
Years at address 0.16  -0.35

Same accuracy. Loan amount lost 88% of
its importance when income left. In
Model A a loan counts as large or small
next to the income; alone it says less.
Below zero: chance, read it as none."""),
   ("<strong>Four questions.</strong> Four minutes. Answer the four questions under the exercise from what it shows. Then press <em>Check my answers</em>.", "★ The answers, after you have tried", """
1 Missed payments
2 Loan amount
3 It falls by more than half
  (4.43 to 0.55 points)
4 88.8%  (same accuracy, yet the two
         models disagree on 11.2% of
         applicants)"""),
   ("<strong>Plan an importance check.</strong> Six minutes. Open <code>corbel-applicants.csv</code> from <a href=\"https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter\">the starter</a>, or use paper, and find the two columns that move together. Then pick a model you know at work. Write: its columns, the pairs that move together, what you would compare (the model as built, and the model rebuilt without one column of a pair), and how you would count impossible rows. Ask a partner which pair they would test first.",)],
  bad=("A ranking with nothing next to it", "Importance check, Model B\nRanking: as in the chart\nRelated columns: not checked\nCompared with: nothing\nConclusion: income costs nothing when\nshuffled, so income does not matter\nfor repayment.\n\nWhat did the chart actually measure?")),
 scripts=SCRIPTS,
 home_h2="Before session 3", home=["Find an importance chart for a model you know. Write down how it was computed: by shuffling, or by a measure built into the model.", "List the columns in that model that move together, and any related column that was left out.", "If you can, rebuild the model without one column of a related pair and compare the two rankings at the same accuracy.", "Read the abstract of Hooker, Mentch and Zhou, 2021, and its title, which names what they want instead."],
 quiz=[dict(q="Shuffling one column costs your model almost no accuracy. What can you safely say?", a=2, o=["The column has nothing to do with the outcome", "The column can be dropped from every model", "This model, with its other columns, does not lean on it", "The column must be a proxy for another one"], why="Importance by shuffling describes one model. A related column may be carrying the same signal, and another model could rely on this one heavily."),
  dict(q="Two models are equally accurate but rank the same column very differently. Which ranking is right?", a=0, o=["Both: each describes its own model, not the world", "The one that has more columns", "The one that was built first", "Neither: a ranking cannot change between models"], why="Fisher, Rudin and Dominici's point: a column important for one well-performing model may be unimportant for another. Report which model the ranking belongs to."),
  dict(q="Income and loan amount move together. What happens when you shuffle income on its own?", a=3, o=["Loan amount is shuffled along with it", "The model refuses to score the new rows", "Accuracy can only go up", "Some rows pair a loan with an income no real applicant has, and the model scores them"], why="A free shuffle breaks the link between related columns. The model is asked about people unlike anyone it learned from, and those scores go into the importance.")],
 sources=[(1, "Importance by shuffling; the forest is impenetrable", "Breiman L, Random Forests, Machine Learning 45(1), 2001 (quotes from the January 2001 author preprint). Read 19 December 2026"), (1, "Built-in forest measures not reliable with differing scales or categories", "Strobl C et al., BMC Bioinformatics 8:25, 2007 (abstract)"), (1, "A bias towards correlated predictors; conditional importance", "Strobl C et al., BMC Bioinformatics 9:307, 2008 (abstract)"), (1, "Important for one model, unimportant for another; model class reliance", "Fisher A, Rudin C, Dominici F, Journal of Machine Learning Research 20(177), 2019 (abstract)"), (1, "Permute-and-predict forces extrapolation", "Hooker G, Mentch L, Zhou S, Statistics and Computing 31(6), 2021 (abstract)"), (1, "Unconditional expectations as the right way to drop features", "Janzing D, Minorics L, Bloebaum P, AISTATS 2020 (abstract)"), (1, "Every accuracy, importance and impossible share in the exercise", "Calculated in the page from the constructed applicants; a separate Python program gives the same results"), (0, "Corbel Credit, its applicants, its two models and its team", "Constructed for teaching")],
 cheat=[("Importance by shuffling", "Accuracy lost when one column is shuffled."), ("Global", "About the model, across everyone."), ("This model", "Not the world, and not a cause."), ("Related columns", "They share credit, or matter as a pair."), ("Impossible rows", "Count them; print the share."), ("Compare", "Rebuild without one column, same accuracy.")],
 next="Importance ranks columns for the whole model. Session 3 explains one decision at a time with Shapley values, and meets related columns and impossible applicants again from a different side.")

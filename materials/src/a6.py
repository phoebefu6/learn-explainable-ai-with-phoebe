from pagelib import *

SCRIPTS = '<script src="../assets/model-data.js?v=1"></script>\n<script src="../assets/model-live.js?v=1"></script>\n'


def hint(y, name, pct):
    """one bar of figure a6b: 3px a percentage point"""
    return [label(470, y, name, "S"), bar(470, y + 6, pct * 3, 16, "soft"), label(476 + pct * 3, y + 19, f"{pct}%", "S")]


PAGE = dict(
 level=3, accent="mislead", aud=["Analysts, data scientists, risk and compliance reviewers, product owners", "No code: the exercise runs in the page"],
 agenda=["How explanations can be gamed, what language models show and hide, looking inside, and building readable models", "Review the explanation vendor's pitch"],
 desc="An explanation can look convincing and still not match what drove the output. See how post-hoc explanations can be gamed, what attention maps and written reasoning in language models do and do not show, and how to review an explanation product before you buy it.",
 sub="Five sessions built explanations you could check: you computed every number yourself. Most explanations you meet at work are not like that. A vendor's dashboard draws them, or a language model writes them in fluent sentences. This session asks how an explanation can mislead, and how to test one before you trust it.",
 intro_h2="Where this session sits",
 intro="Session 5 wrote a \"what would change it\" line from Corbel's own model. This session reviews explanations made by other people and other models. The example is <strong>Corbel Credit, a constructed small lender</strong>; its applicants, its models and the vendor pitching to it are made up for teaching. The papers and rules quoted are real and were read on 19 December 2026. Nothing here is legal advice. <strong>Faithfulness</strong> means whether an explanation matches what actually drove the output. A <strong>proxy</strong> is a column that carries the same signal as another column. A <strong>post-hoc</strong> explanation is one computed from outside a model after it is built.",
 win="You leave with a one-page review of an explanation product: each claim checked, the question to ask the vendor for every claim that cannot stand as written, and the same review for an explanation you use.",
 parts=[
  dict(covers="explanations that can be gamed", h2="An explanation can be gamed", mins=5,
   lede="LIME and SHAP explain a model by asking it about many slightly changed inputs and watching the answers. Those changed inputs often look unlike real applicants. A model built to notice them can give one answer to real cases and a different, harmless-looking answer to the explainer.",
   fig=fig("a6a", 310, "Real applicants and made-up probe points both go to a detector that asks: is this a probe? Real cases go to a biased model, marked red. Probes go to an innocent model. The explanation tool only sees the innocent model's answers, so the explanation on its screen looks clean.", "the explainer only sees the face the model shows it", [
     person(40, 44, "soft", 0.6), person(72, 44, "soft", 0.6), person(104, 44, "soft", 0.6),
     label(40, 106, "Real applicants", "L"),
     dot(48, 176, 5, "soft"), dot(76, 164, 5, "soft"), dot(98, 186, 5, "soft"), dot(124, 170, 5, "soft"), dot(62, 196, 5, "soft"), dot(112, 200, 5, "soft"),
     label(40, 228, "Made-up probe points", "L"), label(40, 246, "from LIME or SHAP", "S"),
     arrow(150, 76, 292, 128), arrow(150, 184, 292, 162),
     dial(300, 110, "mint"), label(335, 200, "Is this a probe?", "B", "middle"),
     arrow(376, 128, 494, 78), arrow(376, 164, 500, 204),
     cells(508, 50, 4, 2, 24, 16, {(0, 0): "red", (0, 1): "red", (1, 2): "red", (1, 3): "red"}),
     path("M502 44 L610 44 L610 104 L502 104 Z", color="#991B1B"),
     label(504, 124, "Biased model: real cases", "R"),
     cells(508, 180, 4, 2, 24, 16, {(0, 1): "soft", (1, 2): "soft"}),
     label(508, 248, "Innocent model: probes", "S"),
     arrow(612, 204, 688, 204),
     screen(694, 156, 150, 96), bar(708, 186, 90, 10, "soft"), bar(708, 202, 60, 10, "soft"), bar(708, 218, 40, 10, "soft"),
     label(769, 272, "The explanation looks clean", "S", "middle"),
     label(40, 300, "After Slack and colleagues, 2020: a toy drawing of their method, not their data.", "N")]),
   cards=[("live", "Fooling LIME and SHAP", 3, "<p>LIME, from Marco Ribeiro, Sameer Singh and Carlos Guestrin in 2016, explains one prediction \"by learning an interpretable model locally around the prediction.\" Dylan Slack and colleagues showed in 2020 that \"post hoc explanations techniques that rely on input perturbations, such as LIME and SHAP, are not reliable.\" Their scaffolding \"effectively hides the biases of any given classifier\". The model's predictions on real data \"still remain biased, but the post hoc explanations of the scaffolded classifier look innocuous.\"</p>"),
     ("live", "Fairwashing", 3, "<p>Ulrich Aivodji and colleagues named a related risk in 2019: fairwashing, \"promoting the false perception that a machine learning model respects some ethical values.\" They showed that \"one can obtain rule lists with high fidelity to the black-box model while being considerably less unfair at the same time.\" A simple model that copies an unfair one closely can look fair itself. Reading the reasons is not the same as testing the outcomes.</p>"),
     ("self", "Sanity checks", 2, "<p>A saliency map is a heatmap over an image that claims to show which pixels drove a prediction. Julius Adebayo and colleagues wrote in 2018 that \"reliance, solely, on visual assessment can be misleading.\" They found that \"some existing saliency methods are independent both of the model and of the data generating process.\" Their test is simple: scramble the model, and check that the explanation changes. If it does not, it was not explaining the model.</p>")],
   story="<strong>Reasons as evidence of fairness: both sides.</strong> US credit rules lean on stated reasons. Regulation B's interpretation says they \"must relate to and accurately describe the factors actually considered or scored\", and in 2022 the Consumer Financial Protection Bureau wrote that post-hoc explanations \"approximate models\" and that creditors \"must still be able to validate the accuracy of those approximations\". Slack and colleagues (2020), Aivodji and colleagues (2019) and Adebayo and colleagues (2018) showed ways an explanation can look right and be wrong. Whether reasons can serve as evidence of fairness is still argued."),
  dict(covers="attention and written reasoning", h2="Language models: attention and written reasoning", mins=5,
   lede="People point at two things to explain a language model. One is attention: weights that show which words the model looked at, often drawn as a heatmap. The other is the reasoning the model writes before it answers, also called chain of thought. Both look like explanations. Neither is one until it has been tested.",
   fig=fig("a6b", 250, "Left: a prompt with a hint marked in pale amber goes to a model, which writes step-by-step reasoning that never mentions the hint. Right: a bar chart from Chen and colleagues, 2025, of how often the reasoning admits using a hint it used: Claude 3.7 Sonnet 25% across all hints and 20% for misalignment hints; DeepSeek R1 39% across all hints and 29% for misalignment hints.", "the written reasoning often leaves out what changed the answer", [
     doc(40, 50, 90, 110, "white", 5), bar(52, 136, 66, 12, "mint"),
     arrow(138, 104, 186, 104), screen(190, 64, 90, 80),
     arrow(288, 96, 318, 80),
     speech(322, 34, 120, 70, "\"Comparing each option, B fits best.\""),
     label(40, 186, "A prompt with a hint", "L"), label(190, 168, "The model", "L"), label(322, 142, "No word about", "L"), label(322, 158, "the hint", "L"),
     label(470, 34, "HOW OFTEN THE REASONING ADMITS THE HINT", "A"),
     *hint(56, "Claude 3.7 Sonnet, all hints", 25), *hint(96, "DeepSeek R1, all hints", 39),
     *hint(136, "Claude 3.7 Sonnet, misalignment hints", 20), *hint(176, "DeepSeek R1, misalignment hints", 29),
     line(770, 50, 770, 206, dash=True), label(776, 66, "100%", "S"),
     label(40, 240, "Faithfulness scores from Chen and colleagues, 2025. The prompt and the reply on the left are a toy.", "N")]),
   cards=[("live", "Attention: both sides, 2019", 3, "<p>Sarthak Jain and Byron Wallace found that attention weights are \"frequently uncorrelated with gradient-based measures of feature importance\", and concluded that \"standard attention modules do not provide meaningful explanations and should not be treated as though they do.\" Sarah Wiegreffe and Yuval Pinter replied the same year that \"such a claim depends on one's definition of explanation\", proposed four tests, and argued \"that prior work does not disprove the usefulness of attention mechanisms for explainability.\" Both papers studied the recurrent text models of 2019, not today's large language models.</p>"),
     ("live", "Written reasoning", 3, "<p>Miles Turpin and colleagues reordered answer options so the right answer was always \"(A)\", which the models \"systematically fail to mention in their explanations.\" They wrote in 2023 that chain-of-thought explanations \"can systematically misrepresent the true reason for a model's prediction.\" Yanda Chen and colleagues gave reasoning models hints in 2025. The scores for how often the reasoning admitted a hint it used \"remain low (25% for Claude 3.7 Sonnet and 39% for DeepSeek R1)\".</p>"),
     ("self", "Sometimes faithful, under conditions", 2, "<p>The other side of the argument: Tamera Lanham and colleagues found in 2023 that models vary, \"sometimes relying heavily on the CoT and other times primarily ignoring it\", and that \"CoT can be faithful if the circumstances such as the model size and task are carefully chosen.\" They also found larger models \"produce less faithful reasoning on most tasks we study.\" Chen and colleagues still call reading the reasoning \"a promising way of noticing undesired behaviors during training and evaluations, but that it is not sufficient to rule them out.\" The question is open.</p>")],
   story="<strong>Plausible yet misleading.</strong> In Turpin and colleagues' experiments, a small bias hidden in the prompt changed the models' answers, and the written reasoning never mentioned it. Accuracy dropped \"by as much as 36% on a suite of 13 tasks\". Their conclusion: chain-of-thought explanations \"can be plausible yet misleading, which risks increasing our trust in LLMs without guaranteeing their safety.\" Fluent reasons are not a test."),
  dict(covers="looking inside, and readable by design", h2="Looking inside, or building it readable", mins=5,
   lede="There are two other routes. One opens the network and looks for the parts that do the work, a field called mechanistic interpretability. The other avoids the problem: build a model simple enough to read directly, so no separate explanation is needed. Researchers disagree about which route high-stakes decisions should take.",
   fig=fig("a6c", 316, "Left: a network of small nodes with a simpler replacement model traced over part of it. Below it, four prompts, one marked pale amber: the researchers report satisfying insight for about a quarter of the prompts they tried. Right: a readable model drawn as a small points table, one row per column, which a reviewer can read without a separate explanation.", "looking inside is research; a readable model needs no translator", [
     label(40, 34, "LOOKING INSIDE A LANGUAGE MODEL", "A"),
     *net({"a1": (70, 70, "soft"), "a2": (70, 120, "soft"), "a3": (70, 170, "soft"),
           "b1": (160, 60, "soft"), "b2": (160, 110, "mint"), "b3": (160, 160, "soft"), "b4": (160, 200, "soft"),
           "c1": (250, 90, "soft"), "c2": (250, 150, "mint"), "d1": (340, 120, "soft")},
          [("a1", "b1"), ("a1", "b2"), ("a2", "b2"), ("a2", "b3"), ("a3", "b3"), ("a3", "b4"), ("b1", "c1"), ("b2", "c1"), ("b2", "c2"), ("b3", "c2"), ("b4", "c2"), ("c1", "d1"), ("c2", "d1")]),
     doc(60, 228, 40, 50, "mint", 2), doc(114, 228, 40, 50, "white", 2), doc(168, 228, 40, 50, "white", 2), doc(222, 228, 40, 50, "white", 2),
     label(276, 250, "Insight for \"about a", "S"), label(276, 266, "quarter of the prompts\"", "S"),
     line(440, 40, 440, 290, dash=True),
     label(470, 34, "A MODEL BUILT TO BE READ", "A"),
     cells(470, 52, 2, 6, 60, 26), *[label(602, 87 + i * 26, t, "S") for i, t in enumerate(["Income band", "Loan amount band", "Debt ratio band", "Missed payments", "Credit history", "Years at address"])],
     label(470, 260, "Points per row, added up. The table", "S"), label(470, 276, "is the model, and the explanation.", "S"),
     label(40, 306, "Toy drawings. The quarter is from Lindsey and colleagues, 2025; the points table is not a Corbel model.", "N")]),
   cards=[("live", "Looking inside a language model", 3, "<p>Adly Templeton and colleagues at Anthropic reported in 2024 that a tool called a sparse autoencoder could find features, patterns inside the network that match ideas, in a large model, Claude 3 Sonnet. They warned \"not to read too much into the mere existence of such features\", and that \"This research is also very preliminary.\" Jack Lindsey and colleagues traced how a model reaches answers in 2025, and found \"satisfying insight for about a quarter of the prompts we've tried\". Their methods use a \"replacement model\" that \"incompletely and imperfectly captures the original.\" This is research, not something to ship in a credit notice.</p>"),
     ("live", "Build it readable: both sides", 3, "<p>Cynthia Rudin argued in 2019 that \"trying to explain black box models, rather than creating models that are interpretable in the first place, is likely to perpetuate bad practice and can potentially cause great harm to society.\" On the other side, Lundberg and Lee (2017) present SHAP as easing \"a tension between accuracy and interpretability\", Ribeiro and colleagues (2016) call LIME \"interpretable and faithful\", and Wachter and colleagues (2017) argue explanations can be given \"without opening the black box\". Corbel's own model is a short score formula, which is why sessions 3 to 5 could compute everything exactly. The argument is not settled.</p>"),
     ("self", "Who checks the explanation", 2, "<p>An explanation is a claim about a model, so it needs the same checking as the model: a test that it matches what drove the output, a record of which model version produced it, and someone independent who tries to break it. Validating models, and where an explanation fits in that work, is covered in <a href=\"https://phoebefu6.github.io/learn-model-risk-with-phoebe/\">Model Risk</a>. The tests from this session are a start: scramble the model, change the hint, remove the highlighted words.</p>")],
   story="<strong>Working backwards.</strong> In one case Lindsey and colleagues studied in 2025, the person writing the prompt suggested an answer. The model's written reasoning looked like working it out. Inside, they report, \"Claude works backwards from the human-suggested answer to infer what intermediate output would lead to that answer.\" The reasoning on the page and the computation underneath were different things, and only looking inside showed it.")],
 demo=dict(h2="Review the explanation vendor's pitch", lede="A constructed vendor wants to sell Corbel an explanation dashboard. Read its twelve claims in the exercise, flag every claim that should stop the purchase until it is answered, write the question to ask, then fill a one-page review for Corbel and for an explanation you use.",
  fig=fig("a6d", 236, "Four steps: read and flag the claims, write the question to ask for each flag, fill the review for Corbel, review an explanation you use.", "read it, question it, write it down, then do your own", [
     doc(40, 34, 66, 84, "white", 4), doc(60, 44, 66, 84, "white", 4),
     label(84, 156, "Read and flag", "L", "middle"), label(84, 174, "6 min", "S", "middle"), arrow(140, 78, 186, 78),
     speech(200, 40, 110, 50, "\"How was it tested?\""), label(255, 156, "The question to ask", "L", "middle"), label(255, 174, "6 min", "S", "middle"), arrow(326, 78, 372, 78),
     doc(388, 34, 66, 84, "mint", 4), label(421, 156, "The Corbel review", "L", "middle"), label(421, 174, "5 min", "S", "middle"), arrow(466, 78, 512, 78),
     person(528, 44, "soft"), screen(580, 44, 90, 66), label(600, 156, "Your own", "L", "middle"), label(600, 174, "5 min", "S", "middle"),
     label(30, 222, "A claim about an explanation is a claim about a model. Ask for the test.", "N")]),
  widget='    <div id="xai-bench" data-mode="review"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n',
  steps=[("<strong>Read and flag.</strong> Six minutes. In <em>Review the explanation vendor's pitch</em>, read the twelve claims. Press a claim to flag it if it should stop the purchase until it is answered. Some claims are fine as written. Then press <em>Check my review</em>.", "★ Corbel's flags, after you have tried", """
Flag: c1, c3, c4, c6, c7, c9, c10
      (seven claims that cannot stand
      as written)
Fine: c2, c5, c8, c11, c12
      (each still worth a spot check)"""),
   ("<strong>The question to ask.</strong> Six minutes. Press the <em>Show all</em> button that appears under your result. For each flagged claim, write one question to the vendor that asks for a test, not a promise. Use what sessions 2 to 6 showed.", "★ Four of Corbel's questions, after you have tried", """
c1  Which comparison group, and can
    the person who acts on it read it?
c3  What happens to the ranking when a
    related column is removed?
c6  How did you test that the written
    reasons match the decision?
c10 Show the individual curves, and
    split them by group."""),
   ("<strong>The Corbel review.</strong> Five minutes. Open <code>explanation-review-template.md</code> from <a href=\"https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter\">the starter</a>, or use paper. Fill it for the vendor's dashboard on Corbel's Model A.", "★ Corbel's review, five rows, after you have tried", """
Who reads it: the complaints team,
  the compliance officer, applicants
Global or local: both are offered
Compared with what: not stated; ask
Tested against what drove the output:
  no test shown; ask for one
Decision: do not use until c1, c3,
  c4, c6, c7, c9, c10 are answered"""),
   ("<strong>Your own.</strong> Five minutes. Fill the same template for one explanation you use or plan to buy: a dashboard, a reason code, a model's written answer. Ask a partner to pick the row you are least sure of, and name the test that would settle it.",)],
  bad=("A review that checked nothing", "Vendor: well known.\nDemo: clear and easy to read.\nQuestions asked: none.\nTests seen: none.\nDecision: buy.\n\nWhat would make this team stop using it?")),
 scripts=SCRIPTS,
 home_h2="After the sessions", home=["Pick one explanation your team ships. Scramble or retrain the model and check that the explanation changes.", "Ask a language model you use to explain an answer. Then change one detail in the prompt that should not matter, and compare both answer and reasoning.", "Fill the explanation review template for one more explanation, and share it with the model validator.", "Read the published abstract of Rudin, 2019, and one abstract from the other side. Write which you find more convincing for your model, and why."],
 quiz=[dict(q="A heatmap explanation looks the same after the model's weights are scrambled. What does that tell you?", a=2, o=["The model is very stable", "The heatmap is too detailed to read", "The explanation was not showing what this model learned", "The weights did not matter for the prediction"], why="Adebayo and colleagues' sanity check: if the explanation does not change when the model is scrambled, it is independent of the model."),
  dict(q="A language model writes clear reasons before its answer. What is the most you can say before any test?", a=0, o=["That these are the reasons it wrote, not that they drove the answer", "That the answer is correct", "That the model is faithful on similar prompts", "That attention weights would show the same reasons"], why="Turpin and colleagues and Chen and colleagues found written reasoning often leaves out what changed the answer. Lanham and colleagues found it can be faithful under conditions. Test it, for example by changing what the reasons say mattered."),
  dict(q="Rudin argues for building readable models; others argue for explaining complex ones. What step would both sides accept for a new credit model?", a=3, o=["Use the most accurate model and add SHAP", "Use a points table whatever it costs in accuracy", "Pick whichever the vendor recommends", "Build a readable model on the same data, compare it with the complex one, and record what each costs"], why="The disagreement is not settled. Comparing both on the same data puts the trade-off on the record instead of assuming it.")],
 sources=[(1, "Post hoc explanations that rely on input perturbations are not reliable; scaffolding", "Slack D et al., Fooling LIME and SHAP, AIES 2020 (abstract). Read 19 December 2026"), (1, "Fairwashing", "Aivodji U et al., Fairwashing: the risk of rationalization, ICML 2019 (abstract)"), (1, "Sanity checks; saliency methods independent of the model", "Adebayo J et al., Sanity Checks for Saliency Maps, arXiv 1810.03292, 2018 (abstract)"), (1, "LIME: an interpretable model locally around the prediction", "Ribeiro MT, Singh S, Guestrin C, arXiv 1602.04938, 2016 (abstract)"), (1, "Post-hoc explanations approximate models; reasons describe factors actually scored", "CFPB Circular 2022-03, endnote 1; 12 CFR Part 1002, Supplement I, comment 9(b)(2)-2"), (1, "Attention is not explanation; attention is not not explanation", "Jain S, Wallace BC, NAACL 2019; Wiegreffe S, Pinter Y, EMNLP 2019 (abstracts)"), (1, "Chain-of-thought explanations can misrepresent the true reason", "Turpin M et al., NeurIPS 2023 (arXiv 2305.04388, abstract)"), (1, "Faithful under conditions; less faithful as models grow", "Lanham T et al., Measuring Faithfulness in Chain-of-Thought Reasoning, arXiv 2307.13702, 2023 (abstract)"), (1, "Faithfulness scores of 25% and 39%", "Chen Y et al., Reasoning Models Don't Always Say What They Think, arXiv 2505.05410, 2025"), (1, "Features in Claude 3 Sonnet; very preliminary", "Templeton A et al., Scaling Monosemanticity, Transformer Circuits Thread, 21 May 2024"), (1, "About a quarter of the prompts; working backwards", "Lindsey J et al., On the Biology of a Large Language Model, Transformer Circuits Thread, 27 March 2025"), (1, "Design inherently interpretable models; great harm", "Rudin C, Nature Machine Intelligence 1, 2019 (publisher abstract)"), (0, "Corbel Credit, its vendor and its twelve claims", "Constructed for teaching")],
 cheat=[("Faithfulness", "Does it match what drove the output?"), ("Gamed", "A model can show the explainer a different face."), ("Sanity check", "Scramble the model; the explanation must change."), ("Attention", "Argued both ways; test it."), ("Written reasoning", "Often leaves out what mattered."), ("Readable by design", "The model is its own explanation.")],
 next="That is the end of the six sessions. You can now ask who wants an explanation, compute one, test it, and review one someone else sells. An explanation is one piece of evidence that a model can be trusted. Checking the whole model, from data to monitoring, is the subject of the Model Risk sessions linked in part 3.")

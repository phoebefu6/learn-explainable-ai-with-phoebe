from pagelib import *


def asker(x, said, role, need):
    """one column: what they ask, the person, who they are, what they need"""
    return [speech(x, 40, 176, 58, said),
            person(x + 66, 120, "soft"),
            label(x + 88, 210, role, "B", "middle"),
            label(x + 88, 228, need, "S", "middle"),
            arrow(x + 88, 238, x + 88, 266)]


PAGE = dict(
 level=2, accent="what for", aud=["Analysts, data scientists, risk and compliance reviewers, product owners", "No code: a pen and paper is enough"],
 agenda=["Who asks why, the two kinds of explanation, and what the rules ask for", "The explanation map"],
 desc="Before choosing an explanation method, ask who wants the explanation and what they will do with it. Four people ask a loan model why, and each needs a different answer. Learn the difference between explaining one decision and explaining a model, and read what US and EU rules say about reasons.",
 sub="A loan model declines an applicant. The applicant asks why. So does the compliance officer, the data scientist who built it and the person who checks it. They are asking four different questions, and one chart cannot answer all of them. This session sorts the questions before any method appears.",
 intro_h2="Where this session sits",
 intro="These sessions are about one question: why did a model give this output, and can you trust the answer? The example is <strong>Corbel Credit, a constructed small lender</strong> with one loan model, made up for teaching. Its 2,000 applicants, its two models and its people are not real. The papers and rules quoted are real and were read on 19 December 2026. Nothing here is legal advice. An <strong>explanation</strong> is an answer to \"why did the model give this output?\". A <strong>column</strong>, also called a feature, is one thing the model reads about an applicant, such as income.",
 win="You leave with an explanation map for one model you know: who asks why, what each person will do with the answer, whether they need one decision explained or the whole model, and the form the answer should take.",
 parts=[
  dict(covers="who asks why", h2="Four people ask the same model why", mins=5,
   lede="Corbel's model gives each applicant a score from 0 to 100 and approves at 60. One applicant scores 53.8 and is declined. Four people now ask why. Each will do something different with the answer, so each needs a different answer.",
   fig=fig("a1a", 344, "Four people stand in a row, each with a speech bubble. The applicant asks why they were declined and needs something they can act on. The compliance officer asks for the main reasons and needs specific reasons for the notice. The data scientist asks what the model relies on and needs to find errors. The model validator asks whether the explanation is true and needs a test. Arrows go down from all four to one loan model.", "one model, four questions", [
     *asker(40, "\"Why was I declined?\"", "The applicant", "something to act on"),
     *asker(250, "\"What are the main reasons?\"", "The compliance officer", "reasons for the notice"),
     *asker(460, "\"What does it rely on?\"", "The data scientist", "errors to fix"),
     *asker(670, "\"Is that explanation true?\"", "The model validator", "a test"),
     box(40, 272, 806, 40, "", ["Corbel's loan model: a score from 0 to 100, approve at 60"], fill="mint", center=True),
     label(40, 330, "Constructed. The same decision, four questions.", "N")]),
   cards=[("live", "Ask what they will do with it", 3, "<p>The applicant will change something, or complain. The compliance officer will write a notice. The data scientist will fix the model or the data. The model validator will approve or reject the method. An explanation is good when the person can do their job with it. Finale Doshi-Velez and Been Kim define interpretability as \"the ability to explain or to present in understandable terms to a human\", and argue that \"Not all ML systems require interpretability.\"</p>"),
     ("live", "People ask why this, instead of that", 3, "<p>Tim Miller reviewed research from philosophy and psychology on how people explain. His first finding: \"Explanations are contrastive\". In his words, \"people do not ask why event P happened, but rather why event P happened instead of some event Q.\" The applicant is really asking why they were declined <em>instead of approved</em>. Session 3 shows that the answer depends on which \"approved\" you compare them with.</p>"),
     ("self", "Plain words first", 2, "<p>Write down each person's question in their own words before you pick a method. If you cannot say what the person will do with the answer, you are not ready to choose how to explain. Miller also found that people \"rarely, if ever, expect an explanation that consists of an actual and complete cause of an event.\" Most people want a few reasons, not all of them.</p>")],
   story="<strong>The reason that is not a reason.</strong> In a constructed Corbel complaint, the declined applicant received a letter saying they \"did not reach the minimum score\". The US rule for credit notices, Regulation B, says statements that an applicant \"failed to achieve a qualifying score on the creditor's credit scoring system are insufficient.\" A score is the output. The applicant asked what drove it."),
  dict(covers="one decision or the whole model", h2="One decision, or the whole model", mins=5,
   lede="Some questions are about one decision: why this applicant. Others are about the model as a whole: what it relies on across everyone. The first is called a local explanation, the second a global one. Most mistakes start when a global answer is handed to someone with a local question.",
   fig=fig("a1b", 358, "Left, global: a crowd of small applicants above one bar chart of what the model relies on across all of them, four columns ranked. Right, local: one applicant above their own bars, some pushing the score up and some down, ending at 53.8. Between them a dashed line.", "the crowd's answer is not one person's answer", [
     label(40, 34, "GLOBAL: THE WHOLE MODEL", "A"),
     *[person(40 + i * 34, 52, "soft", 0.6) for i in range(10)],
     bar(40, 118, 300, 22, "soft"), label(350, 134, "column 1", "S"),
     bar(40, 150, 236, 22, "soft"), label(286, 166, "column 2", "S"),
     bar(40, 182, 222, 22, "soft"), label(272, 198, "column 3", "S"),
     bar(40, 214, 110, 22, "soft"), label(160, 230, "column 4", "S"),
     label(40, 296, "For the data scientist and", "L"), label(40, 314, "the model validator", "L"),
     line(470, 40, 470, 318, dash=True),
     label(500, 34, "LOCAL: ONE DECISION", "A"),
     person(500, 60, "mint"),
     label(560, 66, "average", "S"), bar(650.0, 50, 121.0, 20, "soft"), label(777.0, 66, "63.7", "S"),
     label(560, 94, "loan", "S"), bar(732.8, 78, 38.2, 20, "mint"), label(777.0, 94, "-20.1", "S"),
     label(560, 122, "missed", "S"), bar(732.8, 106, 12.2, 20, "soft"), label(751.0, 122, "+6.4", "S"),
     label(560, 150, "income", "S"), bar(745.0, 134, 12.0, 20, "soft"), label(762.9, 150, "+6.3", "S"),
     label(560, 178, "history", "S"), bar(750.9, 162, 6.1, 20, "mint"), label(762.9, 178, "-3.2", "S"),
     label(560, 206, "debt ratio", "S"), bar(750.9, 190, 5.1, 20, "soft"), label(762.0, 206, "+2.7", "S"),
     label(560, 234, "address", "S"), bar(752.0, 218, 4.0, 20, "mint"), label(762.0, 234, "-2.1", "S"),
     label(560, 262, "score", "S"), bar(650.0, 246, 102.2, 20, "red"), label(758.2, 262, "53.8, declined", "R"),
     label(500, 296, "For the applicant and", "L"), label(500, 314, "the compliance officer", "L"),
     label(40, 344, "Constructed Corbel numbers, applicant 1313 against all applicants. Pale amber: pulls the score down.", "N")]),
   cards=[("live", "Local answers for people about themselves", 3, "<p>The applicant and the compliance officer need a <strong>local</strong> explanation: the reasons for this one decision. A chart of what matters across all applicants does not tell this applicant why they were declined. Their reasons can differ from the model's overall pattern. The columns that matter most across everyone need not be the ones that pulled this applicant down. Session 2 ranks Corbel's columns for the whole model.</p>"),
     ("live", "Global answers for people about the model", 3, "<p>The data scientist and the model validator need a <strong>global</strong> explanation as well: what the model relies on, where it behaves strangely, and whether that makes sense. Zachary Lipton questioned the \"oft-made assertions that linear models are interpretable and that deep neural networks are not\", and named \"transparency to humans and post-hoc explanations as competing notions.\" A <strong>post-hoc</strong> explanation is one computed after the model is built, from the outside.</p>"),
     ("self", "Explaining is not justifying", 2, "<p>An explanation says what drove the output. It does not say the output was right or fair. A model can be explained perfectly and still rely on something it should not. Keep the two questions apart: \"why did it say this?\" and \"should it say this?\". Session 6 returns to explanations offered as proof of fairness.</p>")],
   story="<strong>Build it simple, or explain it afterwards?</strong> Cynthia Rudin argued in 2019 that for high-stakes decisions \"The way forward is to design models that are inherently interpretable.\" Scott Lundberg and Su-In Lee presented their 2017 method, SHAP, as an answer to \"a tension between accuracy and interpretability\". Both positions are held by serious researchers, and the argument is not settled. Session 6 sets them side by side."),
  dict(covers="what the rules ask for", h2="What the rules ask for, in their own words", mins=5,
   lede="Credit is one of the places where explanations are written into rules. Read what the texts say, not what people say they say. The words matter: \"specific reasons\", \"main elements of the decision\", \"meaningful information about the logic involved\". None of them names a method.",
   fig=fig("a1c", 300, "Three documents side by side. United States, Regulation B: specific principal reasons, and more than four is not likely to help. European Union AI Act, Article 86: clear and meaningful explanations of the role of the AI system. GDPR Articles 22 and 15: human intervention, and meaningful information about the logic involved. Below, a notice letter to the applicant with four lines.", "three texts, and none of them names a method", [
     doc(40, 40, 70, 88, "white", 4), label(124, 60, "US, Regulation B", "B"), label(124, 80, "specific, principal reasons", "S"), label(124, 98, "more than four: not likely", "S"), label(124, 114, "to help", "S"),
     doc(330, 40, 70, 88, "white", 4), label(414, 60, "EU AI Act, Article 86", "B"), label(414, 80, "clear and meaningful", "S"), label(414, 98, "explanations of the role", "S"), label(414, 114, "of the AI system", "S"),
     doc(620, 40, 70, 88, "white", 4), label(704, 60, "GDPR, Art. 22 and 15", "B"), label(704, 80, "human intervention;", "S"), label(704, 98, "meaningful information", "S"), label(704, 114, "about the logic involved", "S"),
     arrow(75, 140, 300, 196), arrow(365, 140, 380, 186), arrow(655, 140, 470, 196),
     doc(320, 190, 120, 84, "mint", 4), label(454, 214, "The notice to the applicant:", "L"), label(454, 232, "the main reasons, in words", "S"), label(454, 248, "they can act on", "S"),
     label(40, 292, "Short phrases from the texts, read 19 December 2026. Not legal advice.", "N")]),
   cards=[("live", "United States: specific reasons", 3, "<p>Regulation B says the statement of reasons \"must be specific and indicate the principal reason(s) for the adverse action.\" Its official interpretation adds that \"disclosure of more than four reasons is not likely to be helpful to the applicant\" and that the reasons \"must relate to and accurately describe the factors actually considered or scored\". In 2022 the US Consumer Financial Protection Bureau wrote that \"A creditor's lack of understanding of its own methods is therefore not a cognizable defense\".</p>"),
     ("live", "European Union: the role of the system", 3, "<p>The EU AI Act lists systems used \"to evaluate the creditworthiness of natural persons or establish their credit score\" as high-risk (Annex III, point 5(b)). Article 86 gives an affected person \"the right to obtain from the deployer clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken.\" A 2026 amendment, Regulation (EU) 2026/1744, moved the high-risk obligations for Annex III systems to 2 December 2027. For the Act in depth, see <a href=\"https://phoebefu6.github.io/learn-ai-governance-with-phoebe/\">AI Governance &amp; the EU AI Act</a>.</p>"),
     ("self", "The GDPR wording", 2, "<p>People often say the GDPR gives a \"right to explanation\". Article 22 does not use those words. It gives a right \"not to be subject to a decision based solely on automated processing\" with significant effects, with exceptions, and \"at least the right to obtain human intervention\". Article 15(1)(h) gives a right to \"meaningful information about the logic involved\". Read the articles themselves before quoting them in a meeting.</p>")],
   story="<strong>The checklist is not enough.</strong> In 2023 the Consumer Financial Protection Bureau said lenders using complex models could not simply pick from the sample list of reasons: \"Creditors that simply select the closest, but nevertheless inaccurate, identifiable factors from the checklist of sample reasons are not in compliance with the law.\" The bureau's website now marks that circular as archived (last modified 11 April 2025). It still shows what a regulator expected a reason to be: specific, and true to the model.")],
 demo=dict(h2="The explanation map", lede="Build an explanation map for Corbel's loan model, then for a model you know. For each person who asks why: their question in their words, what they will do with the answer, whether it is about one decision or the whole model, and the form the answer should take.",
  fig=fig("a1d", 236, "Four steps: list who asks, write each question and what they will do, mark one decision or the whole model, choose the form.", "who asks, what for, local or global, what form", [
     *[person(40 + i * 26, 44, "soft", 0.7) for i in range(3)], label(84, 156, "Who asks", "B", "middle"), label(84, 174, "5 min", "S", "middle"), arrow(148, 78, 190, 78),
     speech(204, 40, 110, 50, "\"Why?\""), label(259, 156, "Question and use", "L", "middle"), label(259, 174, "7 min", "S", "middle"), arrow(330, 78, 372, 78),
     person(388, 44, "mint", 0.7), dot(440, 60, 5, "soft"), dot(456, 60, 5, "soft"), dot(472, 60, 5, "soft"), dot(440, 78, 5, "soft"), dot(456, 78, 5, "soft"), dot(472, 78, 5, "soft"),
     label(430, 156, "Local or global", "L", "middle"), label(430, 174, "4 min", "S", "middle"), arrow(500, 78, 542, 78),
     doc(560, 34, 66, 84, "mint", 4), label(593, 156, "The form", "L", "middle"), label(593, 174, "6 min", "S", "middle"),
     label(30, 222, "Choose the method last. It is the answer to a question someone has to ask first.", "N")]),
  widget="",
  steps=[("<strong>Who asks.</strong> Five minutes. List everyone who might ask why Corbel's model declined an applicant. Include people outside the team: the applicant, a complaints handler, a regulator.", "★ Corbel's list, after you have tried", """
The applicant
The complaints team
The compliance officer
The credit risk lead
The data scientist
The model validator
A regulator, after a complaint"""),
   ("<strong>Question and use.</strong> Seven minutes. For each person, write their question in their own words, and the one thing they will do with the answer.", "★ Three rows of Corbel's map", """
Applicant: "Why was I declined?"
  Will: change something, or complain
Compliance officer: "Main reasons?"
  Will: write the notice
Model validator: "Is the
  explanation true?"
  Will: approve or reject the method"""),
   ("<strong>Local or global.</strong> Four minutes. Mark each question L (one decision) or G (the whole model). Some are both. Circle any person who would be given a G answer to an L question today.", "★ Corbel, after you have tried", """
Applicant            L
Complaints team      L
Compliance officer   L, and G for
                     the list of reasons
Credit risk lead     G
Data scientist       G, then L
Model validator      G and L"""),
   ("<strong>The form.</strong> Six minutes. For each person, choose the form: a few reasons in words, a chart, a number, a \"what would change it\" sentence. Then fill <code>explanation-review-template.md</code> from <a href=\"https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter\">the starter</a> for one model you know, or use paper. Ask a partner which person on your map would be least satisfied.",)],
  bad=("An explanation plan nobody can use", "Audience: everyone.\nMethod: SHAP chart on the dashboard.\nLocal or global: not decided.\nApplicant notice: \"score below threshold\".\n\nDone?")),
 home_h2="Before session 2", home=["Ask one person who uses a model you know what they would want to know when it gets a case wrong. Write their words down.", "Find a notice or message your organisation sends after an automated decision, and count its reasons.", "Read Article 22 of the GDPR or 12 CFR 1002.9 in full. They are short.", "Write one question about your model that only a global explanation can answer."],
 quiz=[dict(q="A declined applicant receives a chart of the five columns that matter most across all applicants. What is wrong with it?", a=1, o=["It shows too few columns", "It answers a question about the whole model, not about this applicant's decision", "Charts are not allowed in a notice", "It should show the model's accuracy"], why="The applicant asked a local question. A global chart can rank columns this applicant does not even have a problem with."),
  dict(q="Tim Miller found that explanations are contrastive. For a declined applicant, what does that mean in practice?", a=3, o=["The explanation should list every column", "The explanation should use contrasting colours", "The explanation should compare two models", "The applicant wants to know why declined instead of approved, so the answer depends on what approved looks like"], why="\"Why P instead of Q\": the Q is a comparison group. Session 3 shows that changing it changes the reasons."),
  dict(q="Which statement about the rules quoted in this session is accurate?", a=0, o=["None of them names a specific explanation method", "They all require SHAP values", "They all use the words \"right to explanation\"", "They only apply to deep learning models"], why="Regulation B asks for specific principal reasons, the EU AI Act for clear and meaningful explanations of the system's role, the GDPR for meaningful information about the logic. The method is your choice, and you must be able to defend it.")],
 sources=[(1, "Interpretability defined; not all ML systems require it", "Doshi-Velez F, Kim B, Towards A Rigorous Science of Interpretable Machine Learning, arXiv 1702.08608, 2017. Read 19 December 2026"), (1, "Explanations are contrastive; people rarely expect a complete cause", "Miller T, Explanation in artificial intelligence: Insights from the social sciences, Artificial Intelligence 267, 2019 (quotes from the arXiv preprint)"), (1, "Linear models and transparency vs post-hoc explanations", "Lipton ZC, The Mythos of Model Interpretability, ACM Queue 16(3), 2018 (abstract)"), (1, "Specific principal reasons; a qualifying score is insufficient", "12 CFR 1002.9 (Regulation B), eCFR text as of 1 December 2026"), (1, "More than four reasons not likely helpful; reasons must describe factors actually scored", "12 CFR Part 1002, Supplement I, comment 9(b)(2)"), (1, "Lack of understanding of its own methods is not a defence", "Consumer Financial Protection Bureau, Circular 2022-03, 26 May 2022"), (1, "The sample checklist is not enough", "Consumer Financial Protection Bureau, Circular 2023-03, 19 September 2023 (marked archived)"), (1, "Article 86 and Annex III point 5(b)", "Regulation (EU) 2024/1689 (AI Act), Official Journal 12 July 2024"), (1, "High-risk obligations for Annex III from 2 December 2027", "Regulation (EU) 2026/1744 (Digital Omnibus on AI), Official Journal 24 July 2026"), (1, "Articles 22 and 15(1)(h)", "Regulation (EU) 2016/679 (GDPR)"), (1, "Design inherently interpretable models; a tension between accuracy and interpretability", "Rudin C, Nature Machine Intelligence, 2019; Lundberg SM, Lee SI, NeurIPS 2017 (abstracts)"), (0, "Corbel Credit, its applicants and its complaint", "Constructed for teaching")],
 cheat=[("Ask first", "Who asks, and what will they do with it?"), ("Contrastive", "Why this, instead of that?"), ("Local", "One decision."), ("Global", "The whole model."), ("Explain is not justify", "Why it said it is not whether it should."), ("The rules", "Specific reasons; no method named.")],
 next="The data scientist's first global question is usually: which columns matter most? Session 2 answers it by shuffling one column at a time, and shows how two related columns can make the ranking mislead.")

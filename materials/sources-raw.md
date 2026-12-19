# Explainable AI - raw source notes

Compiled 19 December 2026 for the free six-session course (constructed case: Corbel Credit, a small lender with one loan-approval model). Every quote below was copied from the text of the original (arXiv abstract record, publisher abstract, official legal text, regulator page or the author's own PDF) that was opened on 19 December 2026, unless the line says NOT VERIFIED.

House rules for this file:
- Quotes are word for word. The only change: en dashes and em dashes in the originals are written here as plain hyphens (house style). Double hyphens used as dashes in arXiv abstracts are kept as printed.
- "Abstract" means the abstract as served by the arXiv API record, the publisher page, or the abstract deposited with Crossref / PubMed; "full text" means the body of the paper (arXiv PDF or HTML, publisher page, official journal).
- NOT VERIFIED = could not open the original. Nothing from those items is quoted.
- Numbers are given with their denominators exactly as stated.
- Venue and page numbers come from Crossref, the publisher page or PMLR unless marked "(venue from arXiv comment)".

---

## Session 1 - Who asks for an explanation

### S1. Doshi-Velez and Kim 2017 - a rigorous science of interpretability

- Citation: Doshi-Velez F, Kim B. Towards A Rigorous Science of Interpretable Machine Learning. arXiv:1702.08608 (position paper).
- Date published: arXiv v1 28 February 2017; v2 2 March 2017.
- URL: https://arxiv.org/abs/1702.08608 (abstract via arXiv API record; full text https://arxiv.org/pdf/1702.08608, 13 pages)
- Read 19 December 2026 (abstract and full text).
- Quotes:
  1. Abstract: "However, despite the interest in interpretability, there is very little consensus on what interpretable machine learning is and how it should be measured."
  2. Section 1, Definition: "we define interpretability as the ability to explain or to present in understandable terms to a human."
  3. Section 2: "We argue that the need for interpretability stems from an incompleteness in the problem formalization, creating a fundamental barrier to optimization and evaluation."
  4. Section 2 heading text: "Not all ML systems require interpretability."
- Key numbers: three-level evaluation taxonomy (Section 3): application-grounded ("Real humans, real tasks"), human-grounded, functionally-grounded.

### S2. Miller 2019 - explanation and the social sciences (contrastive explanations)

- Citation: Miller T. Explanation in artificial intelligence: Insights from the social sciences. Artificial Intelligence. 2019;267:1-38. doi:10.1016/j.artint.2018.07.007. Preprint arXiv:1706.07269.
- Date published: journal issue February 2019 (Crossref); arXiv v1 22 June 2017, v3 15 August 2018.
- URL: https://arxiv.org/abs/1706.07269 (full text https://arxiv.org/pdf/1706.07269, 66 pages). Publisher page not opened; journal metadata via Crossref.
- Read 19 December 2026 (arXiv abstract and full text).
- Quotes:
  1. Abstract: "it is fair to say that most work in explainable artificial intelligence uses only the researchers' intuition of what constitutes a `good' explanation."
  2. Section 1, Major Findings, finding 1: "Explanations are contrastive"
  3. Section 1, Major Findings, finding 1: "That is, people do not ask why event P happened, but rather why event P happened instead of some event Q."
  4. Section 1, Major Findings, finding 2: "people rarely, if ever, expect an explanation that consists of an actual and complete cause of an event."
  5. Section 1, Major Findings, finding 3: "Probabilities probably don't matter"
- Key numbers: four major findings listed in Section 1 (contrastive; selected; probabilities probably don't matter; social).
- Teaching note: quotes are from the arXiv preprint (v3). Check wording against the journal version before printing on a page.

### S3. Lipton 2018 - The Mythos of Model Interpretability

- Citation: Lipton ZC. The Mythos of Model Interpretability. ACM Queue. 2018;16(3):31-57. doi:10.1145/3236386.3241340. Earlier version presented at the 2016 ICML Workshop on Human Interpretability in Machine Learning (WHI 2016); arXiv:1606.03490.
- Date published: Queue issue June 2018 (Crossref); arXiv v1 10 June 2016, v3 6 March 2017.
- URL: https://arxiv.org/abs/1606.03490 (abstract via arXiv API record). Queue page not opened; metadata via Crossref.
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "And yet the task of interpretation appears underspecified."
  2. Abstract: "Despite this ambiguity, many papers proclaim interpretability axiomatically, absent further explanation."
  3. Abstract: "identifying transparency to humans and post-hoc explanations as competing notions."
  4. Abstract: "question the oft-made assertions that linear models are interpretable and that deep neural networks are not."
- Key numbers: none.

### S4. US Regulation B, 12 CFR 1002.9 - adverse action notice and statement of specific reasons

- Citation: 12 CFR 1002.9 Notifications (Regulation B, Equal Credit Opportunity Act), Bureau of Consumer Financial Protection. Current eCFR text; the part shows amendments at 91 FR 21668 (22 April 2026) and 91 FR 23607 (1 May 2026) to other sections.
- Date: eCFR point-in-time text as of 1 December 2026.
- URL: https://www.ecfr.gov/current/title-12/chapter-X/part-1002/section-1002.9 (read via the eCFR versioner API, https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-12.xml?part=1002)
- Read 19 December 2026.
- Quotes:
  1. 1002.9(a)(1)(i): "A creditor shall notify an applicant of action taken within: (i) 30 days after receiving a completed application concerning the creditor's approval of, counteroffer to, or adverse action on the application"
  2. 1002.9(a)(2)(i)-(ii): "(i) A statement of specific reasons for the action taken; or (ii) A disclosure of the applicant's right to a statement of specific reasons within 30 days, if the statement is requested within 60 days of the creditor's notification."
  3. 1002.9(b)(2): "The statement of reasons for adverse action required by paragraph (a)(2)(i) of this section must be specific and indicate the principal reason(s) for the adverse action."
  4. 1002.9(b)(2): "Statements that the adverse action was based on the creditor's internal standards or policies or that the applicant, joint applicant, or similar party failed to achieve a qualifying score on the creditor's credit scoring system are insufficient."
- Key numbers: notice within 30 days of a completed application; reasons on request within 30 days if requested within 60 days; 90 days after a counteroffer not accepted.

### S5. Regulation B Official Interpretation, Supplement I, comment 9(b)(2)

- Citation: 12 CFR Part 1002, Supplement I (Official Interpretations), Paragraph 9(b)(2), comments 1-9.
- Date: eCFR text as of 1 December 2026.
- URL: https://www.ecfr.gov/current/title-12/chapter-X/part-1002/appendix-Supplement%20I%20to%20Part%201002 (read via the same eCFR versioner API file as S4)
- Read 19 December 2026.
- Quotes:
  1. Comment 9(b)(2)-1: "The regulation does not mandate that a specific number of reasons be disclosed, but disclosure of more than four reasons is not likely to be helpful to the applicant."
  2. Comment 9(b)(2)-2: "The specific reasons disclosed under §§ 1002.9(a)(2) and (b)(2) must relate to and accurately describe the factors actually considered or scored by a creditor."
  3. Comment 9(b)(2)-3: "A creditor need not describe how or why a factor adversely affected an applicant."
  4. Comment 9(b)(2)-4: "Moreover, no factor that was a principal reason for adverse action may be excluded from disclosure."
  5. Comment 9(b)(2)-5: "One method is to identify the factors for which the applicant's score fell furthest below the average score for each of those factors achieved by applicants whose total score was at or slightly above the minimum passing score."
- Key numbers: "more than four reasons" not likely helpful (9(b)(2)-1; repeated as "combined total of four reasons" in 9(b)(2)-7). FCRA credit-score disclosure: "up to four key factors" (or up to five if inquiries are a key factor), and that FCRA disclosure does not satisfy the ECOA reasons requirement (9(b)(2)-9).
- Teaching note: comment 9(b)(2)-5 is the regulator's own two "reason-selecting" methods (compare against applicants just above the cutoff, or against all applicants). Both are baseline-comparison methods, which ties directly to the SHAP baseline debate in Session 3.

### S6. CFPB Circular 2022-03 - complex algorithms do not excuse adverse action notices

- Citation: Consumer Financial Protection Bureau. Consumer Financial Protection Circular 2022-03: Adverse action notification requirements in connection with credit decisions based on complex algorithms. 26 May 2022.
- Date published: 26 May 2022 (date printed on page).
- URL: https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/ (live page opened; no withdrawn or archived banner seen. Full text read from the Wayback Machine capture of 2 January 2025: https://web.archive.org/web/20250102163519/https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/ because the live site refused automated full-text download)
- Read 19 December 2026.
- Quotes:
  1. Response: "Yes. ECOA and Regulation B require creditors to provide statements of specific reasons to applicants against whom adverse action is taken."
  2. Response: "Thus, ECOA and Regulation B do not permit creditors to use complex algorithms when doing so means they cannot provide the specific and accurate reasons for adverse actions."
  3. Analysis: "A creditor's lack of understanding of its own methods is therefore not a cognizable defense against liability for violating ECOA and Regulation B's requirements."
  4. Endnote 1: "While some creditors may rely upon various post-hoc explanation methods, such explanations approximate models and creditors must still be able to validate the accuracy of those approximations, which may not be possible with less interpretable models."
- Key numbers: none.
- Status note: the live page showed no withdrawal banner on 19 December 2026. Circular 2023-03 (S7) is marked archived. Do not state the legal status of either circular beyond what the pages show.

### S7. CFPB Circular 2023-03 - sample-form checklists are not enough

- Citation: Consumer Financial Protection Bureau. Consumer Financial Protection Circular 2023-03: Adverse action notification requirements and the proper use of the CFPB's sample forms provided in Regulation B. 19 September 2023.
- Date published: 19 September 2023 (date printed on page).
- URL: https://www.consumerfinance.gov/compliance/circulars/circular-2023-03-adverse-action-notification-requirements-and-the-proper-use-of-the-cfpbs-sample-forms-provided-in-regulation-b/ (live page opened: it shows "Archived content" and "Page last modified Apr. 11, 2025", and does not show the text). Full text read from the Wayback Machine capture of 2024: https://web.archive.org/web/2024/https://www.consumerfinance.gov/compliance/circulars/circular-2023-03-adverse-action-notification-requirements-and-the-proper-use-of-the-cfpbs-sample-forms-provided-in-regulation-b/
- Read 19 December 2026.
- Quotes:
  1. Question presented: "When using artificial intelligence or complex credit models, may creditors rely on the checklist of reasons provided in CFPB sample forms for adverse action notices even when those sample reasons do not accurately or specifically identify the reasons for the adverse action?"
  2. Response: "No, creditors may not rely on the checklist of reasons provided in the sample forms (currently codified in Regulation B) to satisfy their obligations under ECOA if those reasons do not specifically and accurately indicate the principal reason(s) for the adverse action."
  3. Analysis: "Creditors that simply select the closest, but nevertheless inaccurate, identifiable factors from the checklist of sample reasons are not in compliance with the law."
  4. Analysis: "Specificity is particularly important when creditors utilize complex algorithms."
- Key numbers: none.
- Status note: archived by the CFPB (banner on live page, last modified 11 April 2025). Teach it as "what the CFPB said in 2023", not as current guidance.

### S8. EU AI Act, Regulation (EU) 2024/1689 - Article 86 and Annex III point 5(b)

- Citation: Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence. OJ L, 2024/1689, 12.7.2024.
- Date: adopted 13 June 2024; published in the Official Journal 12 July 2024.
- URL: https://eur-lex.europa.eu/eli/reg/2024/1689/oj (eur-lex refused automated reading; the identical Official Journal text was read from the EU Publications Office cellar, http://publications.europa.eu/resource/celex/32024R1689, file L_202401689EN.000101.fmx.xml)
- Read 19 December 2026 (original OJ text, not a consolidated version).
- Quotes:
  1. Article 86(1): "Any affected person subject to a decision which is taken by the deployer on the basis of the output from a high-risk AI system listed in Annex III, with the exception of systems listed under point 2 thereof, and which produces legal effects or similarly significantly affects that person in a way that they consider to have an adverse impact on their health, safety or fundamental rights shall have the right to obtain from the deployer clear and meaningful explanations of the role of the AI system in the decision-making procedure and the main elements of the decision taken."
  2. Article 86(3): "This Article shall apply only to the extent that the right referred to in paragraph 1 is not otherwise provided for under Union law."
  3. Annex III, point 5(b): "AI systems intended to be used to evaluate the creditworthiness of natural persons or establish their credit score, with the exception of AI systems used for the purpose of detecting financial fraud;"
  4. Recital 58: "AI systems used to evaluate the credit score or creditworthiness of natural persons should be classified as high-risk AI systems, since they determine those persons' access to financial resources or essential services such as housing, electricity, and telecommunication services."
  5. Article 113: "It shall apply from 2 August 2026."
- Key numbers: general application date 2 August 2026 (Article 113); Article 6(1) obligations from 2 August 2027. Exception to Annex III point 5(b): fraud detection.
- Teaching note: Article 86 asks for "the role of the AI system" and "the main elements of the decision", which is closer to a principal-reasons notice than to a full model explanation.

### S8a. Regulation (EU) 2026/1744 - Digital Omnibus on AI (the date change)

- Citation: Regulation (EU) 2026/1744 of 8 July 2026 (Digital Omnibus on AI), OJ L 24.7.2026, amending Regulation (EU) 2024/1689.
- URL: http://publications.europa.eu/resource/celex/32026R1744 (read 19 December 2026 for learn-ai-healthcare-with-phoebe, sources-raw S27; carried over here).
- Quote: new Article 113 point (c), Chapter III Sections 1-3 apply from "(i) 2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III" and "(ii) 2 August 2028 as regards AI systems classified as high-risk pursuant to Article 6(1) and Annex I".
- Teaching use: the high-risk obligations for credit scoring (Annex III point 5(b)) apply from 2 December 2027, not 2 August 2026. Whether Article 86 (Chapter IX) moved too was NOT checked: do not state when Article 86 applies.

### S9. GDPR, Regulation (EU) 2016/679 - Article 22 (and Article 15(1)(h))

- Citation: Regulation (EU) 2016/679 (General Data Protection Regulation), OJ L 119, 4.5.2016.
- Date: adopted 27 April 2016; applies from 25 May 2018.
- URL: https://eur-lex.europa.eu/eli/reg/2016/679/oj (eur-lex refused automated reading; the same OJ text read from the EU Publications Office cellar, http://publications.europa.eu/resource/celex/32016R0679)
- Read 19 December 2026.
- Quotes:
  1. Article 22(1): "The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her."
  2. Article 22(2)(a): "is necessary for entering into, or performance of, a contract between the data subject and a data controller;"
  3. Article 22(3): "at least the right to obtain human intervention on the part of the controller, to express his or her point of view and to contest the decision."
  4. Article 15(1)(h): "meaningful information about the logic involved, as well as the significance and the envisaged consequences of such processing for the data subject."
- Key numbers: three exceptions in Article 22(2) (contract, Union or Member State law, explicit consent).
- Teaching note: Article 22 itself does not contain the words "right to explanation". The phrase that people point to is in Article 15(1)(h) and recital 71 (recital 71 not quoted here).

---

## Session 2 - Feature importance

### S10. Breiman 2001 - Random Forests (permutation importance)

- Citation: Breiman L. Random Forests. Machine Learning. 2001;45(1):5-32. doi:10.1023/A:1010933404324.
- Date published: October 2001 (Crossref). Author preprint dated January 2001.
- URL: https://link.springer.com/article/10.1023/A:1010933404324 (blocked by a bot check). Read the author's preprint PDF: https://www.stat.berkeley.edu/~breiman/randomforest2001.pdf (33 pages).
- Read 19 December 2026 (author preprint; journal metadata via Crossref).
- Quotes:
  1. Abstract: "Internal estimates are also used to measure variable importance."
  2. Section 10: "A forest of trees is impenetrable as far as simple interpretations of its mechanism go."
  3. Section 10: "After each tree is constructed, the values of the mth variable in the out-of-bag examples are randomly permuted and the out-of-bag data is run down the corresponding tree."
  4. Section 10: "The output is the percent increase in misclassification rate as compared to the out-of-bag rate (with all variables intact)."
- Key numbers: importance estimates from "a single run of a forest with 1,000 trees and no test set" (Section 10).
- Teaching note: quotes come from the January 2001 preprint, not the typeset journal article. Check page wording before putting section numbers on a page.

### S11. Strobl, Boulesteix, Zeileis, Hothorn 2007 - bias in random forest variable importance

- Citation: Strobl C, Boulesteix AL, Zeileis A, Hothorn T. Bias in random forest variable importance measures: illustrations, sources and a solution. BMC Bioinformatics. 2007;8:25. doi:10.1186/1471-2105-8-25. PMID 17254353; PMCID PMC1796903.
- Date published: 25 January 2007.
- URL: https://pubmed.ncbi.nlm.nih.gov/17254353/ (abstract read via PubMed efetch)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Background: "We show that random forest variable importance measures are a sensible means for variable selection in many applications, but are not reliable in situations where potential predictor variables vary in their scale of measurement or their number of categories."
  2. Abstract, Results: "the results are misleading because suboptimal predictor variables may be artificially preferred in variable selection."
  3. Abstract, Conclusion: "When this method is applied using subsampling without replacement, the resulting variable importance measures can be used reliably for variable selection"
- Key numbers: two mechanisms named (biased split selection in individual trees; effects of bootstrap sampling with replacement).

### S12. Strobl, Boulesteix, Kneib, Augustin, Zeileis 2008 - conditional variable importance

- Citation: Strobl C, Boulesteix AL, Kneib T, Augustin T, Zeileis A. Conditional variable importance for random forests. BMC Bioinformatics. 2008;9:307. doi:10.1186/1471-2105-9-307. PMID 18620558; PMCID PMC2491635.
- Date published: 11 July 2008.
- URL: https://pubmed.ncbi.nlm.nih.gov/18620558/ (abstract read via PubMed efetch)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract, Background: "However, these variable importance measures show a bias towards correlated predictor variables."
  2. Abstract, Results: "an additional advantage for correlated predictor variables induced by the unconditional permutation scheme that is employed in the computation of the variable importance measure."
  3. Abstract, Conclusion: "The resulting conditional variable importance reflects the true impact of each predictor variable more reliably than the original marginal approach."
- Key numbers: two mechanisms ("(i) A preference for the selection of correlated predictors in the tree building process and (ii)" the permutation scheme).

### S13. Hooker, Mentch, Zhou 2021 - Unrestricted permutation forces extrapolation

- Citation: Hooker G, Mentch L, Zhou S. Unrestricted permutation forces extrapolation: variable importance requires at least one more model, or there is no free variable importance. Statistics and Computing. 2021;31(6). doi:10.1007/s11222-021-10057-z. arXiv:1905.03151.
- Date published: online 29 October 2021 (Crossref); arXiv v1 1 May 2019, v2 7 October 2021.
- URL: https://arxiv.org/abs/1905.03151 (abstract via arXiv API record; the same abstract is deposited with Crossref)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "This paper reviews and advocates against the use of permute-and-predict (PaP) methods for interpreting black box functions."
  2. Abstract: "numerous studies have found that these tools can produce diagnostics that are highly misleading, particularly when there is strong dependence among features."
  3. Abstract: "breaking dependencies between features in hold-out data places undue emphasis on sparse regions of the feature space by forcing the original model to extrapolate to regions where there is little to no data."
  4. Abstract: "PaP metrics can vastly over-emphasize correlated features in both variable importance measures and partial dependence plots."
- Key numbers: none in abstract.

### S14. Fisher, Rudin, Dominici 2019 - model class reliance (optional)

- Citation: Fisher A, Rudin C, Dominici F. All Models are Wrong, but Many are Useful: Learning a Variable's Importance by Studying an Entire Class of Prediction Models Simultaneously. Journal of Machine Learning Research. 2019;20(177):1-81. arXiv:1801.01489.
- Date published: 2019 (JMLR); arXiv v1 4 January 2018, v5 23 December 2019.
- URL: https://arxiv.org/abs/1801.01489 (abstract via arXiv API record; journal reference from arXiv record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "important variables for one well-performing model (for example, a linear model ... with a fixed coefficient vector ...) may be unimportant for another model."
  2. Abstract: "we propose model class reliance (MCR) as the range of VI values across all well-performing model in a prespecified class."
  3. Abstract: "In this application, MCR can be used to help inform VI for unknown, proprietary models."
- Key numbers: application data set is Broward County criminal records (recidivism, reliance on sex and race).
- Note: quote 1 elides two LaTeX formulas with "..."; the abstract's "all well-performing model" is printed as is.

---

## Session 3 - SHAP

### S15. Shapley 1953 - A value for n-person games (citation only)

- Citation: Shapley LS. A Value for n-Person Games. In: Kuhn HW, Tucker AW (eds). Contributions to the Theory of Games, Volume II (Annals of Mathematics Studies 28). Princeton University Press; 1953. pp. 307-318. doi:10.1515/9781400881970-018.
- Date published: 1953.
- URL: https://doi.org/10.1515/9781400881970-018 (metadata via Crossref; chapter text not opened; no abstract deposited)
- Read 19 December 2026 (metadata only).
- Quotes: none (citation only, as requested).

### S16. Lundberg and Lee 2017 - SHAP

- Citation: Lundberg SM, Lee SI. A Unified Approach to Interpreting Model Predictions. Advances in Neural Information Processing Systems 30 (NIPS 2017). arXiv:1705.07874.
- Date published: arXiv v1 22 May 2017; v2 25 November 2017; conference December 2017.
- URL: https://arxiv.org/abs/1705.07874 (abstract via arXiv API record); NeurIPS proceedings page https://papers.nips.cc/paper_files/paper/2017/hash/8a20a8621978632d76c43dfd28b67767-Abstract.html opened (title confirmed).
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "the highest accuracy for large modern datasets is often achieved by complex models that even experts struggle to interpret, such as ensemble or deep learning models, creating a tension between accuracy and interpretability."
  2. Abstract: "SHAP assigns each feature an importance value for a particular prediction."
  3. Abstract: "theoretical results showing there is a unique solution in this class with a set of desirable properties."
  4. Abstract: "The new class unifies six existing methods"
- Key numbers: unifies six existing methods.

### S17. Lundberg et al. 2020 - TreeSHAP, from local explanations to global understanding

- Citation: Lundberg SM, Erion G, Chen H, DeGrave A, Prutkin JM, Nair B, Katz R, Himmelfarb J, Bansal N, Lee SI. From local explanations to global understanding with explainable AI for trees. Nature Machine Intelligence. 2020;2(1):56-67. doi:10.1038/s42256-019-0138-9. Preprint arXiv:1905.04610 ("Explainable AI for Trees: From Local Explanations to Global Understanding").
- Date published: online 17 January 2020.
- URL: https://www.nature.com/articles/s42256-019-0138-9 (publisher abstract)
- Read 19 December 2026 (publisher abstract).
- Quotes:
  1. Abstract: "Tree-based machine learning models such as random forests, decision trees and gradient boosted trees are popular nonlinear predictive models, yet comparatively little attention has been paid to explaining their predictions."
  2. Abstract: "(1) A polynomial time algorithm to compute optimal explanations based on game theory."
  3. Abstract: "show how combining many high-quality local explanations allows us to represent global structure while retaining local faithfulness to the original model."
- Key numbers: three contributions; applied to three medical machine learning problems.

### S18. Janzing, Minorics, Bloebaum 2020 - observational vs interventional

- Citation: Janzing D, Minorics L, Bloebaum P. Feature relevance quantification in explainable AI: A causal problem. Proceedings of AISTATS 2020, PMLR 108:2907-2916. arXiv:1910.13413.
- Date published: arXiv v1 29 October 2019, v2 27 November 2019; AISTATS 2020.
- URL: https://arxiv.org/abs/1910.13413 (abstract via arXiv API record); PMLR page https://proceedings.mlr.press/v108/janzing20a.html opened for pages.
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "we observed some confusion on which probability distribution is the right one for dropped features."
  2. Abstract: "We argue that the confusion is based on not carefully distinguishing between observational and interventional conditional probabilities"
  3. Abstract: "We conclude that unconditional rather than conditional expectations provide the right notion of dropping features in contradiction to the theoretical justification of the software package SHAP."
- Key numbers: none.

### S19. Kumar, Venkatasubramanian, Scheidegger, Friedler 2020 - problems with Shapley values

- Citation: Kumar IE, Venkatasubramanian S, Scheidegger C, Friedler S. Problems with Shapley-value-based explanations as feature importance measures. Proceedings of ICML 2020, PMLR 119:5491-5500. arXiv:2002.11097.
- Date published: arXiv v1 25 February 2020, v2 30 June 2020.
- URL: https://arxiv.org/abs/2002.11097 (abstract via arXiv API record); PMLR page https://proceedings.mlr.press/v119/kumar20e.html opened for pages.
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "We show that mathematical problems arise when Shapley values are used for feature importance and that the solutions to mitigate these necessarily induce further complexity, such as the need for causal reasoning."
  2. Abstract: "We also draw on additional literature to argue that Shapley values do not provide explanations which suit human-centric goals of explainability."
- Key numbers: none.

### S20. Sundararajan and Najmi 2020 - the many Shapley values (baseline choice)

- Citation: Sundararajan M, Najmi A. The Many Shapley Values for Model Explanation. Proceedings of ICML 2020, PMLR 119:9269-9278. arXiv:1908.08474.
- Date published: arXiv v1 22 August 2019, v2 7 February 2020.
- URL: https://arxiv.org/abs/1908.08474 (abstract via arXiv API record); PMLR page https://proceedings.mlr.press/v119/sundararajan20b.html opened for pages.
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "There are, however, a multiplicity of ways in which the Shapley value is operationalized in the attribution problem."
  2. Abstract: "These give very different results, rendering the uniqueness result meaningless."
  3. Abstract: "they can assign non-zero attributions to features that are not even referenced by the model."
  4. Abstract: "propose a technique called Baseline Shapley (BShap) that is backed by a proper uniqueness result."
- Key numbers: none.

---

## Session 4 - Partial dependence

### S21. Friedman 2001 - gradient boosting machine (partial dependence)

- Citation: Friedman JH. Greedy function approximation: A gradient boosting machine. The Annals of Statistics. 2001;29(5):1189-1232. doi:10.1214/aos/1013203451.
- Date published: October 2001.
- URL: https://projecteuclid.org/journals/annals-of-statistics/volume-29/issue-5/Greedy-function-approximation-A-gradient-boosting-machine/10.1214/aos/1013203451.full (blocked by a bot check). Abstract read from the publisher deposit at Crossref (https://api.crossref.org/works/10.1214/aos/1013203451).
- Read 19 December 2026 (abstract only).
- Quotes:
  1. Abstract: "Special enhancements are derived for the particular case where the individual additive components are regression trees, and tools for interpreting such "TreeBoost" models are presented."
  2. Abstract: "Gradient boosting of regression trees produces competitive, highly robust, interpretable procedures for both regression and classification, especially appropriate for mining less than clean data."
- Key numbers: none.
- S21a. The partial dependence section of the body (where Friedman defines partial dependence functions): NOT VERIFIED. The author's PDF host (jerryfriedman.su.domains) served an expired security certificate and Project Euclid blocked automated reading. Quote nothing from the body until a human opens it.

### S22. Goldstein, Kapelner, Bleich, Pitkin 2015 - ICE plots

- Citation: Goldstein A, Kapelner A, Bleich J, Pitkin E. Peeking Inside the Black Box: Visualizing Statistical Learning With Plots of Individual Conditional Expectation. Journal of Computational and Graphical Statistics. 2015;24(1):44-65. doi:10.1080/10618600.2014.907095. arXiv:1309.6392.
- Date published: journal issue 2 January 2015 (Crossref); arXiv v1 25 September 2013, v2 20 March 2014.
- URL: https://arxiv.org/abs/1309.6392 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "Classical partial dependence plots (PDPs) help visualize the average partial relationship between the predicted response and one or more features."
  2. Abstract: "In the presence of substantial interaction effects, the partial response relationship can be heterogeneous. Thus, an average curve, such as the PDP, can obfuscate the complexity of the modeled relationship."
  3. Abstract: "ICE plots refine the partial dependence plot by graphing the functional relationship between the predicted response and the feature for individual observations."
- Key numbers: arXiv version 22 pages, 14 figures; R package ICEbox.

### S23. Apley and Zhu 2020 - ALE plots and extrapolation with correlated features

- Citation: Apley DW, Zhu J. Visualizing the Effects of Predictor Variables in Black Box Supervised Learning Models. Journal of the Royal Statistical Society Series B: Statistical Methodology. 2020;82(4):1059-1086. doi:10.1111/rssb.12377. arXiv:1612.08468.
- Date published: online 11 June 2020 (Crossref); arXiv v1 27 December 2016, v2 19 August 2019.
- URL: https://arxiv.org/abs/1612.08468 (abstract via arXiv API record); journal summary read from the publisher deposit at Crossref.
- Read 19 December 2026 (arXiv abstract and journal summary).
- Quotes:
  1. arXiv abstract: "However, PD plots involve a serious pitfall if the predictor variables are far from independent, which is quite common with large observational data sets."
  2. arXiv abstract: "PD plots require extrapolation of the response at predictor values that are far outside the multivariate envelope of the training data, which can render the PD plots unreliable."
  3. arXiv abstract: "Although marginal plots (M plots) do not require such extrapolation, they produce substantially biased and misleading results when the predictors are dependent, analogous to the omitted variable bias in regression."
  4. Journal summary: "As an alternative to partial dependence plots, we present a new visualization approach that we term accumulated local effects plots, which do not require this unreliable extrapolation with correlated predictors."
  5. arXiv abstract: "Moreover, ALE plots are far less computationally expensive than PD plots."
- Key numbers: none. R package ALEPlot.

---

## Session 5 - Counterfactuals and recourse

### S24. Wachter, Mittelstadt, Russell 2017 - counterfactual explanations without opening the black box

- Citation: Wachter S, Mittelstadt B, Russell C. Counterfactual Explanations without Opening the Black Box: Automated Decisions and the GDPR. Harvard Journal of Law & Technology. 2018;31(2). arXiv:1711.00399.
- Date published: arXiv v1 1 November 2017, v3 21 March 2018; journal 2018 (journal reference from arXiv record).
- URL: https://arxiv.org/abs/1711.00399 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "explanations can, in principle, be offered without opening the black box."
  2. Abstract: "Looking at explanations as a means to help a data subject act rather than merely understand"
  3. Abstract: "(3) to understand what would need to change in order to receive a desired result in the future, based on the current decision-making model."
  4. Abstract: "These counterfactual explanations describe the smallest change to the world that can be made to obtain a desirable outcome, or to arrive at the closest possible world, without needing to explain the internal logic of the system."
- Key numbers: three aims for explanations (understand, contest, change).
- Note: the issue number "31(2)" is from general knowledge, not from a page opened; the arXiv record gives only "Harvard Journal of Law & Technology, 2018".

### S25. Ustun, Spangher, Liu 2019 - Actionable Recourse in Linear Classification

- Citation: Ustun B, Spangher A, Liu Y. Actionable Recourse in Linear Classification. Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT* 2019), pp. 10-19. doi:10.1145/3287560.3287566. arXiv:1809.06514.
- Date published: 29 January 2019 (Crossref); arXiv v1 18 September 2018, v2 9 November 2019.
- URL: https://arxiv.org/abs/1809.06514 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "When a person is denied a loan by a credit score, for example, they should be able to alter its input variables in a way that guarantees approval. Otherwise, they will be denied the loan as long as the model is deployed."
  2. Abstract: "we define as the ability of a person to change the decision of a model by altering actionable input variables (e.g., income vs. age or marital status)."
  3. Abstract: "Our results show that recourse can be significantly affected by standard practices in model development, and motivate the need to evaluate recourse in practice."
- Key numbers: none in abstract. Method: integer programming; experiments on credit scoring problems.

### S26. Karimi, Schoelkopf, Valera 2021 - from counterfactual explanations to interventions

- Citation: Karimi AH, Schoelkopf B, Valera I. Algorithmic Recourse: from Counterfactual Explanations to Interventions. Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT 2021), pp. 353-362. doi:10.1145/3442188.3445899. arXiv:2002.06278.
- Date published: March 2021 (Crossref); arXiv v1 14 February 2020, v4 8 October 2020.
- URL: https://arxiv.org/abs/2002.06278 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "In layman's terms, counterfactual explanations inform an individual where they need to get to, but not how to get there."
  2. Abstract: "we rely on causal reasoning to caution against the use of counterfactual explanations as a recommendable set of actions for recourse."
  3. Abstract: "we propose a shift of paradigm from recourse via nearest counterfactual explanations to recourse through minimal interventions, moving the focus from explanations to recommendations."
- Key numbers: none.

### S27. Mothilal, Sharma, Tan 2020 - DiCE, diverse counterfactual explanations

- Citation: Mothilal RK, Sharma A, Tan C. Explaining machine learning classifiers through diverse counterfactual explanations. Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency (FAT* 2020), pp. 607-617. doi:10.1145/3351095.3372850. arXiv:1905.07697.
- Date published: 27 January 2020 (Crossref); arXiv v1 19 May 2019, v2 6 December 2019.
- URL: https://arxiv.org/abs/1905.07697 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "An intriguing class of explanations is through counterfactuals, hypothetical examples that show people how to obtain a different prediction."
  2. Abstract: "effective counterfactual explanations should satisfy two properties: feasibility of the counterfactual actions given user context and constraints, and diversity among the counterfactuals presented."
  3. Abstract: "Our experiments on four real-world datasets show that our framework can generate a set of counterfactuals that are diverse and well approximate local decision boundaries"
- Key numbers: four real-world datasets; implementation at https://github.com/microsoft/DiCE.

### S28. Barocas, Selbst, Raghavan 2020 - hidden assumptions behind counterfactuals and principal reasons

- Citation: Barocas S, Selbst AD, Raghavan M. The hidden assumptions behind counterfactual explanations and principal reasons. Proceedings of the 2020 Conference on Fairness, Accountability, and Transparency (FAT* 2020), pp. 80-89. doi:10.1145/3351095.3372830. arXiv:1912.04930.
- Date published: 27 January 2020 (Crossref); arXiv v1 10 December 2019.
- URL: https://arxiv.org/abs/1912.04930 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "These explanations share a trait with the long-established "principal reason" explanations required by U.S. credit laws: they both explain a decision by highlighting a set of features deemed most relevant--and withholding others."
  2. Abstract: "and seem to automate compliance with the law. But they are far more complex and subjective than they appear."
  3. Abstract: "that the recommended change in feature values clearly maps to real-world actions, that features can be made commensurate by looking only at the distribution of the training data, that features are only relevant to the decision at hand, and that the underlying model is stable over time, monotonic, and limited to binary outcomes."
  4. Abstract: "the disconnect between features in the model and actions in the real world--and the subjective choices necessary to compensate for this--must be understood before these techniques can be usefully implemented."
- Key numbers: none.
- Teaching note: this is the bridge paper between Session 1 (Regulation B principal reasons) and Session 5 (counterfactuals). Best single source for Corbel Credit.

---

## Session 6 - LLMs and misleading explanations

### S29. Slack et al. 2020 - Fooling LIME and SHAP

- Citation: Slack D, Hilgard S, Jia E, Singh S, Lakkaraju H. Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods. Proceedings of the AAAI/ACM Conference on AI, Ethics, and Society (AIES 2020), pp. 180-186. doi:10.1145/3375627.3375830. arXiv:1911.02508.
- Date published: 7 February 2020 (Crossref); arXiv v1 6 November 2019, v2 3 February 2020.
- URL: https://arxiv.org/abs/1911.02508 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "we demonstrate that post hoc explanations techniques that rely on input perturbations, such as LIME and SHAP, are not reliable."
  2. Abstract: "we propose a novel scaffolding technique that effectively hides the biases of any given classifier by allowing an adversarial entity to craft an arbitrary desired explanation."
  3. Abstract: "its predictions on the input data distribution still remain biased, but the post hoc explanations of the scaffolded classifier look innocuous."
- Key numbers: none in abstract; data sets include COMPAS.

### S30. Rudin 2019 - Stop explaining black box models for high stakes decisions

- Citation: Rudin C. Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. Nature Machine Intelligence. 2019;1(5):206-215. doi:10.1038/s42256-019-0048-x. Preprint arXiv:1811.10154.
- Date published: online 13 May 2019.
- URL: https://www.nature.com/articles/s42256-019-0048-x (publisher abstract); arXiv abstract https://arxiv.org/abs/1811.10154 also read.
- Read 19 December 2026 (publisher abstract and arXiv abstract).
- Quotes (publisher abstract):
  1. "trying to explain black box models, rather than creating models that are interpretable in the first place, is likely to perpetuate bad practice and can potentially cause great harm to society."
  2. "The way forward is to design models that are inherently interpretable."
  3. "outlines several key reasons why explainable black boxes should be avoided in high-stakes decisions"
- Key numbers: none.
- Wording warning: the arXiv preprint abstract says "can potentially cause catastrophic harm to society"; the published Nature Machine Intelligence abstract says "great harm". Quote the published version.

### S31. Jain and Wallace 2019 - Attention is not Explanation

- Citation: Jain S, Wallace BC. Attention is not Explanation. NAACL 2019 (long paper). arXiv:1902.10186. (venue from arXiv comment)
- Date published: arXiv v1 26 February 2019, v3 8 May 2019.
- URL: https://arxiv.org/abs/1902.10186 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "this is often presented (at least implicitly) as communicating the relative importance of inputs."
  2. Abstract: "learned attention weights are frequently uncorrelated with gradient-based measures of feature importance, and one can identify very different attention distributions that nonetheless yield equivalent predictions."
  3. Abstract: "Our findings show that standard attention modules do not provide meaningful explanations and should not be treated as though they do."
- Key numbers: none.

### S32. Wiegreffe and Pinter 2019 - Attention is not not Explanation

- Citation: Wiegreffe S, Pinter Y. Attention is not not Explanation. EMNLP 2019. arXiv:1908.04626. (venue from arXiv comment)
- Date published: arXiv v1 13 August 2019, v2 5 September 2019.
- URL: https://arxiv.org/abs/1908.04626 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "We challenge many of the assumptions underlying this work, arguing that such a claim depends on one's definition of explanation"
  2. Abstract: "We propose four alternative tests to determine when/whether attention can be used as explanation"
  3. Abstract: "indicating that prior work does not disprove the usefulness of attention mechanisms for explainability."
- Key numbers: four alternative tests (uniform-weights baseline; variance calibration over random seeds; frozen-weights diagnostic; adversarial attention training). Scope: RNN models.

### S33. Turpin, Michael, Perez, Bowman 2023 - Language Models Don't Always Say What They Think

- Citation: Turpin M, Michael J, Perez E, Bowman SR. Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting. NeurIPS 2023. arXiv:2305.04388. (venue from arXiv comment)
- Date published: arXiv v1 7 May 2023, v2 9 December 2023.
- URL: https://arxiv.org/abs/2305.04388 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "we find that CoT explanations can systematically misrepresent the true reason for a model's prediction."
  2. Abstract: "by reordering the multiple-choice options in a few-shot prompt to make the answer always "(A)"--which models systematically fail to mention in their explanations."
  3. Abstract: "This causes accuracy to drop by as much as 36% on a suite of 13 tasks from BIG-Bench Hard, when testing with GPT-3.5 from OpenAI and Claude 1.0 from Anthropic."
  4. Abstract: "Our findings indicate that CoT explanations can be plausible yet misleading, which risks increasing our trust in LLMs without guaranteeing their safety."
- Key numbers: accuracy drop up to 36%; 13 BIG-Bench Hard tasks; models GPT-3.5 and Claude 1.0.

### S34. Lanham et al. 2023 - Measuring Faithfulness in Chain-of-Thought Reasoning

- Citation: Lanham T, Chen A, Radhakrishnan A, Steiner B, Denison C, Hernandez D, et al., Bowman SR, Perez E (30 authors, Anthropic). Measuring Faithfulness in Chain-of-Thought Reasoning. arXiv:2307.13702.
- Date published: arXiv 17 July 2023.
- URL: https://arxiv.org/abs/2307.13702 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "it is unclear if the stated reasoning is a faithful explanation of the model's actual reasoning (i.e., its process for answering the question)."
  2. Abstract: "Models show large variation across tasks in how strongly they condition on the CoT when predicting their answer, sometimes relying heavily on the CoT and other times primarily ignoring it."
  3. Abstract: "As models become larger and more capable, they produce less faithful reasoning on most tasks we study."
  4. Abstract: "Overall, our results suggest that CoT can be faithful if the circumstances such as the model size and task are carefully chosen."
- Key numbers: none in abstract. Method: intervene on the CoT (add mistakes, paraphrase).

### S35. Templeton et al. 2024 (Anthropic) - Scaling Monosemanticity

- Citation: Templeton A, Conerly T, Marcus J, Lindsey J, Bricken T, Chen B, et al., Olah C, Henighan T. Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet. Transformer Circuits Thread, Anthropic. 21 May 2024.
- Date published: 21 May 2024 (printed on page).
- URL: https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html
- Read 19 December 2026 (full text).
- Quotes:
  1. Introduction: "Eight months ago, we demonstrated that sparse autoencoders could recover monosemantic features from a small one-layer transformer."
  2. Introduction: "However, we caution not to read too much into the mere existence of such features: there's a difference (for example) between knowing about lies, being capable of lying, and actually lying in the real world."
  3. Introduction: "This research is also very preliminary."
  4. Scaling Dictionary Learning section: "We trained three SAEs of varying sizes: 1,048,576 (~1M), 4,194,304 (~4M), and 33,554,432 (~34M) features."
- Key numbers: SAE sizes about 1M, 4M and 34M features; model is the 3.0 version of Claude 3 Sonnet (released 4 March 2024); trained on the middle layer residual stream.
- Teaching note: this is research on a model's internals, not an explanation method a lender could ship for a credit notice.

### S36. Lindsey et al. 2025 (Anthropic) - On the Biology of a Large Language Model (circuit tracing)

- Citation: Lindsey J, Gurnee W, Ameisen E, Chen B, Pearce A, Turner NL, Citro C, et al., Olah C, Batson J. On the Biology of a Large Language Model. Transformer Circuits Thread, Anthropic. 27 March 2025.
- Date published: 27 March 2025 (printed on page).
- URL: https://transformer-circuits.pub/2025/attribution-graphs/biology.html
- Read 19 December 2026 (full text).
- Quotes:
  1. Introduction: "The black-box nature of models is increasingly unsatisfactory as they advance in intelligence and are deployed in a growing number of applications."
  2. A note on our approach and its limitations: "we've found that our attribution graphs provide us with satisfying insight for about a quarter of the prompts we've tried"
  3. Same section: "Our methods study the model indirectly using a more interpretable "replacement model," which incompletely and imperfectly captures the original."
  4. Chain-of-thought Faithfulness: "In the attribution graph, we can see that Claude works backwards from the human-suggested answer to infer what intermediate output would lead to that answer."
- Key numbers: satisfying insight for "about a quarter" of prompts tried (authors say this is difficult to quantify precisely); model studied is Claude 3.5 Haiku.
- Note: the companion methods paper ("Circuit Tracing", transformer-circuits.pub 2025) was not opened.

### S37. Chen et al. 2025 (Anthropic) - Reasoning Models Don't Always Say What They Think

- Citation: Chen Y, Benton J, Radhakrishnan A, Uesato J, Denison C, Schulman J, Somani A, Hase P, Wagner M, Roger F, Mikulik V, Bowman SR, Leike J, Kaplan J, Perez E. Reasoning Models Don't Always Say What They Think. arXiv:2505.05410.
- Date published: arXiv 8 May 2025.
- URL: https://arxiv.org/abs/2505.05410 (abstract via arXiv API record; full text https://arxiv.org/html/2505.05410v1)
- Read 19 December 2026 (abstract and full text).
- Quotes:
  1. Abstract: "for most settings and models tested, CoTs reveal their usage of hints in at least 1% of examples where they use the hint, but the reveal rate is often below 20%"
  2. Abstract: "when reinforcement learning increases how frequently hints are used (reward hacking), the propensity to verbalize them does not increase, even without training against a CoT monitor."
  3. Abstract: "These results suggest that CoT monitoring is a promising way of noticing undesired behaviors during training and evaluations, but that it is not sufficient to rule them out."
  4. Section 1: "The overall faithfulness scores for both reasoning models remain low (25% for Claude 3.7 Sonnet and 39% for DeepSeek R1)"
  5. Section 1: "Surprisingly, unfaithful CoTs from the models tend to be more verbose and convoluted than faithful explanations."
- Key numbers: 6 hint types; overall faithfulness 25% (Claude 3.7 Sonnet) and 39% (DeepSeek R1); on misalignment hints 20% (Claude 3.7 Sonnet) and 29% (DeepSeek R1); reveal rate often below 20%.

### S38. Aivodji et al. 2019 - Fairwashing

- Citation: Aivodji U, Arai H, Fortineau O, Gambs S, Hara S, Tapp A. Fairwashing: the risk of rationalization. ICML 2019. arXiv:1901.09749. (venue from arXiv comment)
- Date published: arXiv v1 28 January 2019, v3 15 May 2019.
- URL: https://arxiv.org/abs/1901.09749 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "they can be used in a negative manner to perform fairwashing, which we define as promoting the false perception that a machine learning model respects some ethical values."
  2. Abstract: "it is possible to systematically rationalize decisions taken by an unfair black-box model using the model explanation as well as the outcome explanation approaches with a given fairness metric."
  3. Abstract: "one can obtain rule lists with high fidelity to the black-box model while being considerably less unfair at the same time."
- Key numbers: none. Tool name: LaundryML.

### S39. Adebayo et al. 2018 - Sanity Checks for Saliency Maps

- Citation: Adebayo J, Gilmer J, Muelly M, Goodfellow I, Hardt M, Kim B. Sanity Checks for Saliency Maps. NeurIPS 2018. arXiv:1810.03292. (venue from general knowledge; not shown on the arXiv record)
- Date published: arXiv v1 8 October 2018, v3 6 November 2020 (v3 comment: "Updating Guided Backprop experiments due to bug. The results and conclusions remain the same").
- URL: https://arxiv.org/abs/1810.03292 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "We find that reliance, solely, on visual assessment can be misleading."
  2. Abstract: "Through extensive experiments we show that some existing saliency methods are independent both of the model and of the data generating process."
  3. Abstract: "We interpret our findings through an analogy with edge detection in images, a technique that requires neither training data nor model."
- Key numbers: none.

### S40. Ribeiro, Singh, Guestrin 2016 - LIME

- Citation: Ribeiro MT, Singh S, Guestrin C. "Why Should I Trust You?": Explaining the Predictions of Any Classifier. KDD 2016. arXiv:1602.04938. (venue from general knowledge; not shown on the arXiv record)
- Date published: arXiv v1 16 February 2016, v3 9 August 2016.
- URL: https://arxiv.org/abs/1602.04938 (abstract via arXiv API record)
- Read 19 December 2026 (abstract).
- Quotes:
  1. Abstract: "Despite widespread adoption, machine learning models remain mostly black boxes."
  2. Abstract: "we propose LIME, a novel explanation technique that explains the predictions of any classifier in an interpretable and faithful manner, by learning an interpretable model locally around the prediction."
- Key numbers: none.

---

## Contested

1. Post-hoc explanation vs interpretable by design.
   - Explain the black box: Lundberg and Lee 2017 (S16) present SHAP as resolving "a tension between accuracy and interpretability"; Ribeiro et al. 2016 (S40) call LIME "interpretable and faithful"; Wachter et al. 2017 (S24) argue explanations can be given "without opening the black box".
   - Build interpretable models instead: Rudin 2019 (S30) "The way forward is to design models that are inherently interpretable."; the CFPB (S6, endnote 1) warns post-hoc explanations "approximate models" and must be validated. Lipton (S3) questions both camps' assumptions about linear models.
2. Attention as explanation.
   - No: Jain and Wallace 2019 (S31) "standard attention modules do not provide meaningful explanations".
   - Not proven no: Wiegreffe and Pinter 2019 (S32) say the claim "depends on one's definition of explanation" and prior work "does not disprove" usefulness. Scope of both: RNN-era NLP models, not modern LLMs.
3. Observational (conditional) vs interventional (marginal) Shapley values, and which baseline.
   - Interventional / unconditional: Janzing et al. 2020 (S18) argue "unconditional rather than conditional expectations provide the right notion of dropping features".
   - The choice itself is the problem: Sundararajan and Najmi 2020 (S20) say the many operationalizations make "the uniqueness result meaningless"; Kumar et al. 2020 (S19) say fixes "necessarily induce further complexity, such as the need for causal reasoning".
   - Related, for permutation and PD: Hooker et al. 2021 (S13) and Apley and Zhu 2020 (S23) show unrestricted permutation forces extrapolation with correlated features; Strobl et al. 2008 (S12) offer conditional permutation as the fix. Note the tension: Janzing argues for the marginal (interventional) version that Hooker and Apley flag for extrapolation.
4. Is chain of thought a faithful explanation?
   - Often not: Turpin et al. 2023 (S33) (up to 36% accuracy drop, biasing features not mentioned); Chen et al. 2025 (S37) (25% and 39% overall faithfulness); Lindsey et al. 2025 (S36) show a case of working backwards from a suggested answer.
   - Sometimes, under conditions: Lanham et al. 2023 (S34) "CoT can be faithful if the circumstances such as the model size and task are carefully chosen"; Chen et al. 2025 (S37) still call CoT monitoring "a promising way of noticing undesired behaviors".
5. Do counterfactual explanations give recourse?
   - Yes, in a useful sense: Wachter et al. 2017 (S24) aim (3) "what would need to change"; Ustun et al. 2019 (S25) build tools to guarantee recourse for linear models; Mothilal et al. 2020 (S27) add feasibility and diversity.
   - Not by themselves: Karimi et al. 2021 (S26) "where they need to get to, but not how to get there"; Barocas et al. 2020 (S28) list hidden assumptions (features map to actions, model stable over time, monotonic).
6. Can an explanation be trusted as evidence of fairness?
   - Explanations used as audit evidence: the CFPB (S6, S7) and Regulation B (S5) rely on stated principal reasons as an anti-discrimination tool.
   - Explanations can be gamed: Slack et al. 2020 (S29) scaffolding hides bias from LIME and SHAP; Aivodji et al. 2019 (S38) fairwashing; Adebayo et al. 2018 (S39) some saliency methods are independent of the model.

---

## Do not cite

- Friedman 2001 body text on partial dependence (S21a): NOT VERIFIED. Cite the paper and its abstract only.
- When Article 86 applies after the 2026 amendment (S8a): not checked. Say only that the high-risk obligations for Annex III systems apply from 2 December 2027 under Regulation (EU) 2026/1744, and that the 2024 text said 2 August 2026.
- CJEU judgment C-203/22 (Dun & Bradstreet Austria, 2025) on "meaningful information about the logic involved": NOT VERIFIED, not opened. Do not cite until a human opens curia.europa.eu.
- Current legal status of CFPB Circulars 2022-03 and 2023-03: do not say "rescinded" or "in force". Only report what the pages show (2022-03 no banner seen; 2023-03 marked archived, last modified 11 April 2025).
- "GDPR gives a right to explanation": shaky as stated. Article 22 (S9) does not contain the phrase; teach the actual wording of Articles 22 and 15(1)(h).
- Rudin 2019 "catastrophic harm" wording: preprint only; the published abstract says "great harm" (S30).
- Miller 2019 and Breiman 2001 quotes come from preprints (arXiv v3; January 2001 author PDF). Check against the published versions before putting page or section numbers on a course page.
- Venues marked "(venue from general knowledge)" (Adebayo NeurIPS 2018, Ribeiro KDD 2016) and the Wachter issue number 31(2) were not checked on a page.
- Chen et al. 2025 average CoT token lengths: the numbers did not render in the HTML that was read; do not quote token counts.
- Anthropic "Circuit Tracing" methods paper (2025): not opened; cite S36 only.
- Any "SHAP is the unique fair attribution" claim without the qualifier: uniqueness holds only under a chosen value function and baseline (S16 vs S20).

# Explainable AI - official course map (internal)

Sections 1-8 are written by `materials/make_map.py` from `materials/corbel.py`; do not edit them by hand. Section 9 is kept by hand.

## 1. Corbel Credit (constructed)

- A constructed small lender. 2,000 applicants in a year. One production loan model (Model A) gives a score from 0 to 100; approve at 60 or more.
- Approved: 1,243 (62.2%). Repaid: 64.0% of all applicants (outcomes are constructed for every applicant, including the declined, which a real lender never sees).
- Six columns: income (k a year), loan amount (k), debt ratio (% of income), missed payments in 2 years, years of credit history, years at the current address.
- Income and loan amount move together: correlation of their logarithms 0.76.
- Model A: a logistic score. High debt hurts more when income is under 45k (an interaction: above 38% debt, an extra penalty applies only under 45k income).
- Model B: the same data, rebuilt without income (a fitted logistic regression on the other five columns).

## 2. Seams (link once each, never reteach)

- Ensemble Methods https://phoebefu6.github.io/learn-ensemble-methods-with-phoebe/ (session 3: SHAP introduced there; go deeper here)
- Model Risk https://phoebefu6.github.io/learn-model-risk-with-phoebe/ (session 6: validation lives there)
- AI Governance & the EU AI Act https://phoebefu6.github.io/learn-ai-governance-with-phoebe/ (session 1: the law in depth)
- Causal Inference https://phoebefu6.github.io/learn-causal-inference-with-phoebe/ (session 5: an explanation is not a cause)
- Model Evaluation https://phoebefu6.github.io/learn-model-evaluation-with-phoebe/ (session 2: accuracy and its alternatives)
- AI in Healthcare https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/ (session 1: the clinician as the person asking)

## 3. Session 2 - importance by shuffling (mode importance)

- Accuracy (decision matched who repaid): Model A 68.0%, Model B 68.0%. Same decision for 88.8% of applicants.
- Accuracy lost when one column is shuffled (points, average of 5 fixed shuffles):

| Column | Model A | Model B |
|---|---|---|
| Income | 2.13 | 0.00 |
| Loan amount | 4.43 | 0.55 |
| Debt ratio | 4.66 | 5.01 |
| Missed payments | 6.32 | 6.03 |
| Credit history | 0.35 | 0.22 |
| Years at address | 0.16 | -0.35 |

- Loan amount falls from 4.43 to 0.55 points when income is removed (88% lower), with the same accuracy.
- After one shuffle, applicants with a loan-to-income ratio no real applicant has: income column 7.6%, loan column 8.2%.
- Exercise answers (never printed in page text): Missed payments; Loan amount; It falls by more than half; 88.8%.

## 4. The four applicants

| Case | Id | Income | Loan | Debt | Missed | History | Address | Score |
|---|---|---|---|---|---|---|---|---|
| Low income, high debt | 1294 | 36k | 11k | 50% | 0 | 18 | 4 | 53.0 |
| Large loan for the income | 1313 | 62k | 35k | 30% | 0 | 6 | 0 | 53.8 |
| Three missed payments | 1192 | 53k | 13k | 31% | 3 | 16 | 1 | 40.0 |
| Just approved | 1214 | 50k | 24k | 16% | 1 | 7 | 5 | 61.0 |

## 5. Session 3 - exact Shapley values (mode shap)

- Comparison groups: all applicants (200 drawn), approved applicants (200 drawn), one typical approved applicant (the median of each column among the approved). Group averages: 63.7, 75.9, 77.4.
- The typical approved applicant: income 48, loan amount 16, debt ratio 29, missed payments 0, credit history 10, years at address 3.

**Low income, high debt** (score 53.0)

| Column | All applicants | Approved | Typical approved |
|---|---|---|---|
| Income | -12.2 | -10.6 | -15.8 |
| Loan amount | +10.6 | +8.1 | +9.2 |
| Debt ratio | -26.0 | -30.8 | -27.4 |
| Missed payments | +6.0 | +1.5 | +0.0 |
| Credit history | +11.2 | +9.3 | +9.1 |
| Years at address | -0.4 | -0.4 | +0.4 |
| Adds up to | -10.7 | -22.9 | -24.5 |

**Large loan for the income** (score 53.8)

| Column | All applicants | Approved | Typical approved |
|---|---|---|---|
| Income | +6.3 | +6.2 | +5.9 |
| Loan amount | -20.1 | -21.9 | -22.2 |
| Debt ratio | +2.7 | -1.1 | -1.0 |
| Missed payments | +6.4 | +1.6 | +0.0 |
| Credit history | -3.2 | -4.7 | -5.1 |
| Years at address | -2.1 | -2.1 | -1.3 |
| Adds up to | -9.9 | -22.1 | -23.6 |

**Three missed payments** (score 40.0)

| Column | All applicants | Approved | Typical approved |
|---|---|---|---|
| Income | +2.6 | +2.6 | +2.1 |
| Loan amount | +6.1 | +4.0 | +5.1 |
| Debt ratio | +1.3 | -2.1 | -1.7 |
| Missed payments | -40.6 | -45.6 | -48.8 |
| Credit history | +8.5 | +6.8 | +6.7 |
| Years at address | -1.5 | -1.6 | -0.8 |
| Adds up to | -23.8 | -35.9 | -37.5 |

**Just approved** (score 61.0)

| Column | All applicants | Approved | Typical approved |
|---|---|---|---|
| Income | +1.4 | +1.4 | +0.9 |
| Loan amount | -9.3 | -11.0 | -10.8 |
| Debt ratio | +15.9 | +11.4 | +11.8 |
| Missed payments | -8.9 | -13.5 | -15.5 |
| Credit history | -1.8 | -3.3 | -3.7 |
| Years at address | +0.1 | -0.0 | +0.8 |
| Adds up to | -2.7 | -14.9 | -16.5 |

- Exercise answers (never printed in page text): Debt ratio; +6.0; 0.0; -35.9.
- Teaching examples the pages may print: Large loan for the income and Just approved (any group); the other two cases only in the after-you-have-tried boxes.

## 6. Session 4 - partial dependence (mode pdp), 200 applicants

- Income: average from 43.1 at 20 to 83.0 at 140; income under 45k from 52.6 to 88.4; 45k or more from 37.3 to 79.7; impossible points 20.0%.
- Debt ratio: average from 84.2 at 6 to 19.7 at 69; income under 45k from 85.6 to 5.9; 45k or more from 83.4 to 28.2; impossible points 0.0%.
- Loan amount: average from 95.1 at 2 to 23.4 at 80; income under 45k from 93.3 to 18.0; 45k or more from 96.2 to 26.7; impossible points 49.2%.
- Applicants under 45k income in the 200: 76; 45k or more: 124.
- Real loan-to-income ratios run from 11.9% to 94.9% (pages say 12% and 95%).
- Applicant 1097 (income 28k, loan 6k): 18 of 25 income-line points impossible.
- Applicant 1879 (income 51k, loan 30k): 3 of 25 income-line points impossible.
- Debt ratio 60%: under 45k 14.4, 45k or more 36.3, average 28.0.
- Exercise answers (never printed in page text): Income under 45k; 14.4; 49.2%; Debt ratio.

## 7. Session 5 - counterfactuals (mode counterfactual)

- Realistic limits: income up to 30% more, loan down to half, debt ratio down to 15%. Missed payments, credit history and years at address are fixed today.
- Low income, high debt: income 36k to 45k; loan 11k to 8k; debt 50% to 47%. Without limits: income 45k, loan 8k, debt 47%.
- Large loan for the income: income 62k to 79k; loan 35k to 28k; debt 30% to 24%. Without limits: income 79k, loan 28k, debt 24%.
- Three missed payments: income 53k to no realistic change; loan 13k to no realistic change; debt 31% to no realistic change. Without limits: income 111k, loan 6k, debt 12%.
- Low income, high debt: the income answer is 45k because the extra debt penalty stops at 45k income (a step in the model, not a smooth slope).
- Exercise answers (never printed in page text): 45k; 28k; 0; 12%.
- Declined applicants: 757. One realistic change alone flips: income 237, loan 497, debt ratio 552, any one of the three 596; none of the three 161 (21%).
- Teaching applicant 1262 (session 5 parts): income 50k, loan 19k, debt 35%, missed 0, history 0, address 2, score 54.1; alone: income 63k, loan 15k, debt 29%.

## 8. Session 6 - the explanation vendor's pitch (mode review)

- 12 claims, 7 gaps: c1, c3, c4, c6, c7, c9, c10. Fine as written: c2, c5, c8, c11, c12.
- c1 GAP: Our dashboard shows SHAP values for every decision, so the model is explained.
- c2 fine: Every explanation adds up: the feature values sum to the score minus the average score.
- c3 GAP: Because income ranks low in our importance chart, the model does not depend on income.
- c4 GAP: Our explanations show the model is fair: race is never among the top reasons.
- c5 fine: Each declined customer gets the four main reasons, ranked, in the notice.
- c6 GAP: Our chatbot explains each decision in plain language by reasoning step by step.
- c7 GAP: Attention heatmaps show exactly which words the language model used.
- c8 fine: Our counterfactuals only change columns a customer can change, within limits we publish, and say so when no realistic change exists.
- c9 GAP: Explanations are identical after every monthly retrain.
- c10 GAP: A partial dependence plot shows how each customer's score responds to debt.
- c11 fine: We keep a log of every explanation sent, with the model version that produced it.
- c12 fine: We show the comparison group used for each explanation alongside it.

## 9. Sources by session (S-numbers from sources-raw.md; quotes only from there)

- Session 1: S1 Doshi-Velez and Kim 2017, S2 Miller 2019, S3 Lipton 2018, S4 Regulation B 1002.9, S5 its official interpretation (no more than four reasons; two ways to pick reasons, both against a baseline), S6 CFPB Circular 2022-03, S7 CFPB Circular 2023-03 (marked archived, last modified 11 April 2025), S8 EU AI Act Article 86 and Annex III 5(b), S8a the 2026 date change (Annex III high-risk obligations from 2 December 2027), S9 GDPR Articles 22 and 15(1)(h).
- Session 2: S10 Breiman 2001, S11 Strobl 2007, S12 Strobl 2008 (conditional importance), S13 Hooker, Mentch and Zhou 2021 (extrapolation), S14 Fisher, Rudin and Dominici 2019.
- Session 3: S15 Shapley 1953 (citation only), S16 Lundberg and Lee 2017, S17 Lundberg 2020, S18 Janzing 2020, S19 Kumar 2020, S20 Sundararajan and Najmi 2020. Link Regulation B's baseline methods (S5) here too.
- Session 4: S21 Friedman 2001 (abstract only), S22 Goldstein 2015 (ICE), S23 Apley and Zhu 2020 (ALE).
- Session 5: S24 Wachter 2017, S25 Ustun 2019, S26 Karimi 2021, S27 Mothilal 2020 (DiCE), S28 Barocas, Selbst and Raghavan 2020.
- Session 6: S29 Slack 2020, S30 Rudin 2019, S31 Jain and Wallace 2019, S32 Wiegreffe and Pinter 2019, S33 Turpin 2023, S34 Lanham 2023, S35 Templeton 2024, S36 Lindsey 2025, S37 Chen 2025, S38 Aivodji 2019, S39 Adebayo 2018, S40 Ribeiro 2016.

Contested (show both sides, never settle): see sources-raw.md "Contested", items 1 to 6: post-hoc vs interpretable by design (sessions 1 and 6); attention as explanation (6); observational vs interventional Shapley and the baseline (3, and permutation in 2, partial dependence in 4); chain-of-thought faithfulness (6); counterfactuals and recourse (5); explanations as fairness evidence (6).

Do not cite: see sources-raw.md "Do not cite". Above all: no Friedman body text; no CJEU C-203/22; no status claim for the CFPB circulars beyond what the pages showed; no "GDPR right to explanation" as a phrase; Rudin's published wording "great harm"; no date for Article 86 after the amendment.

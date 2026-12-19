# Starter files - Explainable AI

Everything here is constructed for teaching. Corbel Credit, its applicants and its models are made up.
Nothing here is legal advice.

| File | Used in | What it is |
|---|---|---|
| `corbel-applicants.csv` | sessions 2 to 5 | 2,000 constructed applicants: the six columns, Model A's score, the decision (approve at 60 or more) and whether they repaid. |
| `adverse-action-notice-template.md` | session 5 | A blank notice of the main reasons for a decline, with a check for each reason. |
| `explanation-review-template.md` | sessions 1 and 6 | A one-page review of an explanation: who asks, what for, which method, which comparison, what it cannot show. |

Columns in the CSV: `applicant_id`, `income_k` (thousands a year), `loan_k` (thousands), `debt_ratio_pct` (debt payments as a
share of income), `missed_payments_2y`, `credit_history_years`, `years_at_address`, `model_score` (0 to 100), `decision`, `repaid` (1 or 0).

A real lender never sees whether a declined applicant would have repaid. This file shows it for every applicant so the
sessions can measure accuracy; treat that column as a teaching device.

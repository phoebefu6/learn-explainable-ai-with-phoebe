"""Writes sections 1-8 of materials/official-course-map.md from corbel.py. Section 9 (sources) is kept by hand. Internal."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import corbel as K  # noqa: E402

k = K.key_numbers(); P = lambda v, d=1: f"{v*100:.{d}f}%"; F = lambda v: f"{v:+.1f}"
L = []
a = L.append
a("# Explainable AI - official course map (internal)\n")
a("Sections 1-8 are written by `materials/make_map.py` from `materials/corbel.py`; do not edit them by hand. Section 9 is kept by hand.\n")
a("## 1. Corbel Credit (constructed)\n")
a(f"- A constructed small lender. {k['n']:,} applicants in a year. One production loan model (Model A) gives a score from 0 to 100; approve at {K.CUT:.0f} or more.")
a(f"- Approved: {k['approved']:,} ({P(k['approval_rate'])}). Repaid: {P(k['repaid_rate'])} of all applicants (outcomes are constructed for every applicant, including the declined, which a real lender never sees).")
a("- Six columns: income (k a year), loan amount (k), debt ratio (% of income), missed payments in 2 years, years of credit history, years at the current address.")
a(f"- Income and loan amount move together: correlation of their logarithms {k['corr_log_income_loan']:.2f}.")
a("- Model A: a logistic score. High debt hurts more when income is under 45k (an interaction: above 38% debt, an extra penalty applies only under 45k income).")
a("- Model B: the same data, rebuilt without income (a fitted logistic regression on the other five columns).\n")
a("## 2. Seams (link once each, never reteach)\n")
for s in ["Ensemble Methods https://phoebefu6.github.io/learn-ensemble-methods-with-phoebe/ (session 3: SHAP introduced there; go deeper here)",
          "Model Risk https://phoebefu6.github.io/learn-model-risk-with-phoebe/ (session 6: validation lives there)",
          "AI Governance & the EU AI Act https://phoebefu6.github.io/learn-ai-governance-with-phoebe/ (session 1: the law in depth)",
          "Causal Inference https://phoebefu6.github.io/learn-causal-inference-with-phoebe/ (session 5: an explanation is not a cause)",
          "Model Evaluation https://phoebefu6.github.io/learn-model-evaluation-with-phoebe/ (session 2: accuracy and its alternatives)",
          "AI in Healthcare https://phoebefu6.github.io/learn-ai-healthcare-with-phoebe/ (session 1: the clinician as the person asking)"]:
    a("- " + s)
a("")
a("## 3. Session 2 - importance by shuffling (mode importance)\n")
a(f"- Accuracy (decision matched who repaid): Model A {P(k['acc_a'])}, Model B {P(k['acc_b'])}. Same decision for {P(k['agree_ab'])} of applicants.")
a("- Accuracy lost when one column is shuffled (points, average of 5 fixed shuffles):\n")
a("| Column | Model A | Model B |\n|---|---|---|")
for f in K.FEATURES:
    a(f"| {K.LABELS[f]} | {k['imp_a'][f]*100:.2f} | {k['imp_b'][f]*100:.2f} |")
a(f"\n- Loan amount falls from {k['imp_a']['loan']*100:.2f} to {k['imp_b']['loan']*100:.2f} points when income is removed ({(1-k['imp_b']['loan']/k['imp_a']['loan'])*100:.0f}% lower), with the same accuracy.")
a(f"- After one shuffle, applicants with a loan-to-income ratio no real applicant has: income column {P(k['impossible_after_shuffle']['income'])}, loan column {P(k['impossible_after_shuffle']['loan'])}.")
a("- Exercise answers (never printed in page text): Missed payments; Loan amount; It falls by more than half; " + P(k['agree_ab']) + ".\n")
a("## 4. The four applicants\n")
a("| Case | Id | Income | Loan | Debt | Missed | History | Address | Score |\n|---|---|---|---|---|---|---|---|---|")
for c, cid in K.CASES.items():
    x = K.BYID[cid]
    a(f"| {K.CASE_NAMES[c]} | {cid} | {x['income']}k | {x['loan']}k | {x['debt']}% | {x['missed']} | {x['history']} | {x['address']} | {x['score']:.1f} |")
a("")
a("## 5. Session 3 - exact Shapley values (mode shap)\n")
a(f"- Comparison groups: all applicants (200 drawn), approved applicants (200 drawn), one typical approved applicant (the median of each column among the approved). Group averages: {k['cases']['lowincome']['shap']['all']['base']:.1f}, {k['cases']['lowincome']['shap']['approved']['base']:.1f}, {k['cases']['lowincome']['shap']['typical']['base']:.1f}.")
ty = K.GROUPS["typical"][0]
a("- The typical approved applicant: " + ", ".join(f"{K.LABELS[f].lower()} {ty[f]}" for f in K.FEATURES) + ".")
for c in K.CASES:
    a(f"\n**{K.CASE_NAMES[c]}** (score {k['cases'][c]['score']:.1f})\n")
    a("| Column | All applicants | Approved | Typical approved |\n|---|---|---|---|")
    for f in K.FEATURES:
        a(f"| {K.LABELS[f]} | " + " | ".join(F(k['cases'][c]['shap'][g]['phi'][f]) for g in ("all", "approved", "typical")) + " |")
    a("| Adds up to | " + " | ".join(F(k['cases'][c]['shap'][g]['score'] - k['cases'][c]['shap'][g]['base']) for g in ("all", "approved", "typical")) + " |")
a("\n- Exercise answers (never printed in page text): Debt ratio; +6.0; 0.0; " + F(k['cases']['missed']['score'] - k['cases']['missed']['shap']['approved']['base']) + ".")
a("- Teaching examples the pages may print: Large loan for the income and Just approved (any group); the other two cases only in the after-you-have-tried boxes.\n")
a("## 6. Session 4 - partial dependence (mode pdp), 200 applicants\n")
for f, g in K.GRID.items():
    d = k['pdp'][f]
    a(f"- {K.LABELS[f]}: average from {d['mean'][0]:.1f} at {g[0]} to {d['mean'][-1]:.1f} at {g[-1]}; income under 45k from {d['low'][0]:.1f} to {d['low'][-1]:.1f}; 45k or more from {d['high'][0]:.1f} to {d['high'][-1]:.1f}; impossible points {P(d['outside'])}.")
i60 = K.GRID['debt'].index(60); dd = k['pdp']['debt']
a(f"- Applicants under 45k income in the 200: {dd['nlow']}; 45k or more: {200 - dd['nlow']}.")
lo = min(r["loan"] / r["income"] for r in K.ROWS); hi = max(r["loan"] / r["income"] for r in K.ROWS)
a(f"- Real loan-to-income ratios run from {lo*100:.1f}% to {hi*100:.1f}% (pages say 12% and 95%).")
for cid in (1097, 1879):
    x = K.BYID[cid]; bad = sum(1 for g in K.GRID["income"] if not lo <= x["loan"] / g <= hi)
    a(f"- Applicant {cid} (income {x['income']}k, loan {x['loan']}k): {bad} of {len(K.GRID['income'])} income-line points impossible.")
a(f"- Debt ratio 60%: under 45k {dd['low'][i60]:.1f}, 45k or more {dd['high'][i60]:.1f}, average {dd['mean'][i60]:.1f}.")
a(f"- Exercise answers (never printed in page text): Income under 45k; {dd['low'][i60]:.1f}; {P(k['pdp']['loan']['outside'])}; Debt ratio.\n")
a("## 7. Session 5 - counterfactuals (mode counterfactual)\n")
a("- Realistic limits: income up to 30% more, loan down to half, debt ratio down to 15%. Missed payments, credit history and years at address are fixed today.")
for c in ("lowincome", "bigloan", "missed"):
    cf = k['cases'][c]['cf']; cu = k['cases'][c]['cf_unbounded']; x = K.BYID[K.CASES[c]]
    fm = lambda v, u: "no realistic change" if v is None else f"{v}{u}"
    a(f"- {K.CASE_NAMES[c]}: income {x['income']}k to {fm(cf['income'], 'k')}; loan {x['loan']}k to {fm(cf['loan'], 'k')}; debt {x['debt']}% to {fm(cf['debt'], '%')}. Without limits: income {cu['income']}k, loan {cu['loan']}k, debt {cu['debt']}%.")
a("- Low income, high debt: the income answer is 45k because the extra debt penalty stops at 45k income (a step in the model, not a smooth slope).")
a("- Exercise answers (never printed in page text): 45k; 28k; 0; 12%.")
dec = [r for r in K.ROWS if r["score"] < K.CUT]
flips = {f: sum(1 for r in dec if K.single_cf(r, f) is not None) for f in ("income", "loan", "debt")}
anyf = sum(1 for r in dec if any(K.single_cf(r, f) is not None for f in ("income", "loan", "debt")))
a(f"- Declined applicants: {len(dec)}. One realistic change alone flips: income {flips['income']}, loan {flips['loan']}, debt ratio {flips['debt']}, any one of the three {anyf}; none of the three {len(dec) - anyf} ({(len(dec) - anyf) / len(dec) * 100:.0f}%).")
x = K.BYID[1262]
a(f"- Teaching applicant 1262 (session 5 parts): income {x['income']}k, loan {x['loan']}k, debt {x['debt']}%, missed {x['missed']}, history {x['history']}, address {x['address']}, score {x['score']:.1f}; alone: income {K.single_cf(x, 'income')}k, loan {K.single_cf(x, 'loan')}k, debt {K.single_cf(x, 'debt')}%.\n")
a("## 8. Session 6 - the explanation vendor's pitch (mode review)\n")
a(f"- {k['claims']['total']} claims, {k['claims']['gaps']} gaps: " + ", ".join(c[0] for c in K.CLAIMS if c[2]) + ". Fine as written: " + ", ".join(c[0] for c in K.CLAIMS if not c[2]) + ".")
for c in K.CLAIMS:
    a(f"- {c[0]} {'GAP' if c[2] else 'fine'}: {c[1]}")
a("")
p = Path(__file__).resolve().parent / "official-course-map.md"
old = p.read_text() if p.exists() else ""
tail = old[old.index("## 9."):] if "## 9." in old else "## 9. Sources by session\n\n(to fill from sources-raw.md)\n"
p.write_text("\n".join(L) + "\n" + tail)
print("wrote", p.name)

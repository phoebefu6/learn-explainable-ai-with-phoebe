"""Corbel Credit - the constructed case for learn-explainable-ai-with-phoebe. Internal.

Everything here is made up for teaching. One file defines the applicants and the loan model and computes
every number the pages state; it writes assets/model-data.js for the in-page model (assets/model-live.js),
and compare_model.py checks that the page computes the same numbers.

Run: python3 materials/corbel.py          (write model-data.js and the starter, print key numbers)
     python3 materials/corbel.py --json   (key numbers as JSON)
"""
from __future__ import annotations

import csv
import json
import math
import random
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
N = 2000                 # applicants in the year
NB = 200                 # rows in each comparison group used for SHAP and partial dependence
CUT = 60.0               # approve when the score is 60 or more
FEATURES = ["income", "loan", "debt", "missed", "history", "address"]
LABELS = {"income": "Income", "loan": "Loan amount", "debt": "Debt ratio", "missed": "Missed payments",
          "history": "Credit history", "address": "Years at address"}
UNITS = {"income": "k a year", "loan": "k", "debt": "% of income", "missed": "in 2 years",
         "history": "years", "address": "years"}
ACTIONABLE = {"income": True, "loan": True, "debt": True, "missed": False, "history": False, "address": False}


# ---------------------------------------------------------------- applicants
def make_rows() -> list[dict]:
    rng = random.Random(7)
    rows = []
    for i in range(N):
        income = int(round(min(160, max(18, math.exp(rng.gauss(math.log(48), 0.35))))))
        loan = int(round(min(80, max(2, income * math.exp(rng.gauss(math.log(0.35), 0.3))))))
        debt = int(round(min(70, max(5, rng.gauss(32, 10)))))
        u = rng.random()
        missed = 0 if u < 0.70 else 1 if u < 0.88 else 2 if u < 0.96 else 3
        history = int(round(min(25, max(0, rng.gauss(9, 5)))))
        address = int(round(min(20, max(0, rng.expovariate(1 / 5)))))
        rows.append({"id": 1001 + i, "income": income, "loan": loan, "debt": debt, "missed": missed,
                     "history": history, "address": address})
    for r in rows:
        r["score"] = score_a(r)
    out = random.Random(8)
    for r in rows:
        r["repaid"] = 1 if out.random() < sigmoid(z_a(r)) else 0
    return rows


def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))


# ---------------------------------------------------------------- model A, the production model
# A hand-set logistic score. High debt hurts more when income is under 45k (the interaction session 4 finds).
def z_a(r: dict) -> float:
    z = (1.0 + 1.1 * math.log(r["income"] / 48) - 1.3 * math.log(r["loan"] / 17) - 0.045 * (r["debt"] - 32)
         - 0.75 * r["missed"] + 0.06 * (r["history"] - 9) + 0.02 * (r["address"] - 5))
    if r["income"] < 45:
        z -= 0.07 * max(0, r["debt"] - 38)
    return z


def score_a(r: dict) -> float:
    return 100 * sigmoid(z_a(r))


# ---------------------------------------------------------------- model B, rebuilt without income
def b_vec(r: dict) -> list[float]:
    return [1.0, math.log(r["loan"] / 17), r["debt"] - 32, r["missed"], r["history"] - 9, r["address"] - 5]


def fit_b(rows: list[dict]) -> list[float]:
    X = np.array([b_vec(r) for r in rows]); y = np.array([r["repaid"] for r in rows], float)
    w = np.zeros(X.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-X @ w)); W = p * (1 - p)
        w = w + np.linalg.solve(X.T @ (X * W[:, None]), X.T @ (y - p))
    return [float(v) for v in w]


def score_b(r: dict, wb: list[float]) -> float:
    return 100 * sigmoid(sum(a * b for a, b in zip(wb, b_vec(r))))


# ---------------------------------------------------------------- the same random numbers as the page
def mulberry32(seed: int):
    s = [seed & 0xFFFFFFFF]

    def imul(a: int, b: int) -> int:
        return (a * b) & 0xFFFFFFFF

    def r() -> float:
        s[0] = (s[0] + 0x6D2B79F5) & 0xFFFFFFFF
        t = s[0]
        t = imul(t ^ (t >> 15), 1 | t)
        t = ((t + imul(t ^ (t >> 7), 61 | t)) & 0xFFFFFFFF) ^ t
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296
    return r


def shuffled(n: int, seed: int) -> list[int]:
    r = mulberry32(seed); idx = list(range(n))
    for i in range(n - 1, 0, -1):
        j = int(r() * (i + 1)); idx[i], idx[j] = idx[j], idx[i]
    return idx


# ---------------------------------------------------------------- session 2: importance by shuffling
REPS = 5


def accuracy(rows, f) -> float:
    return sum(1 for r in rows if (f(r) >= CUT) == (r["repaid"] == 1)) / len(rows)


def importance(rows, f, feat: str) -> float:
    """mean drop in accuracy when one column is shuffled, over REPS fixed shuffles"""
    base = accuracy(rows, f); k = FEATURES.index(feat); drops = []
    for rep in range(REPS):
        idx = shuffled(len(rows), 1000 * (k + 1) + rep)
        mixed = [dict(r, **{feat: rows[idx[i]][feat]}) for i, r in enumerate(rows)]
        drops.append(base - accuracy(mixed, f))
    return sum(drops) / REPS


def impossible_share(rows, feat: str) -> float:
    """after one shuffle of feat, the share of rows whose loan-to-income ratio lies outside every real applicant's"""
    lo = min(r["loan"] / r["income"] for r in rows); hi = max(r["loan"] / r["income"] for r in rows)
    idx = shuffled(len(rows), 1000 * (FEATURES.index(feat) + 1))
    bad = 0
    for i, r in enumerate(rows):
        m = dict(r, **{feat: rows[idx[i]][feat]})
        q = m["loan"] / m["income"]
        bad += 1 if (q < lo or q > hi) else 0
    return bad / len(rows)


# ---------------------------------------------------------------- session 3: exact Shapley values
def groups(rows: list[dict]) -> dict:
    allb = [rows[i] for i in shuffled(N, 77)[:NB]]
    appr = [r for r in rows if r["score"] >= CUT]
    apprb = [appr[i] for i in shuffled(len(appr), 78)[:NB]]
    med = {f: sorted(r[f] for r in appr)[len(appr) // 2] for f in FEATURES}
    return {"all": allb, "approved": apprb, "typical": [dict(med, id=0)]}


def shap(x: dict, back: list[dict], f=score_a) -> dict:
    n = len(FEATURES); v = {}
    for k in range(n + 1):
        for S in combinations(range(n), k):
            keep = set(S)
            tot = 0.0
            for b in back:
                m = {FEATURES[j]: (x if j in keep else b)[FEATURES[j]] for j in range(n)}
                tot += f(m)
            v[frozenset(S)] = tot / len(back)
    phi = {}
    for i in range(n):
        s = 0.0
        others = [j for j in range(n) if j != i]
        for k in range(n):
            w = math.factorial(k) * math.factorial(n - k - 1) / math.factorial(n)
            for S in combinations(others, k):
                s += w * (v[frozenset(S) | {i}] - v[frozenset(S)])
        phi[FEATURES[i]] = s
    return {"base": v[frozenset()], "score": v[frozenset(range(n))], "phi": phi}


# ---------------------------------------------------------------- session 4: partial dependence
GRID = {"income": list(range(20, 145, 5)), "debt": list(range(6, 72, 3)), "loan": list(range(2, 82, 3))}
NICE = 40


def pdp(back: list[dict], feat: str) -> dict:
    curves = []
    for b in back:
        curves.append([score_a(dict(b, **{feat: g})) for g in GRID[feat]])
    mean = [sum(c[i] for c in curves) / len(curves) for i in range(len(GRID[feat]))]
    lo = min(r["loan"] / r["income"] for r in ROWS); hi = max(r["loan"] / r["income"] for r in ROWS)
    out = 0
    for b in back:
        for g in GRID[feat]:
            m = dict(b, **{feat: g}); q = m["loan"] / m["income"]
            out += 1 if (q < lo or q > hi) else 0
    low = [i for i, b in enumerate(back) if b["income"] < 45]
    def avg(ix):
        return [sum(curves[j][i] for j in ix) / len(ix) for i in range(len(GRID[feat]))]
    return {"mean": mean, "outside": out / (len(back) * len(GRID[feat])),
            "low": avg(low), "high": avg([i for i in range(len(back)) if i not in low]), "nlow": len(low)}


# ---------------------------------------------------------------- session 5: counterfactuals
BOUNDS = {"income": (1.0, 1.30), "loan": (0.5, 1.0), "debt": (15, None)}   # realistic: +30% income, half the loan, debt down to 15%


def single_cf(x: dict, feat: str):
    """smallest change in one actionable feature that reaches the cut, inside the realistic bounds, or None"""
    if feat == "income":
        for v in range(x["income"], int(math.floor(x["income"] * BOUNDS["income"][1])) + 1):
            if score_a(dict(x, income=v)) >= CUT:
                return v
    elif feat == "loan":
        for v in range(x["loan"], max(1, int(math.ceil(x["loan"] * BOUNDS["loan"][0]))) - 1, -1):
            if score_a(dict(x, loan=v)) >= CUT:
                return v
    else:
        for v in range(x["debt"], BOUNDS["debt"][0] - 1, -1):
            if score_a(dict(x, debt=v)) >= CUT:
                return v
    return None


def unbounded_cf(x: dict, feat: str):
    """the same search without the realistic bounds (income to 400k, loan to 1k, debt to 0)"""
    rng = {"income": range(x["income"], 401), "loan": range(x["loan"], 0, -1), "debt": range(x["debt"], -1, -1)}[feat]
    for v in rng:
        if score_a(dict(x, **{feat: v})) >= CUT:
            return v
    return None


# ---------------------------------------------------------------- the applicants the pages explain
def pick_cases(rows: list[dict]) -> dict:
    dec = [r for r in rows if r["score"] < CUT]
    def first(cond):
        return next(r for r in sorted(dec, key=lambda r: r["id"]) if cond(r))
    c = {
        "lowincome": first(lambda r: r["income"] < 40 and r["debt"] >= 46 and r["missed"] == 0 and 45 <= r["score"] < CUT and r["loan"] <= 0.35 * r["income"]),
        "bigloan": first(lambda r: r["loan"] >= 0.55 * r["income"] and r["missed"] == 0 and r["debt"] < 34 and r["income"] >= 50 and r["score"] >= 45),
        "missed": first(lambda r: r["missed"] == 3 and r["debt"] < 32 and r["income"] >= 50 and r["loan"] <= 0.4 * r["income"]),
        "near": next(r for r in sorted(rows, key=lambda r: r["id"]) if CUT <= r["score"] < CUT + 1.5 and r["missed"] == 1),
    }
    return {k: v["id"] for k, v in c.items()}


CASE_NAMES = {"lowincome": "Low income, high debt", "bigloan": "Large loan for the income",
              "missed": "Three missed payments", "near": "Just approved"}

# ---------------------------------------------------------------- session 6: an explanation vendor's pitch
CLAIMS = [
    ("c1", "Our dashboard shows SHAP values for every decision, so the model is explained.", True,
     "Explained to whom, for what? Ask which comparison group the values use, and whether the person who must act on them can read them."),
    ("c2", "Every explanation adds up: the feature values sum to the score minus the average score.", False, ""),
    ("c3", "Because income ranks low in our importance chart, the model does not depend on income.", True,
     "Importance by shuffling splits credit between related columns. Ask what happens to the ranking when a related column is removed, and whether a proxy carries the same signal."),
    ("c4", "Our explanations show the model is fair: race is never among the top reasons.", True,
     "An explanation can be made to hide a feature (Slack and colleagues, 2020). Ask for a fairness test on outcomes by group, not a reading of reasons."),
    ("c5", "Each declined customer gets the four main reasons, ranked, in the notice.", False, ""),
    ("c6", "Our chatbot explains each decision in plain language by reasoning step by step.", True,
     "Written reasoning is not always what drove the answer (Turpin and colleagues, 2023). Ask how the vendor tested that the reasons match the decision."),
    ("c7", "Attention heatmaps show exactly which words the language model used.", True,
     "Whether attention explains a prediction is argued in both directions (Jain and Wallace; Wiegreffe and Pinter, 2019). Ask for a test, such as removing the highlighted words and measuring the change."),
    ("c8", "Our counterfactuals only change columns a customer can change, within limits we publish, and say so when no realistic change exists.", False, ""),
    ("c9", "Explanations are identical after every monthly retrain.", True,
     "If the model changes, its explanations change. Ask what the vendor monitors between retrains, and what counts as a change worth telling customers about."),
    ("c10", "A partial dependence plot shows how each customer's score responds to debt.", True,
     "A partial dependence plot is an average. Ask for the individual curves, and whether groups go in different directions."),
    ("c11", "We keep a log of every explanation sent, with the model version that produced it.", False, ""),
    ("c12", "We show the comparison group used for each explanation alongside it.", False, ""),
]


# ---------------------------------------------------------------- key numbers
def key_numbers() -> dict:
    rows = ROWS; wb = WB; g = GROUPS
    fa = score_a; fb = lambda r: score_b(r, wb)
    appr = [r for r in rows if r["score"] >= CUT]
    lr = [math.log(r["loan"]) for r in rows]; li = [math.log(r["income"]) for r in rows]
    out = {
        "n": N, "approved": len(appr), "approval_rate": len(appr) / N,
        "repaid_rate": sum(r["repaid"] for r in rows) / N,
        "acc_a": accuracy(rows, fa), "acc_b": accuracy(rows, fb),
        "corr_log_income_loan": float(np.corrcoef(lr, li)[0, 1]),
        "agree_ab": sum(1 for r in rows if (fa(r) >= CUT) == (fb(r) >= CUT)) / N,
        "imp_a": {f: importance(rows, fa, f) for f in FEATURES},
        "imp_b": {f: importance(rows, fb, f) for f in FEATURES},
        "impossible_after_shuffle": {f: impossible_share(rows, f) for f in ("income", "loan")},
        "wb": wb,
        "cases": {},
        "pdp": {f: pdp(g["all"], f) for f in GRID},
    }
    for k, cid in CASES.items():
        x = BYID[cid]
        out["cases"][k] = {
            "id": cid, "score": x["score"],
            "shap": {b: shap(x, g[b]) for b in ("all", "approved", "typical")},
            "cf": {f: single_cf(x, f) for f in ("income", "loan", "debt")},
            "cf_unbounded": {f: unbounded_cf(x, f) for f in ("income", "loan", "debt")},
        }
    out["claims"] = {"total": len(CLAIMS), "gaps": sum(1 for c in CLAIMS if c[2])}
    return out


# ---------------------------------------------------------------- files
def write_starter() -> None:
    d = ROOT / "starter"; d.mkdir(exist_ok=True)
    with open(d / "corbel-applicants.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["applicant_id", "income_k", "loan_k", "debt_ratio_pct", "missed_payments_2y", "credit_history_years",
                    "years_at_address", "model_score", "decision", "repaid"])
        for r in ROWS:
            w.writerow([r["id"], r["income"], r["loan"], r["debt"], r["missed"], r["history"], r["address"],
                        f'{r["score"]:.1f}', "approve" if r["score"] >= CUT else "decline", r["repaid"]])


def write() -> dict:
    kn = key_numbers()
    data = {
        "features": FEATURES, "labels": LABELS, "units": UNITS, "actionable": ACTIONABLE, "cut": CUT,
        "rows": [[r[f] for f in FEATURES] + [r["repaid"]] for r in ROWS],
        "ids": [r["id"] for r in ROWS],
        "wb": WB, "reps": REPS,
        "groups": {k: [[b[f] for f in FEATURES] for b in v] for k, v in GROUPS.items()},
        "grid": GRID, "nice": NICE, "bounds": BOUNDS,
        "cases": [[k, CASES[k], CASE_NAMES[k]] for k in CASES],
        "claims": [list(c) for c in CLAIMS],
    }
    js = "// Corbel Credit, constructed for teaching. Written by materials/corbel.py; do not edit.\n"
    js += "window.CORBEL = " + json.dumps(data, separators=(",", ":")) + ";\n"
    (ROOT / "assets" / "model-data.js").write_text(js)
    write_starter()
    return kn


ROWS = make_rows()
BYID = {r["id"]: r for r in ROWS}
WB = fit_b(ROWS)
GROUPS = groups(ROWS)
CASES = pick_cases(ROWS)

if __name__ == "__main__":
    kn = write()
    if "--json" in sys.argv:
        print(json.dumps(kn, indent=1, default=str))
    else:
        print("wrote assets/model-data.js", (ROOT / "assets" / "model-data.js").stat().st_size // 1024, "KB")

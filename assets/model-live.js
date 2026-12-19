// Corbel Credit, the live model for learn-explainable-ai-with-phoebe. Constructed for teaching.
// Part 1 (MODEL) is pure and runs in node too: materials/compare_model.py checks it against materials/corbel.py.
// Part 2 draws the exercise. Modes (data-mode on #xai-bench): importance, shap, pdp, counterfactual, review.
(function (root) {
  "use strict";
  var C = root.CORBEL;
  var F = C.features, NF = F.length, CUT = C.cut;

  // ------------------------------------------------------------------ MODEL
  function sigmoid(z) { return 1 / (1 + Math.exp(-z)); }
  function obj(a) { var o = {}; F.forEach(function (f, i) { o[f] = a[i]; }); return o; }
  function zA(r) {
    var z = 1.0 + 1.1 * Math.log(r.income / 48) - 1.3 * Math.log(r.loan / 17) - 0.045 * (r.debt - 32) -
      0.75 * r.missed + 0.06 * (r.history - 9) + 0.02 * (r.address - 5);
    if (r.income < 45) z -= 0.07 * Math.max(0, r.debt - 38);
    return z;
  }
  function scoreA(r) { return 100 * sigmoid(zA(r)); }
  function scoreB(r) {
    var v = [1.0, Math.log(r.loan / 17), r.debt - 32, r.missed, r.history - 9, r.address - 5], z = 0;
    for (var i = 0; i < v.length; i++) z += C.wb[i] * v[i];
    return 100 * sigmoid(z);
  }
  var ROWS = C.rows.map(function (a) { var o = obj(a); o.repaid = a[NF]; return o; });
  var BYID = {}; C.ids.forEach(function (id, i) { BYID[id] = ROWS[i]; });
  var GROUPS = {}; Object.keys(C.groups).forEach(function (k) { GROUPS[k] = C.groups[k].map(obj); });

  function mulberry32(a) {
    return function () {
      a = (a + 0x6D2B79F5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function shuffled(n, seed) {
    var r = mulberry32(seed), idx = [];
    for (var i = 0; i < n; i++) idx.push(i);
    for (var k = n - 1; k > 0; k--) { var j = Math.floor(r() * (k + 1)), t = idx[k]; idx[k] = idx[j]; idx[j] = t; }
    return idx;
  }
  function withF(r, f, v) { var o = {}; for (var k in r) o[k] = r[k]; o[f] = v; return o; }
  function accuracy(rows, fn) { var n = 0; rows.forEach(function (r) { if ((fn(r) >= CUT) === (r.repaid === 1)) n++; }); return n / rows.length; }
  function importance(rows, fn, feat) {
    var base = accuracy(rows, fn), k = F.indexOf(feat), tot = 0;
    for (var rep = 0; rep < C.reps; rep++) {
      var idx = shuffled(rows.length, 1000 * (k + 1) + rep);
      tot += base - accuracy(rows.map(function (r, i) { return withF(r, feat, rows[idx[i]][feat]); }), fn);
    }
    return tot / C.reps;
  }
  var RATIO = (function () { var lo = Infinity, hi = -Infinity; ROWS.forEach(function (r) { var q = r.loan / r.income; lo = Math.min(lo, q); hi = Math.max(hi, q); }); return [lo, hi]; })();
  function outside(m) { var q = m.loan / m.income; return q < RATIO[0] || q > RATIO[1]; }
  function impossibleShare(feat) {
    var idx = shuffled(ROWS.length, 1000 * (F.indexOf(feat) + 1)), bad = 0;
    ROWS.forEach(function (r, i) { if (outside(withF(r, feat, ROWS[idx[i]][feat]))) bad++; });
    return bad / ROWS.length;
  }
  function fact(n) { var f = 1; for (var i = 2; i <= n; i++) f *= i; return f; }
  function shap(x, back) {
    var v = new Array(1 << NF);
    for (var mask = 0; mask < (1 << NF); mask++) {
      var tot = 0;
      for (var b = 0; b < back.length; b++) {
        var m = {};
        for (var j = 0; j < NF; j++) m[F[j]] = (mask & (1 << j)) ? x[F[j]] : back[b][F[j]];
        tot += scoreA(m);
      }
      v[mask] = tot / back.length;
    }
    var phi = {};
    for (var i = 0; i < NF; i++) {
      var s = 0;
      for (var mk = 0; mk < (1 << NF); mk++) {
        if (mk & (1 << i)) continue;
        var k = 0; for (var q = 0; q < NF; q++) if (mk & (1 << q)) k++;
        s += fact(k) * fact(NF - k - 1) / fact(NF) * (v[mk | (1 << i)] - v[mk]);
      }
      phi[F[i]] = s;
    }
    return { base: v[0], score: v[(1 << NF) - 1], phi: phi };
  }
  function pdp(back, feat) {
    var g = C.grid[feat];
    var curves = back.map(function (b) { return g.map(function (v) { return scoreA(withF(b, feat, v)); }); });
    function avg(ix) { return g.map(function (_, i) { var s = 0; ix.forEach(function (j) { s += curves[j][i]; }); return s / ix.length; }); }
    var all = back.map(function (_, i) { return i; }), low = all.filter(function (i) { return back[i].income < 45; });
    var out = 0; back.forEach(function (b) { g.forEach(function (v) { if (outside(withF(b, feat, v))) out++; }); });
    return { mean: avg(all), outside: out / (back.length * g.length), low: avg(low), high: avg(all.filter(function (i) { return low.indexOf(i) < 0; })), nlow: low.length, curves: curves };
  }
  function singleCf(x, feat) {
    var v;
    if (feat === "income") { for (v = x.income; v <= Math.floor(x.income * C.bounds.income[1]); v++) if (scoreA(withF(x, "income", v)) >= CUT) return v; }
    else if (feat === "loan") { for (v = x.loan; v >= Math.max(1, Math.ceil(x.loan * C.bounds.loan[0])); v--) if (scoreA(withF(x, "loan", v)) >= CUT) return v; }
    else { for (v = x.debt; v >= C.bounds.debt[0]; v--) if (scoreA(withF(x, "debt", v)) >= CUT) return v; }
    return null;
  }
  function unboundedCf(x, feat) {
    var v;
    if (feat === "income") { for (v = x.income; v <= 400; v++) if (scoreA(withF(x, "income", v)) >= CUT) return v; }
    else if (feat === "loan") { for (v = x.loan; v >= 1; v--) if (scoreA(withF(x, "loan", v)) >= CUT) return v; }
    else { for (v = x.debt; v >= 0; v--) if (scoreA(withF(x, "debt", v)) >= CUT) return v; }
    return null;
  }
  function corr(a, b) {
    var n = a.length, ma = 0, mb = 0, sab = 0, saa = 0, sbb = 0, i;
    for (i = 0; i < n; i++) { ma += a[i]; mb += b[i]; } ma /= n; mb /= n;
    for (i = 0; i < n; i++) { sab += (a[i] - ma) * (b[i] - mb); saa += (a[i] - ma) * (a[i] - ma); sbb += (b[i] - mb) * (b[i] - mb); }
    return sab / Math.sqrt(saa * sbb);
  }
  function scoreClaims(flags) {
    var gaps = C.claims.filter(function (c) { return c[2]; }).map(function (c) { return c[0]; });
    return { found: gaps.filter(function (g) { return flags.indexOf(g) >= 0; }), missed: gaps.filter(function (g) { return flags.indexOf(g) < 0; }),
      extra: flags.filter(function (f) { return gaps.indexOf(f) < 0; }), total: gaps.length };
  }
  function caseRow(k) { var c = C.cases.filter(function (c) { return c[0] === k; })[0]; return BYID[c[1]]; }
  function keyNumbers() {
    var appr = ROWS.filter(function (r) { return scoreA(r) >= CUT; }), impA = {}, impB = {}, pd = {}, cases = {};
    F.forEach(function (f) { impA[f] = importance(ROWS, scoreA, f); impB[f] = importance(ROWS, scoreB, f); });
    Object.keys(C.grid).forEach(function (f) { var p = pdp(GROUPS.all, f); delete p.curves; pd[f] = p; });
    C.cases.forEach(function (c) {
      var x = BYID[c[1]], sh = {}, cf = {}, cu = {};
      ["all", "approved", "typical"].forEach(function (b) { sh[b] = shap(x, GROUPS[b]); });
      ["income", "loan", "debt"].forEach(function (f) { cf[f] = singleCf(x, f); cu[f] = unboundedCf(x, f); });
      cases[c[0]] = { id: c[1], score: scoreA(x), shap: sh, cf: cf, cf_unbounded: cu };
    });
    var agree = 0; ROWS.forEach(function (r) { if ((scoreA(r) >= CUT) === (scoreB(r) >= CUT)) agree++; });
    return { n: ROWS.length, approved: appr.length, approval_rate: appr.length / ROWS.length,
      repaid_rate: ROWS.reduce(function (s, r) { return s + r.repaid; }, 0) / ROWS.length,
      acc_a: accuracy(ROWS, scoreA), acc_b: accuracy(ROWS, scoreB),
      corr_log_income_loan: corr(ROWS.map(function (r) { return Math.log(r.loan); }), ROWS.map(function (r) { return Math.log(r.income); })),
      agree_ab: agree / ROWS.length, imp_a: impA, imp_b: impB,
      impossible_after_shuffle: { income: impossibleShare("income"), loan: impossibleShare("loan") },
      wb: C.wb, cases: cases, pdp: pd,
      claims: { total: C.claims.length, gaps: C.claims.filter(function (c) { return c[2]; }).length } };
  }
  var MODEL = { scoreA: scoreA, scoreB: scoreB, accuracy: accuracy, importance: importance, shap: shap, pdp: pdp,
    singleCf: singleCf, unboundedCf: unboundedCf, scoreClaims: scoreClaims, keyNumbers: keyNumbers };
  root.MODEL = MODEL;
  if (typeof document === "undefined") return;

  // ------------------------------------------------------------------ drawing helpers
  var NS = "http://www.w3.org/2000/svg";
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
  function sv(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  function txt(parent, x, y, s, anchor, cls) { var t = sv("text", { x: x, y: y, "text-anchor": anchor || "start", "class": cls || "" }, parent); t.textContent = s; return t; }
  function widthOf(host) { return Math.max(300, Math.round(host.getBoundingClientRect().width || 760)); }
  function gb(n, d) { return n.toLocaleString("en-GB", { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); }
  function pct(v, d) { return gb(v * 100, d === undefined ? 1 : d) + "%"; }
  function pts(v) { var s = gb(Math.abs(v), 1); return (v > 0.05 ? "+" : v < -0.05 ? "-" : "") + s; }
  var INDIGO = "#3B2F8F", SOFT = "#E1DEF7", AMBER = "#FDE9C4", AMBERINK = "#92400E", RED = "#991B1B", REDBG = "#FEF2F2", FAINT = "#C9C5E8", MUTED = "#4A4766", INK = "#1B1838";
  function L(f) { return C.labels[f]; }
  function unitVal(f, v) { return f === "income" || f === "loan" ? v + "k" : f === "debt" ? v + "%" : String(v); }

  function chipRow(label, opts, cur, onPick) {
    var row = el("div", "xai-row"); row.setAttribute("role", "group"); row.setAttribute("aria-label", label);
    row.appendChild(el("span", "xai-rlabel", label));
    var btns = opts.map(function (o) {
      var b = el("button", "xai-chip", o.label); b.type = "button"; b.setAttribute("data-k", o.k);
      b.addEventListener("click", function () { onPick(o.v); set(o.v); });
      row.appendChild(b); return b;
    });
    function set(v) { btns.forEach(function (b, i) { var on = opts[i].v === v; b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); }); }
    set(cur); row.set = set; return row;
  }
  function metric(box, label, value, unit) {
    var m = el("div", "xai-metric");
    m.appendChild(el("span", "xai-mlabel", label)); m.appendChild(el("span", "xai-mvalue", value)); m.appendChild(el("span", "xai-munit", unit));
    box.appendChild(m);
  }
  function legend(host, items) {
    var p = el("p", "xai-legend");
    items.forEach(function (it) { var s = el("span"); var i = el("i"); i.style.background = it[0]; if (it[2]) i.style.borderColor = it[2]; s.appendChild(i); s.appendChild(document.createTextNode(it[1])); p.appendChild(s); });
    host.appendChild(p);
  }
  function live(host) { var l = el("p", "xai-live"); l.setAttribute("aria-live", "polite"); host.appendChild(l); return l; }
  function panel(host, title, intro) {
    var p = el("div", "xai-panel"); p.appendChild(el("h4", "", title)); if (intro) p.appendChild(el("p", "xai-intro", intro)); host.appendChild(p); return p;
  }
  function questions(host, Q) {
    var p = panel(host, Q.length + " questions", "Answer from the exercise above. Then check.");
    var sels = Q.map(function (q, i) {
      var r = el("div", "xai-qrow"), lab = el("label", "xai-q", (i + 1) + ". " + q[0]), s = el("select", "xai-select");
      s.id = "xai-q" + (i + 1); lab.htmlFor = s.id; s.setAttribute("data-k", "q" + (i + 1));
      s.appendChild(el("option", "", "Choose")); s.options[0].value = "";
      q[1].forEach(function (o) { var op = el("option", "", o); op.value = o; s.appendChild(op); });
      r.appendChild(lab); r.appendChild(s); p.appendChild(r); return s;
    });
    var go = el("button", "xai-chip xai-go", "Check my answers"); go.type = "button"; go.setAttribute("data-k", "check"); p.appendChild(go);
    var res = live(p);
    go.addEventListener("click", function () {
      var wrong = [];
      sels.forEach(function (s, i) { if (s.value !== Q[i][2]) wrong.push(i + 1); });
      res.textContent = wrong.length ? (Q.length - wrong.length) + " of " + Q.length + " right. Not yet: question" + (wrong.length > 1 ? "s " : " ") + wrong.join(", ") + ". Use the exercise again." :
        Q.length + " of " + Q.length + " right. Every answer came from the model, not from a guess.";
    });
  }
  function uniq(a) { return a.filter(function (v, i) { return a.indexOf(v) === i; }); }

  // horizontal bars, one per feature, sorted
  function hbars(host, items, unitFn, aria) {
    var W = widthOf(host), lab = W < 500 ? 112 : 150, row = 30, H = items.length * row + 10, x0 = lab, x1 = W - 70;
    var max = Math.max.apply(null, items.map(function (it) { return Math.abs(it[1]); }).concat([1e-9]));
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "xai-svg", role: "img", "aria-label": aria });
    items.forEach(function (it, i) {
      var y = 6 + i * row, w = Math.max(0, (x1 - x0) * Math.max(0, it[1]) / max);
      txt(svg, 0, y + 17, it[0], "start", "xai-t");
      sv("rect", { x: x0, y: y + 4, width: x1 - x0, height: 18, rx: 4, fill: "#F5F4FD" }, svg);
      sv("rect", { x: x0, y: y + 4, width: Math.max(w, it[1] > 0 ? 2 : 0), height: 18, rx: 4, fill: it[2] || INDIGO }, svg);
      txt(svg, x0 + Math.max(w, 0) + 6, y + 17, unitFn(it[1]), "start", "xai-ts");
    });
    host.appendChild(svg);
  }

  // ------------------------------------------------------------------ mode: importance (session 2)
  function mountImportance(host) {
    var st = { m: "a", f: "income" }, cache = {};
    function imp(m) { if (!cache[m]) { cache[m] = {}; F.forEach(function (f) { cache[m][f] = importance(ROWS, m === "a" ? scoreA : scoreB, f); }); } return cache[m]; }
    var p = panel(host, "Shuffle and re-rank", "Shuffling one column breaks its link to the outcome. The accuracy the model loses is that column's importance. Model A is in use at Corbel; Model B was rebuilt without income. Both are scored on the same 2,000 applicants.");
    p.appendChild(chipRow("Model", [{ label: "Model A (in use)", k: "m:a", v: "a" }, { label: "Model B (built without income)", k: "m:b", v: "b" }], st.m, function (v) { st.m = v; update(); }));
    var mb = el("div", "xai-metrics"); p.appendChild(mb);
    var chart = el("div", "xai-chart"); p.appendChild(chart);
    p.appendChild(chipRow("Look closer at", F.map(function (f) { return { label: L(f), k: "f:" + f, v: f }; }), st.f, function (v) { st.f = v; update(); }));
    var say = live(p);
    function update() {
      var fn = st.m === "a" ? scoreA : scoreB, I = imp(st.m), acc = accuracy(ROWS, fn);
      mb.innerHTML = "";
      metric(mb, "Accuracy", pct(acc), "decisions that matched who repaid");
      metric(mb, "Approved", gb(ROWS.filter(function (r) { return fn(r) >= CUT; }).length), "of 2,000 applicants");
      chart.innerHTML = "";
      var items = F.map(function (f) { return [L(f), I[f] * 100, f === st.f ? AMBERINK : INDIGO]; }).sort(function (a, b) { return b[1] - a[1]; });
      hbars(chart, items, function (v) { return gb(v, 2) + " pts"; }, "Accuracy lost when each column is shuffled, model " + st.m.toUpperCase());
      var d = I[st.f] * 100, extra = (st.f === "income" || st.f === "loan") ? " After one shuffle, " + pct(impossibleShare(st.f)) + " of the shuffled applicants have a loan-to-income ratio no real applicant has." : "";
      say.textContent = (st.m === "b" && st.f === "income" ? "Model B never reads income, so shuffling it costs nothing." :
        "Shuffling " + L(st.f).toLowerCase() + " costs model " + st.m.toUpperCase() + " " + gb(d, 2) + " points of accuracy (average of " + C.reps + " shuffles)." + (d < 0 ? " Below zero means the shuffled column did slightly better by chance: read it as no importance." : "")) + extra;
    }
    update();
    var A = imp("a"), B = imp("b");
    var top = F.slice().sort(function (a, b) { return A[b] - A[a]; })[0];
    var change = B.loan < 0.5 * A.loan ? "It falls by more than half" : B.loan > 1.5 * A.loan ? "It rises by more than half" : "It stays about the same";
    var agree = 0; ROWS.forEach(function (r) { if ((scoreA(r) >= CUT) === (scoreB(r) >= CUT)) agree++; });
    var ag = agree / ROWS.length;
    questions(host, [
      ["Under Model A, which column costs the most accuracy when shuffled?", F.map(L), L(top)],
      ["Under Model A, which ranks higher: income or loan amount?", ["Income", "Loan amount", "They tie"], A.income > A.loan ? "Income" : "Loan amount"],
      ["Switch to Model B. What happens to loan amount's importance?", ["It rises by more than half", "It stays about the same", "It falls by more than half"], change],
      ["How often do Model A and Model B make the same decision?", uniq([pct(ag), pct(accuracy(ROWS, scoreA)), pct(0.5), pct(ROWS.filter(function (r) { return scoreA(r) >= CUT; }).length / ROWS.length)]), pct(ag)]
    ]);
  }

  // ------------------------------------------------------------------ mode: shap (session 3, the main exercise)
  var GNAMES = { all: "All applicants", approved: "Approved applicants", typical: "One typical approved applicant" };
  function waterfall(host, x, s, gname) {
    var W = widthOf(host), lab = W < 500 ? 118 : 160, row = 30, items = F.slice().sort(function (a, b) { return Math.abs(s.phi[b]) - Math.abs(s.phi[a]); });
    var H = (items.length + 2) * row + 34, x0 = lab, x1 = W - 58;
    function X(v) { return x0 + (x1 - x0) * v / 100; }
    var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "xai-svg", role: "img",
      "aria-label": "From the average score of " + gname + ", " + gb(s.base, 1) + ", to this applicant's score, " + gb(s.score, 1) + "." });
    [0, 20, 40, 60, 80, 100].forEach(function (v) { txt(svg, X(v), H - 6, String(v), "middle", "xai-ts"); });
    sv("line", { x1: X(CUT), y1: 4, x2: X(CUT), y2: H - 20, stroke: AMBERINK, "stroke-width": 1.5, "stroke-dasharray": "4 3" }, svg);
    var y = 6, cur = s.base;
    txt(svg, 0, y + 17, W < 500 ? "Group average" : "Average of the group", "start", "xai-t");
    sv("rect", { x: X(0), y: y + 4, width: X(s.base) - X(0), height: 18, rx: 4, fill: SOFT }, svg);
    txt(svg, X(s.base) + 6, y + 17, gb(s.base, 1), "start", "xai-ts");
    items.forEach(function (f, i) {
      y = 6 + (i + 1) * row; var v = s.phi[f], a = Math.min(cur, cur + v), b = Math.max(cur, cur + v);
      txt(svg, 0, y + 17, L(f) + " " + unitVal(f, x[f]), "start", "xai-t");
      sv("rect", { x: X(a), y: y + 4, width: Math.max(2, X(b) - X(a)), height: 18, rx: 3, fill: v >= 0 ? INDIGO : AMBER, stroke: v >= 0 ? INDIGO : AMBERINK, "stroke-width": 1 }, svg);
      var tx = v >= 0 ? X(b) + 6 : X(a) - 6;
      txt(svg, tx, y + 17, pts(v), v >= 0 ? "start" : "end", "xai-ts");
      cur += v;
    });
    y = 6 + (items.length + 1) * row;
    txt(svg, 0, y + 17, "This applicant", "start", "xai-t");
    sv("rect", { x: X(0), y: y + 4, width: X(s.score) - X(0), height: 18, rx: 4, fill: s.score >= CUT ? INDIGO : REDBG, stroke: s.score >= CUT ? INDIGO : RED }, svg);
    txt(svg, X(s.score) + 6, y + 17, gb(s.score, 1), "start", "xai-ts");
    host.appendChild(svg);
    legend(host, [[INDIGO, "pushes the score up"], [AMBER, "pushes it down", AMBERINK], [REDBG, "declined (under 60)", RED]]);
  }
  function mountShap(host) {
    var st = { c: C.cases[0][0], g: "all" }, cache = {};
    function get(c, g) { var k = c + "|" + g; if (!cache[k]) cache[k] = shap(caseRow(c), GROUPS[g]); return cache[k]; }
    var p = panel(host, "Read an explanation, then change what it is compared with", "Each bar is one column's Shapley value: its share of the gap between the group's average score and this applicant's score, computed exactly from all 64 combinations of the six columns. Approval needs 60.");
    p.appendChild(chipRow("Applicant", C.cases.map(function (c) { return { label: c[2] + " (" + c[1] + ")", k: "c:" + c[0], v: c[0] }; }), st.c, function (v) { st.c = v; update(); }));
    p.appendChild(chipRow("Compared with", ["all", "approved", "typical"].map(function (g) { return { label: GNAMES[g], k: "g:" + g, v: g }; }), st.g, function (v) { st.g = v; update(); }));
    var mb = el("div", "xai-metrics"); p.appendChild(mb);
    var chart = el("div", "xai-chart"); p.appendChild(chart);
    var say = live(p);
    function update() {
      var x = caseRow(st.c), s = get(st.c, st.g), sum = 0; F.forEach(function (f) { sum += s.phi[f]; });
      mb.innerHTML = "";
      metric(mb, "Group average", gb(s.base, 1), GNAMES[st.g].toLowerCase());
      metric(mb, "This applicant", gb(s.score, 1), s.score >= CUT ? "approved" : "declined");
      metric(mb, "Bars add up to", pts(sum), "score minus group average");
      chart.innerHTML = ""; waterfall(chart, x, s, GNAMES[st.g].toLowerCase());
      var top = F.slice().sort(function (a, b) { return s.phi[a] - s.phi[b]; })[0];
      say.textContent = "Compared with " + GNAMES[st.g].toLowerCase() + ", the biggest pull down is " + L(top).toLowerCase() + " (" + pts(s.phi[top]) + " points). The bars add up to " + pts(sum) + ", the gap from " + gb(s.base, 1) + " to " + gb(s.score, 1) + ".";
    }
    update();
    var lo = C.cases[0][0], mi = C.cases[2][0];
    var a1 = get(lo, "all"), a3 = get(lo, "typical"), m2 = get(mi, "approved");
    var down = F.slice().sort(function (a, b) { return a1.phi[a] - a1.phi[b]; })[0];
    function opts(v, alts) { return uniq([pts(v)].concat(alts.map(pts))).sort(); }
    questions(host, [
      ["Low income, high debt, compared with all applicants: which column pulls the score down most?", F.map(L), L(down)],
      ["Same applicant, same comparison: how many points do missed payments add?", opts(a1.phi.missed, [0, -a1.phi.missed, a1.phi.history]), pts(a1.phi.missed)],
      ["Same applicant, compared with one typical approved applicant: how many points do missed payments add now?", opts(a3.phi.missed, [a1.phi.missed, -a1.phi.missed, a3.phi.history]), pts(a3.phi.missed)],
      ["Three missed payments, compared with approved applicants: what do the six bars add up to?", opts(m2.score - m2.base, [m2.phi.missed, m2.score - get(mi, "all").base, -m2.base]), pts(m2.score - m2.base)]
    ]);
  }

  // ------------------------------------------------------------------ mode: pdp (session 4)
  function mountPdp(host) {
    var st = { f: "debt", v: "avg" }, cache = {};
    function get(f) { if (!cache[f]) cache[f] = pdp(GROUPS.all, f); return cache[f]; }
    var p = panel(host, "Partial dependence and the individual curves", "Take 200 applicants. Set every one of them to the same value of one column, score them all, and average. Do that along the whole range: the line is the partial dependence. Each thin line is one applicant.");
    p.appendChild(chipRow("Column", [["debt", "Debt ratio"], ["income", "Income"], ["loan", "Loan amount"]].map(function (o) { return { label: o[1], k: "f:" + o[0], v: o[0] }; }), st.f, function (v) { st.f = v; update(); }));
    p.appendChild(chipRow("Show", [{ label: "Average only", k: "v:avg", v: "avg" }, { label: "Average and 40 applicants", k: "v:ice", v: "ice" }, { label: "Split by income under 45k", k: "v:split", v: "split" }], st.v, function (v) { st.v = v; update(); }));
    var mb = el("div", "xai-metrics"); p.appendChild(mb);
    var chart = el("div", "xai-chart"); p.appendChild(chart);
    var say = live(p);
    function update() {
      var d = get(st.f), g = C.grid[st.f], W = widthOf(chart), H = W < 500 ? 240 : 280, m = { t: 12, r: 14, b: 40, l: 44 };
      function X(v) { return m.l + (W - m.l - m.r) * (v - g[0]) / (g[g.length - 1] - g[0]); }
      function Y(v) { return m.t + (H - m.t - m.b) * (1 - v / 100); }
      chart.innerHTML = "";
      var svg = sv("svg", { viewBox: "0 0 " + W + " " + H, "class": "xai-svg", role: "img", "aria-label": "Score against " + L(st.f).toLowerCase() + ", average of 200 applicants" });
      [0, 20, 40, 60, 80, 100].forEach(function (v) { sv("line", { x1: m.l, y1: Y(v), x2: W - m.r, y2: Y(v), stroke: "#E3E1F3" }, svg); txt(svg, m.l - 6, Y(v) + 4, String(v), "end", "xai-ts"); });
      sv("line", { x1: m.l, y1: Y(CUT), x2: W - m.r, y2: Y(CUT), stroke: AMBERINK, "stroke-width": 1.5, "stroke-dasharray": "4 3" }, svg);
      var step = Math.max(1, Math.round(g.length / (W < 500 ? 4 : 7)));
      g.forEach(function (v, i) { if (i % step === 0) txt(svg, X(v), H - 20, unitVal(st.f, v), "middle", "xai-ts"); });
      txt(svg, (m.l + W - m.r) / 2, H - 4, L(st.f) + " (" + C.units[st.f] + ")", "middle", "xai-t");
      function line(vals, color, w, dash) { sv("polyline", { points: g.map(function (v, i) { return X(v) + "," + Y(vals[i]); }).join(" "), fill: "none", stroke: color, "stroke-width": w, "stroke-dasharray": dash || "" }, svg); }
      if (st.v === "ice") for (var i = 0; i < C.nice; i++) line(d.curves[i], GROUPS.all[i].income < 45 ? AMBERINK : FAINT, 1);
      if (st.v === "split") { line(d.low, AMBERINK, 3); line(d.high, INDIGO, 3, "6 4"); }
      else line(d.mean, INDIGO, 3.5);
      chart.appendChild(svg);
      legend(chart, st.v === "split" ? [[AMBERINK, "income under 45k (" + d.nlow + " of 200)"], [INDIGO, "income 45k or more"]] :
        st.v === "ice" ? [[INDIGO, "average"], [AMBERINK, "one applicant, income under 45k"], [FAINT, "one applicant, 45k or more"]] : [[INDIGO, "average of 200 applicants"]]);
      mb.innerHTML = "";
      metric(mb, "Average at the left end", gb(d.mean[0], 1), "score at " + unitVal(st.f, g[0]));
      metric(mb, "Average at the right end", gb(d.mean[g.length - 1], 1), "score at " + unitVal(st.f, g[g.length - 1]));
      metric(mb, "Impossible points", pct(d.outside), "loan-to-income ratio no real applicant has");
      say.textContent = L(st.f) + ": the average goes from " + gb(d.mean[0], 1) + " to " + gb(d.mean[g.length - 1], 1) + ". " + pct(d.outside) + " of the points behind it are applicants who could not exist.";
    }
    update();
    var dd = get("debt"), i60 = C.grid.debt.indexOf(60), li = get("loan"), inc = get("income");
    var none = [["debt", "Debt ratio"], ["income", "Income"], ["loan", "Loan amount"]].filter(function (o) { return get(o[0]).outside === 0; }).map(function (o) { return o[1]; }).join(", ");
    questions(host, [
      ["On the debt ratio plot, which group's score falls further as debt rises?", ["Income under 45k", "Income 45k or more", "Both fall the same"], dd.low[dd.low.length - 1] < dd.high[dd.high.length - 1] ? "Income under 45k" : "Income 45k or more"],
      ["At a debt ratio of 60%, what is the average score for applicants with income under 45k?", uniq([gb(dd.low[i60], 1), gb(dd.high[i60], 1), gb(dd.mean[i60], 1), gb(CUT, 1)]).sort(), gb(dd.low[i60], 1)],
      ["On the loan amount plot, what share of the points are applicants who could not exist?", uniq([pct(li.outside), pct(inc.outside), pct(0), pct(1 - li.outside)]).sort(), pct(li.outside)],
      ["Which plot has no impossible points?", ["Debt ratio", "Income", "Loan amount"], none]
    ]);
  }

  // ------------------------------------------------------------------ mode: counterfactual (session 5)
  function mountCf(host) {
    var dec = C.cases.filter(function (c) { return scoreA(BYID[c[1]]) < CUT; });
    var st = { c: dec[0][0] }, cur = {};
    var p = panel(host, "Find what would change the decision", "Move the three things an applicant can change. The other three are fixed today: missed payments are in the past, and credit history and time at an address only grow with time. Approval needs 60.");
    p.appendChild(chipRow("Declined applicant", dec.map(function (c) { return { label: c[2] + " (" + c[1] + ")", k: "c:" + c[0], v: c[0] }; }), st.c, function (v) { st.c = v; reset(); }));
    var mb = el("div", "xai-metrics"); p.appendChild(mb);
    var box = el("div", "xai-sliders"); p.appendChild(box);
    var bar = el("div", "xai-row"); p.appendChild(bar);
    var rst = el("button", "xai-chip", "Reset"); rst.type = "button"; rst.setAttribute("data-k", "reset"); bar.appendChild(rst);
    var show = el("button", "xai-chip xai-go", "Show the smallest single changes"); show.type = "button"; show.setAttribute("data-k", "reveal"); bar.appendChild(show);
    var say = live(p);
    var list = el("div", "xai-cflist"); list.hidden = true; p.appendChild(list);
    var RANGE = { income: [15, 200], loan: [1, 90], debt: [0, 70] };
    function reset() { var x = caseRow(st.c); F.forEach(function (f) { cur[f] = x[f]; }); draw(); if (!list.hidden) fill(); }
    function draw() {
      box.innerHTML = "";
      F.forEach(function (f) {
        var r = el("div", "xai-srow");
        if (C.actionable[f]) {
          var id = "xai-s-" + f, lab = el("label", "", L(f)); lab.htmlFor = id; r.appendChild(lab);
          var s = el("input"); s.type = "range"; s.id = id; s.min = RANGE[f][0]; s.max = RANGE[f][1]; s.step = 1; s.value = cur[f]; s.setAttribute("data-k", "s:" + f);
          var out = el("span", "xai-sval", unitVal(f, cur[f]));
          s.addEventListener("input", function () { cur[f] = +s.value; out.textContent = unitVal(f, cur[f]); upd(); });
          r.appendChild(s); r.appendChild(out);
        } else {
          r.appendChild(el("span", "xai-sname", L(f))); r.appendChild(el("span", "xai-lock", "Fixed today")); r.appendChild(el("span", "xai-sval", unitVal(f, cur[f])));
        }
        box.appendChild(r);
      });
      upd();
    }
    function upd() {
      var x = caseRow(st.c), sc = scoreA(cur), ch = F.filter(function (f) { return cur[f] !== x[f]; });
      mb.innerHTML = "";
      metric(mb, "Score", gb(sc, 1), "needs 60");
      metric(mb, "Decision", sc >= CUT ? "Approve" : "Decline", ch.length ? ch.length + " column" + (ch.length > 1 ? "s" : "") + " changed" : "as applied");
      say.textContent = "Score " + gb(sc, 1) + ": " + (sc >= CUT ? "approved" : "declined") + (ch.length ? ", after changing " + ch.map(function (f) { return L(f).toLowerCase() + " to " + unitVal(f, cur[f]); }).join(" and ") + "." : ", as applied.");
    }
    function fill() {
      var x = caseRow(st.c); list.innerHTML = "";
      ["income", "loan", "debt"].forEach(function (f) {
        var v = singleCf(x, f), u = unboundedCf(x, f), d = el("div", "xai-arow " + (v !== null ? "is-pass" : "is-fail"));
        d.appendChild(el("span", "xai-apill", v !== null ? "Realistic" : "Too far"));
        d.appendChild(el("span", "xai-aname", L(f) + ": " + unitVal(f, x[f]) + (v !== null ? " to " + unitVal(f, v) : "")));
        d.appendChild(el("span", "xai-anote", v !== null ? "The smallest change in this column alone that reaches 60." :
          (u !== null ? "Only at " + unitVal(f, u) + ", outside the realistic limits (income up to 30% more, half the loan, debt down to " + C.bounds.debt[0] + "%)." : "No value of this column alone reaches 60.")));
        list.appendChild(d);
      });
    }
    rst.addEventListener("click", reset);
    show.addEventListener("click", function () { list.hidden = false; fill(); });
    reset();
    var lo = caseRow(dec[0][0]), bl = caseRow(dec[1][0]), mi = caseRow(dec[2][0]);
    var nreal = ["income", "loan", "debt"].filter(function (f) { return singleCf(mi, f) !== null; }).length;
    questions(host, [
      ["Low income, high debt: what is the smallest income alone that gets approval?", uniq([singleCf(lo, "income"), lo.income + 1, 50, 60].map(function (v) { return v + "k"; })).sort(), singleCf(lo, "income") + "k"],
      ["Large loan for the income: what is the largest loan alone that gets approval?", uniq([singleCf(bl, "loan"), bl.loan - 1, 20, 10].map(function (v) { return v + "k"; })).sort(), singleCf(bl, "loan") + "k"],
      ["Three missed payments: how many of the three columns can flip the decision alone, within realistic limits?", ["0", "1", "2", "3"], String(nreal)],
      ["Three missed payments: what debt ratio alone would flip it, ignoring the limits?", uniq([unboundedCf(mi, "debt"), C.bounds.debt[0], mi.debt - 5, 0].map(function (v) { return v + "%"; })).sort(), unboundedCf(mi, "debt") + "%"]
    ]);
  }

  // ------------------------------------------------------------------ mode: review (session 6)
  function mountReview(host) {
    var flags = [], ngap = C.claims.filter(function (c) { return c[2]; }).length, word = ["", "one", "two", "three", "four", "five", "six", "seven", "eight"][ngap];
    var p = panel(host, "Review the explanation vendor's pitch", "Twelve claims from a constructed vendor selling an explanation dashboard to Corbel. Flag every claim that should stop the purchase until it is answered. Some claims are fine.");
    var listBox = el("div", "xai-claims"); p.appendChild(listBox);
    C.claims.forEach(function (c) {
      var b = el("button", "xai-claim"); b.type = "button"; b.setAttribute("data-k", "flag:" + c[0]); b.setAttribute("aria-pressed", "false");
      b.appendChild(el("span", "xai-cid", c[0])); b.appendChild(el("span", "xai-ctext", c[1])); var tag = el("span", "xai-flagtag", "Flag"); b.appendChild(tag);
      b.addEventListener("click", function () {
        var on = flags.indexOf(c[0]) < 0;
        flags = on ? flags.concat([c[0]]) : flags.filter(function (f) { return f !== c[0]; });
        b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); tag.textContent = on ? "Flagged" : "Flag";
      });
      listBox.appendChild(b);
    });
    var go = el("button", "xai-chip xai-go", "Check my review"); go.type = "button"; go.setAttribute("data-k", "check"); p.appendChild(go);
    var res = live(p);
    var rev = el("div", "xai-plants"); rev.hidden = true; p.appendChild(rev);
    var show = el("button", "xai-chip", "Show all " + word + ", and the question to ask"); show.type = "button"; show.setAttribute("data-k", "reveal"); rev.appendChild(show);
    var list = el("div", "xai-plist"); list.hidden = true; rev.appendChild(list);
    go.addEventListener("click", function () {
      var sc = scoreClaims(flags);
      res.textContent = "Found " + sc.found.length + " of " + sc.total + "." + (sc.extra.length ? " Flagged but fine as written: " + sc.extra.join(", ") + "." : "") +
        (sc.found.length === sc.total ? " All " + word + "." : " Keep reading: for each claim, ask what test would show it is true.");
      rev.hidden = false; if (!list.hidden) fill();
    });
    show.addEventListener("click", function () { list.hidden = false; show.hidden = true; fill(); });
    function fill() {
      list.innerHTML = "";
      C.claims.filter(function (c) { return c[2]; }).forEach(function (c) {
        var ok = flags.indexOf(c[0]) >= 0, d = el("div", "xai-arow " + (ok ? "is-pass" : "is-fail"));
        d.appendChild(el("span", "xai-apill", ok ? "Found" : "Missed"));
        d.appendChild(el("span", "xai-aname", c[0] + ". " + c[1]));
        d.appendChild(el("span", "xai-anote", c[3]));
        list.appendChild(d);
      });
    }
  }

  // ------------------------------------------------------------------ mount
  function mount() {
    var host = document.getElementById("xai-bench"); if (!host) return;
    var mode = host.getAttribute("data-mode") || "shap";
    if (mode === "importance") mountImportance(host);
    else if (mode === "pdp") mountPdp(host);
    else if (mode === "counterfactual") mountCf(host);
    else if (mode === "review") mountReview(host);
    else mountShap(host);
    host.appendChild(el("p", "xai-attr", "Corbel Credit, its applicants, its models and its vendor are constructed for teaching. Every number here is computed in your browser from the constructed applicants; a separate Python program gives the same results."));
  }
  var lastW = 0;
  function start() {
    var host = document.getElementById("xai-bench"); if (!host) return;
    lastW = host.getBoundingClientRect().width; mount();
    root.addEventListener("resize", function () {
      var w = host.getBoundingClientRect().width;
      if (Math.abs(w - lastW) > 60) { lastW = w; host.innerHTML = ""; mount(); }
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})(typeof window !== "undefined" ? window : globalThis);

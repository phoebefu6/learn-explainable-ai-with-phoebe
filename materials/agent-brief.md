# Agent brief - every session page of learn-explainable-ai-with-phoebe

Internal. Never link from a page. REPO = ~/Documents/Claude_Work/github_repo/learn-explainable-ai-with-phoebe

You write CONTENT ONLY, as Python: one file per session, `REPO/materials/src/<code>.py`, defining `PAGE`.
`pagelib.py` adds all boilerplate. If your target file exists, do not overwrite it: report and stop.
Touch no other file. Never commit or push.

Build with: `cd REPO && python3 materials/build.py <code>`. It refuses to write a page that breaks a rule and says why.
Fix and rerun until it prints "wrote". Then LOOK at your figures:
`cd ~/Documents/claude_work/course-estate-audit && node shot-page.js learn-explainable-ai-with-phoebe/courses/<file>.html /private/tmp/claude-504/xaip-<code>`
and Read `/private/tmp/claude-504/xaip-<code>-figs.png`. Fix overlaps, arrows crossing words, empty-looking or lopsided layouts.

## Read first
1. `REPO/materials/src/a1.py` and `a3.py`: copy the PAGE shape, depth and voice exactly. Match their length.
2. `REPO/materials/pagelib.py`: figure functions (box, label, arrow, path, line, dot, bar, net, person, screen, phone, doc, bell,
   dial, socket, door, brick, stack, cells, speech, fig, table, code). `cells(...)` draws a grid (a schedule, a table of visits).
   Do not use `code()` on this course: there is no code. Read the docstrings for sizes.
3. `REPO/materials/official-course-map.md`: all case numbers (sections 3 to 8), the seams (section 2), sources and the
   contested list (section 9). Quotes ONLY from `REPO/materials/sources-raw.md`, word for word, with the year. Keep quotes short.
4. `REPO/assets/model-live.js` for your session's exercise mode (open a built page to try it; button labels must match),
   and `REPO/materials/corbel.py`, which defines every constructed applicant, both models, the comparison groups and the vendor claims.

## Content rules
- Use ONLY numbers from the map. New small constructed details are fine when clearly part of the Corbel story and
  consistent with it; say "constructed" at first use on the page (in `intro`) and in each Corbel story. If you need a
  number the map does not have, compute it with `materials/corbel.py` (import it) and list it
  in your reply so it can be added to the map; never estimate. Never
  invent a statistic, study, survey or real-company fact. Quote sources only with the map's words, in double quotes.
  Where the map says contested or an opinion, show both sides.
- Three parts. Each: covers, h2, mins 5, lede, fig, 2 to 3 cards (about 2 live and 1 self-study), story. At least one story
  per page uses a verified source from section 4 that fits; the others may be constructed Corbel stories.
- The build-along (`demo`) is 22 minutes, four timed steps, hands-on with a model the learner knows at work, or the starter; filled
  Corbel example in the prompt boxes; one `bad` example. The output is the document in the title.
- Quiz: 3 questions testing judgement, not memory; 4 plausible options of similar length; vary `a` (0-based); `why` teaches.
- Where a sibling course owns a subject, link it once with its absolute URL and do not reteach it. Link other sessions by
  file name from `pagelib.S` only where useful.
- Every session should build on the previous one's document and hand over to the next (`next`).

## Voice (strict)
Plain, warm English for an analyst, data scientist, risk or compliance reviewer, or product owner who may never have computed a Shapley value and whose first language may not be English. Short sentences, common words. One idea per
sentence. Explain any term in the same sentence. Use the same word for the same thing. Say "the credit risk lead", "the data scientist", "the compliance officer", "the complaints team", "the applicant", "the vendor",
"the model validator"; never name people; use they.
Avoid: leverage, robust, seamless, unlock value, landscape, synergy, stakeholders (say who), "it's not X, it's Y" patterns,
catchy fragments, rhetorical questions in series, lists of three for rhythm, idioms.
Never: em dash or en dash (hyphen only), "this course", draw, bet, cross marks, multiplication sign (write "times" or "by"),
any real employer or client of the author, salary or career promises, "built with".

## Figures (four per page: a, b, c in parts, d in the build-along; id = code + letter, e.g. "a4a")
- Draw the MECHANISM, and at least two figures per page must be led by drawn objects (an applicant drawn as a person with their six columns as cards, a score drawn as a gauge with the line at 60, a column being shuffled drawn as cards changing places, two people side by side for a comparison group, a letter for an adverse action notice, sliders for a counterfactual, a lens over a model), arranged so the picture
  explains the point before the words do. Real charts where there are numbers. Do not make four rows of boxes.
- Vary the composition inside the page: e.g. one scene, one chart, one map or table, one flow.
- Canvas 880 wide, margins 30. Drawn objects carry no text: put a `label` beside or below. Nothing may overlap; no line or
  arrow may cross text. Arrows start and end 4px away from shapes. Minimum 12px between neighbouring objects.
- Pale amber (fill="mint") marks the ONE thing the figure is about. Red only for a wrong way or a failure. `fill="pri"` gives white text.
- Text fit is enforced: the builder raises when words do not fit. Shorten words before growing boxes.
- `aria` describes the data and the point. `caption` states the takeaway in lower case.

Return only: each file path with one line of coverage, plus any contradiction you found in the map. No code in the reply.

## Extra rules here
- Corbel Credit, its applicants, its two models and its vendor are constructed. The papers, regulations and quotes in
  sources-raw.md are real and were read 19 December 2026. Say so once on each page.
- Nothing on a page is legal advice: say so once on pages that discuss law (a1, a5, a6). Never tell a reader what the law
  requires of them; quote what the text says.
- Explain each term at first use in plain words: explanation (an answer to "why did the model give this output?"),
  global (about the model as a whole) and local (about one decision), feature or column, importance by shuffling
  (accuracy lost when one column is shuffled), Shapley value (one column's share of the gap between a comparison group's
  average score and this score), comparison group or baseline, partial dependence (the average score as one column is
  set to each value for everyone), individual curve (the same for one applicant), counterfactual (the smallest change that
  flips the decision), recourse (a change the person can actually make), faithfulness (whether an explanation matches what
  drove the output), proxy (a column that carries the same signal as another).
- Exercise modes: importance (a2), shap (a3), pdp (a4), counterfactual (a5), review (a6). `widget='    <div id="xai-bench" data-mode="MODE"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n'`
  and `scripts=SCRIPTS` with SCRIPTS exactly as in a3.py (two script tags). a1 has no widget.
- Link the starter once in the build-along: `<a href="https://github.com/phoebefu6/learn-explainable-ai-with-phoebe/tree/main/starter">the starter</a>`
  and name the file (corbel-applicants.csv, adverse-action-notice-template.md, explanation-review-template.md). There is always a way on paper.
- Never give away an exercise answer before the learner has tried: the map lists each mode's answers; none may appear in
  page text outside the "after you have tried" prompt boxes. Grep your built page for each one.
- Contested items (map section 9): show both sides, say who said what and when, never settle them.
- Real papers are told only with the numbers and words in sources-raw.md, with the year.
- Do not reteach what a sibling owns (map section 2): link it once.
- Percentages as "6%". Write "times" or "x", never the multiplication sign. Scores as "53.0", Shapley values as "+6.0 points".
- "Session" wording: "session 3", never "module" or "track". Quote marks inside a Python string that is not triple-quoted: escape them.

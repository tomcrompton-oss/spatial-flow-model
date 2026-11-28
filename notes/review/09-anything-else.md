# Area 9: Anything else

Terminology, links and build, layout, honesty, and scientific risk.

## Top findings (most severe first)

1. **Major, honesty.** The headline Part 4 result ("a circular binary's orbit is general relativity's exactly") is
   computed in general relativity's own harmonic first post-Newtonian metric; that the model's form gives the same is
   "argued, not computed". Three summary sentences drop the label (H1).
2. **Major, honesty.** "Off circles" does not say that the eccentric flow is built at Newton's order only, that its
   near-body form is launched symmetric about the body's velocity (so the 10⁻⁸ check is close to circular), or that
   7–25% of the plane is covered only by folded (many-valued) paths, including 7–9% on circles (H2).
3. **Major, honesty.** "Exact Kerr" is claimed for spin where the model is Kerr to first order in the spin, and only
   for the part of the turning odd in the spin. One sentence says "step 4.2's equatorial orbits are exact Kerr's" (H3).
4. **Major, honesty.** Pages say curved space was added "without changing anything else: the same flow" and that the
   result is "exactly the potential flow". The derivation on the same page, and the code (`slower=True`), slow the
   flow by √(1 − Φ/c²); without that the metric lacks general relativity's Φ² term (H4).
5. **Major, honesty.** The Hulse–Taylor "0.999991 of GR's" compares with the leading-order (Peters) rate, with the
   Burke–Thorne potential taken from general relativity. The page's own "What is left" says general relativity's
   next-order rate differs by more than the six digits quoted (H5).
6. **Major, terminology.** The potential's sign and the flow potential's symbol change between pages: Φ is negative
   in Part 1 and The Two Body Problem, positive in Parts 2–3, negative again in Part 5, and `U` in the Conclusion;
   the flow's potential is `S` (u = −∇S), then `φ` (u = ∇φ) (T1).
7. **Major, layout.** On a phone the step-by-step table is 2,650 px tall and scrolls sideways, the Prior Work table
   is 3,040 px tall, two display equations on Deriving Curved Space are 660 and 820 px wide in a 375 px screen, and a
   player's legend covers the top half of its plot (L1–L4).
8. **Minor, links.** The build has no warnings other than the 75 expected viewer ones; every link, anchor, image and
   player run resolves. Part 5 has a stale "[to be written up]" link, and its code line omits the two studies that
   made two of its three players (B2, B3).

**Not got to:** I did not read `part1/black-holes.md`, `part1/white-holes.md`, `part2/hollow-sphere.md`,
`appendix-a/index.md`, `simulator.md`, `viewers.md`, `formats.md` or `appendix-c/references.md` line by line (only
searched them for terms and claim words). Layout was measured on four pages at 375 × 812, not all. No study was rerun.

## What was checked, and how

| Check | How |
| --- | --- |
| Build | Ran `.claude/venv/bin/mkdocs build -d notes/review/scratch/area9/site`. Log: `notes/review/scratch/area9/build.log` |
| Links, anchors, images | Script over the built HTML of all 56 pages: `notes/review/scratch/area9/linkcheck.py` |
| Player runs | Script over every `*.full.json` and the files it names: `notes/review/scratch/area9/runcheck.py` |
| "The code" lines | Script: `notes/review/scratch/area9/codecheck.py`, then by hand against the studies that write each run |
| Layout | Read the theme CSS and embed markup; served the scratch build locally and measured four pages at 375 × 812 in the browser pane |
| Terminology | Counted variants across pages with grep; read Parts 1–6 (bar the pages listed above), the Conclusion sub-pages, Appendix B and Prior Work |
| Honesty, risk | By reading the pages, plus the docstrings of `studies/binary_regularized.py`, `studies/eccentric_flow.py`, `engine/metric.py` and the log `logs/modelChecks/eccentricFlow_2026-11-22_18-09-32/summary.log`. Nothing rerun |

---

## 1. Links and build

### B1. Build result (no finding)

- 75 warnings, all the expected kind: a link to `viewer/index.html?...` "not found among documentation files".
  By page: appendix-a/results.md 36, part2/seams.md 7, part1/black-holes.md 3, part5.md 3, and 1–2 on 19 other pages.
- No other warning, and no error.
- All internal links, anchors (`#clock-3-held-still-on-the-surface`, `#the-procedure`,
  `#why-this-is-newtons-gravity`, `#movement-through-regions-of-space`, `#without-the-rule`) and all 52 images resolve.
- 42 players on the pages. Every one points at a `*.full.json` that exists, and all 389 result files those name exist.
- The only failures the link script reports are in the theme's `404.html`, which uses absolute `/spatial-flow-model/`
  paths; those are right on the published site.

### B2. Stale placeholder link in Part 5 (minor)

- **Where:** `docs/part5.md:51-52`.
- **What:** "(Einstein's constraint sets its shape round the bodies; [to be written up](part2/curved-space.md))".
- **Why it matters:** Curved Space is written. The link text tells the reader the page doesn't exist, and it is the
  only link on the site whose text is a note to the author.
- **Fix:** "(Einstein's constraint sets its shape round the bodies: [Curved Space](part2/curved-space.md))".

### B3. "The code" lines that miss the study behind a player (minor)

Every study named on a "The code" line exists. These players come from studies the page doesn't name:

| Page | Player | Made by | The page's code line names |
| --- | --- | --- | --- |
| `docs/part5.md:189` | `gravWave/gravWave` (line 32) | `studies/grav_wave.py` | not named |
| `docs/part5.md:189` | `binaryOutgoing/binaryOutgoing` (line 169) | `studies/binary_outgoing.py` | not named |
| `docs/part2/curved-space.md:139` | `multiBodyPN/multiBody_lunar` (line 19) | `studies/multi_body_pn.py` | not named |
| `docs/part1/tests/bending.md:64` | `part1/part1_bending` (line 57) | `studies/part1_examples.py` | only `four_tests.py` |
| `docs/part1/tests/shapiro.md:86` | `part1/part1_radar` (line 77) | `studies/part1_examples.py` | only `four_tests.py` |
| `docs/part1/mechanics/newtonian.md` | two players | `studies/newtonian_flow.py` | no code line (named in the last paragraph, line 147) |
| `docs/part1/mechanics/special-relativistic.md` | one player | `studies/special_flow.py` | no code line |

- **Why it matters:** the brief treats the code line as the map from page to code; a reader can't reproduce these players from it.
- **Fix:** add the study to each line; give the two mechanics pages a code line.
- Part 5's line also writes its studies without the `studies/` prefix that every other page uses.

### B4. `part2/deriving-curved-space.md` has no code line (minor)

- **Where:** end of `docs/part2/deriving-curved-space.md` (line 90).
- **What:** the page ends with a citation only. `conclusion/from-outside.md:56` quotes `studies/constraints.py` for
  the "13% typically and up to 82%" and "10⁻¹⁰" figures that back this page's claim.
- **Fix:** add "*The code: studies/constraints.py (the Hamiltonian constraint, flat and curved); engine/metric.py.*"
  if that study is the check; otherwise say there is none.

### B5. Appendix A's tables are behind the pages (minor)

- **`docs/appendix-a/results.md`** lists no row for 12 runs that are on pages: the seven Seams players
  (`seams/placement`, `crossing`, `orbit`, `orbitEnergy`, `without`, `moving`, `observers`),
  `frameDragging/frameDragging`, `curlRegions/part1_regions`, `part1/part1_bending` and `part1/part1_radar`.
- **`docs/appendix-a/results.md:76`** puts "Part 1's examples: an apple, an orbit, bending, radar, regions" under
  "not in the current pages", but the bending and radar runs are on the Bending and Shapiro pages.
- **`docs/appendix-a/models.md:117-134`** ("Which study runs which") has no row for Seams, Spinning Bodies
  (`frame_dragging.py`), Each Body in the Others' Flow's `lapse_moon.py`, or Appendix B; its Part 5 row
  (`grav_wave.py`, `grav_wave_across.py`, `binary_waves.py`, `binary_outgoing.py`) disagrees with Part 5's own code
  line (`binary_waves.py`, `grav_wave_curved.py`, `wave_source.py`, `flow_reaction.py`, `binary_inspiral.py`).
- **Fix:** add the rows; make the two Part 5 lists the same.

### B6. Published files nothing points at (minor)

- `docs/runs/multiBodyRules/multiBody_drops_squares.full.json` and `multiBody_drops_vectors.full.json`
- `docs/runs/part1/part1_apple.full.json`
- `docs/runs/part1/part1_regions.full.json` (byte-identical to `docs/runs/curlRegions/part1_regions.full.json`)
- `docs/runs/gravWaveAcross/background_2026-11-13_08-37-25.csv`, `docs/runs/lunarOrbit/residual_alone.csv`,
  `residual_sun.csv`
- The folder name `curlRegions` appears in no study, so that run can't be remade from a docstring.
- **Fix:** remove or list them. Low priority.

### B7. Page weight (minor)

- The Seams page makes 196 requests for its seven players (each csv and log is fetched separately).
- Data per page: Part 5 8.1 MB, Potential Flow 6.1 MB, Curving the Turning Flow 4.2 MB, Seams 3.2 MB.
- `loading="lazy"` is on every iframe, which helps. On a phone connection the Potential Flow player (5.8 MB in 12
  files) will be slow; while loading the player shows "Open a run folder, drop one here, or add ?run=…", which reads
  as broken.
- **Fix:** show "Loading…" in player mode until the run arrives (`web/viewer.js` / `web/index.html`, the `#empty`
  text); thin the three largest runs.

---

## 2. Layout

Material's own CSS already wraps tables in a scrolling box, lets display equations scroll (`div.arithmatex
{overflow:auto}`) and caps iframes at 100% width. The site adds no stylesheet. Measured at 375 × 812:

### L1. The step-by-step table on a phone (major)

- **Where:** `docs/conclusion/step-by-step.md:7-26`.
- **What:** five columns, cells up to 340 characters. On a phone it is 532 px wide (scrolls sideways) and 2,657 px
  tall, over three screens, with "Where it comes from" and "New tests passed" off screen.
- **Why it matters:** this is the page a new reader is sent to for the whole model.
- **Fix:** drop the table to three columns (No., Model, Feature added) and move "Where it comes from" and "New tests
  passed" into the numbered paragraphs below, which already repeat most of them.

### L2. Other tables that read badly on a phone (minor to major)

| Where | Columns, longest row | On a phone |
| --- | --- | --- |
| `docs/appendix-c/prior-work.md:10` | 3, 795 characters | 3,041 px tall; each row is a screen of text in three narrow columns |
| `docs/conclusion/from-outside.md:69` | 3, 320 characters | same pattern, 14 rows |
| `docs/appendix-a/models.md:17,35,60,87,106` | 4, up to 310 characters, with code | code cells force sideways scrolling |
| `docs/part3/conclusion.md:30`, `docs/part4/conclusion.md:30`, `docs/part2/conclusion.md:31` | 5–6 | scorecards scroll sideways; the passing column is the last one, off screen |
| `docs/part1/white-holes.md:118`, `docs/part2/hollow-sphere.md:123`, `docs/part1/tests/shapiro.md:24` | 6 | scroll sideways |

- **Fix:** turn Prior Work's and From Outside's tables into a short list per piece (bold heading, "Published", "How
  new"). For scorecards, put the surviving model in the first column after the test.

### L3. Long display equations (minor)

- **Where:** `docs/part2/deriving-curved-space.md:35-38` (657 px) and `:49-53` (817 px); the page itself overflows
  by 4 px.
- **What:** they scroll inside their box, but nothing shows there is more to the right, and the Φ definition at the
  end of line 37 is off screen.
- **Fix:** break each at the `+` signs with `\begin{aligned}`, and move "Φ = Σ GM_k/d_k" into the sentence below.
- Also wide, not measured: `docs/part5.md:23-24`, `:43`; `docs/part1/tests/redshift.md:25`.

### L4. Players on a phone (major for the legend, minor for height)

- **Where:** all 42 iframes. Fixed heights: 400 (1), 440 (4), 460 (4), 480 (14), 520 (10), 560 (8), 600 (2).
- **Height:** at 375 × 812 a 560 px player takes 69% of the screen. It scrolls with the page
  (`body.player canvas {touch-action: auto}`), so it is usable.
- **Legend:** on Seams' "Light crossing the seam" player (`docs/part2/seams.md:112`) the open legend, eight entries
  with long names, covers the top 45% of the plot, and the flow key covers part of the bottom. The paths the caption
  describes are partly hidden until the reader finds the small collapse arrow.
- **Fix:** in player mode under about 560 px wide, start with the path legend collapsed (`web/viewer.js`), or shorten
  the series names in the seam runs ("across, 30,000 km (model)").
- **Too small on a desktop:** `seams/orbitEnergy` at 400 px (`docs/part2/seams.md:146`) and the four 440 px players
  (`docs/part2/curved-space.md:19,71`, `docs/part2/potential-flow.md:97`, one more) are line plots, where 440 is
  enough. I found none that is too small for its content on a desktop. Confidence: medium, from the markup, not from
  viewing each.

---

## 3. Terminology

### T1. The potential's sign and the flow potential's symbol (major)

| Where | Newton's potential | Flow's potential | Rule as written |
| --- | --- | --- | --- |
| `docs/part1/mechanics/index.md:70` | Φ negative | none | ½u² = GM/r = −Φ |
| `docs/part2/two-body-problem.md:20,24` | Φ = −GM/r₁ − GM/r₂ | none | ½u² = −Φ |
| `docs/part2/potential-flow.md:25`, `multiple-bodies.md:7` | not named | S, u = −∇S | \|∇S\|² = Σ 2GM/r |
| `docs/part2/deriving-curved-space.md:37,60` | Φ = Σ GM_k/d_k, positive | S | \|∇S\|² = 2Φ |
| `docs/part3/one-potential.md:60-64` | Φ positive | φ, "u is its slope" (sign not given) | ∂φ/∂t + u²/2 = Φ + J |
| `docs/part5.md:115` | Φ negative | φ, u = ∇φ | ∂φ/∂t + ½\|u\|² = −Φ |
| `docs/conclusion/from-outside.md:38,48` | U, positive | φ, u = ∇φ, φ = −2√(2GMr) | ∂ₜφ + \|u\|²/2 = U |
| `docs/part2/seams.md:255` | | S = 2√(2GMr) | u = −∇S |

- **Why it matters:** a reader who carries Φ from The Two Body Problem into Deriving Curved Space gets the wrong sign
  in every term; Bernoulli's equation appears with +Φ, −Φ and U.
- **Fix:** pick one. Simplest: Φ positive everywhere ("the potential's depth, Φ = Σ GM/d"), and one flow potential,
  φ with u = ∇φ, saying once on Potential Flow that S = −φ if S is kept for bodies at rest. Change
  `two-body-problem.md:20,24`, `mechanics/index.md:70` and `part5.md:115`.

### T2. Symbols used for two things (minor, except η)

| Symbol | Meanings | Where |
| --- | --- | --- |
| η | mass ratio m₁m₂/M² and Nordtvedt's η, on one page | `docs/part4/moving-with-its-own-space.md:47` and `:111` (major: same page) |
| k | fraction of de Sitter's rate; index over bodies; Peters' rate × (1 + kx) | `part3/one-potential.md:18`; `deriving-curved-space.md:37`; `part5.md:148` |
| J | Jacobi's constant; angular momentum | `part3/carrying-the-flow.md:52`; `part4/spinning-bodies.md:15` |
| N | lapse; coordinate along a wave | `part2/deriving-curved-space.md:20`; `part5.md:43` |
| M | mass; coordinate across a wave; unit GM/c² | `part5.md:43`; `part4/spinning-bodies.md:38` |
| a | spin; separation; strain measure; acceleration | `part4/spinning-bodies.md`; `moving-with-its-own-space.md:40`; `part5.md:56`; `part6/index.md:96` |
| γ | metric of space; Lorentz factor; PPN γ | `part2/curved-space.md:40`; `appendix-b/step-and-geodesic.md:27`; `appendix-b/clocks.md:25` |
| t, T | Part 1: t is the flow's time. Part 2: T is the flow's time and t is general relativity's | `part1/mechanics/four-clocks.md:18`; `part2/deriving-curved-space.md:46`; then t again in `part5.md:23` |
| D | separation; distance to the binary; covariant derivative; the Moon's angle | `part2/seams.md:277`; `part5.md:99`; `part5.md:75`; an image on `part2/curved-space.md:13` |
| r₁, r₂ / d_k / d_i | distance to a body | `two-body-problem.md:23`; `deriving-curved-space.md:37`; `step-by-step.md:55` |
| x | undefined in Part 5 ("x = 0.001–0.01", "(1 − 2.9x)") | `part5.md:148,179` |

- **Fix:** rename the mass ratio ν (the usual symbol) on Moving With Its Own Space; call the wave's coordinates ξ, ζ
  or "along" and "across"; define x in Part 5 (x = GM/c²a); say on Deriving Curved Space that Part 1's t is this
  page's T.

### T3. Names for the same thing (minor)

| Thing | Variants | Where |
| --- | --- | --- |
| The model | "Spatial Flow Model" (site name), "Spatial Flow model" (`seams.md:10`, once), "spatial flow" (`tests/index.md:7`, `shapiro.md:62`, `white-holes.md`), "the flow model" (30 uses), "Special flow" (`bending.md:18-33`), "the flowing-space picture" | Say once that "the flow model" is the Spatial Flow Model; "the flow model" also means the one-body model only (`models.md:21`) and the whole model elsewhere |
| The model's time | "the flow's time" (25 uses, Parts 1, 2, 6), "the model's time" (`moving-with-its-own-space.md:61`), "the time of observers falling freely with the flow" (Part 5, step-by-step), "free-fall time" (Prior Work), "Gullstrand–Painlevé time" (Shapiro), "the one potential's time" (`one-potential.md:123`) | Parts 3–5 never use "the flow's time", the term Parts 1–2 define |
| Speed of the flow | "escape velocity" and "v_e" (Hypothesis, Mechanics index), "gravitational velocity" and "u_g" (Mechanics index 57, Newtonian), "escape speed" (42 uses, everywhere else) | "gravitational velocity" is introduced as a name and dropped after two pages |
| The particle's velocities | v: "apparent velocity" (Newtonian), "as a distant observer sees it". w: "local velocity" (Newtonian, Special Relativistic, Shapiro), "velocity relative to that space", "velocity through space" (27 uses) | Use "velocity through space" throughout |
| No rotation in the flow | "swirl" (54), "curl" (17), "vorticity" (2); "twist" is a different thing (the river model's rotation) | `newtonian.md:65` uses "curl" before "swirl" is introduced; Spinning Bodies uses both in one paragraph (66-68). Say once that swirl is curl |
| Order | "the first order beyond Newton" (18), "first post-Newtonian" (30), "first order" alone (`clocks.md:33`) | Fine once tied together; `curved-space.md:54` does that |
| Tests | "four classic tests" (`part1/conclusion.md:15`, `two-body-problem.md:7`), "four classical tests" (`step-by-step.md`) | Pick one |
| Ranging | "lunar laser ranging" (26), "lunar ranging" (8) | Pick one |
| Orbit's turning | "precession" and "perihelion" (Part 1), "the orbit's turning", "its closest point moves on", "periastron" (Part 4) | Say on the first Part 4 page that this is Part 1's precession |
| Step 3.3's term | "each body's potential carried at its velocity", "the moving potentials", "the vector potential", "4U_j" | Name it once and keep it |
| Parts | Nav: "Dynamic Bodies (Fixed Paths)" and "Dynamic Bodies"; pages: "bodies on fixed paths", "bodies on given paths", "bodies moved by the flow", "bodies moving each other" | Make the nav titles match the step-by-step headings |
| Coordinates | "Gullstrand–Painlevé" (17), "Painlevé–Gullstrand" (3, Prior Work, in titles of cited papers) | Fine; say they are the same |
| General relativity | "GR" 34 times, nearly all in Part 5 and Appendix B; spelled out elsewhere | Part 5 reads as written at another time: "GR", bold claims, `EIH`, "TT" |
| Dashes | spaced em dash " — " on the Part 1 mechanics and tests pages (33); spaced en dash " – " elsewhere (23) | Pick one |

---

## 4. Honesty

What the site does well, so it isn't lost: the Hypothesis says "a way of describing general relativity, not a
replacement" (`part1/hypothesis.md:45`); the Seams note says "not every feature of it is a physical thing"
(`part2/seams.md:15`); From Outside says "none of this derives general relativity from the flow without general
relativity's content" (`:91`); Prior Work says "Physics: nothing: it is general relativity"; One Potential states its
de Sitter result is good to "a couple of per cent, not to the measurement's full precision" (`:101`). Failures are
shown with numbers on every scorecard. I found no sentence predicting anything different from general relativity,
and no æther.

### H1. The circular-binary result is general relativity's metric fed back to itself; "argued" is dropped in summaries (major)

- **Where:** `docs/part4/moving-with-its-own-space.md:52-63`; `docs/conclusion/step-by-step.md:21` ("a circular
  binary of any masses, exactly general relativity's") and `:89-90` ("a circular binary's orbit is general
  relativity's exactly"); `docs/part4/conclusion.md:21` ("the rule gives general relativity's orbit exactly") and
  `:32` ("✅ 1").
- **What:** the page itself says "What the first row computes is general relativity's first post-Newtonian
  spacetime, rearranged … That step is argued, not computed." `studies/binary_regularized.py`'s docstring confirms
  the sympy calculation is done in harmonic coordinates with general relativity's Lagrangian. So the −3 + η row is
  the textbook Einstein–Infeld–Hoffmann result re-derived, and that the model's own form (unit lapse, singular flow
  at the body) gives the same under Hadamard's averaging is an argument.
- **Why it matters:** the brief requires "argued" to be labelled wherever the claim appears. The step-by-step table
  and the Part 4 conclusion's text give it as a computed pass.
- **Fix:** step-by-step 4.1's last cell: "a circular binary of any masses: general relativity's, computed in its
  usual coordinates; the change to the model's time argued". Same wording at `:89-90` and `part4/conclusion.md:21`.
  Better: run the sympy calculation in the model's own metric (`FreeFallTurning`'s) and remove the argument.
- **Confidence:** high that the label is dropped; I did not rerun the study.

### H2. "Off circles" leaves out what the eccentric flow is (major)

- **Where:** `docs/part4/moving-with-its-own-space.md:82-103`; `docs/part4/conclusion.md:35` ("✅ to 3 × 10⁻⁸ of its
  speed"); `docs/conclusion/step-by-step.md:122-124`.
- **What the page says:** "the flow is built step by step in time, keeping Bernoulli's equation … each body moves
  with its own space on any orbit. A body moving that way is a body moving by general relativity's two-body
  equations".
- **What `studies/eccentric_flow.py` says:**
  - the flow is "at Newton's order" (docstring line 2), with no first post-Newtonian corrections;
  - near each body the flow is launched "equally every way" about the body's velocity, so its average round the
    body equalling the body's velocity is largely how it was built;
  - the log `logs/modelChecks/eccentricFlow_2026-11-22_18-09-32/summary.log` gives "won by folded paths" 0.067–0.247
    of the grid (0.067 and 0.092 even at e = 0), that is, places where the flow is not one-valued.
- **Why it matters:** the step from "averaged flow equals the body's velocity at Newton's order" to "moves by
  general relativity's two-body equations" is the whole of the eccentric, centre-of-mass and Nordtvedt claims, and
  the reader isn't told the check is Newtonian and partly built in. The folds appear on the site only in one line of
  Prior Work (`appendix-c/prior-work.md:20`). One Potential says "No flow stops, and the Sun's paths reach
  everywhere" (`part3/one-potential.md:78`) with no mention of folds.
- **Fix:** add to "Off circles": "This flow is built at Newton's order, and launched from each body evenly in every
  direction, so the check shows the construction is consistent, not that the bodies follow general relativity's
  equations. Away from the bodies, 7–25% of the plane is reached only by paths that have crossed (folds), where the
  flow isn't single-valued." Change the scorecard's "✅" for that row to "consistent (Newton's order)".
- **Confidence:** medium. From the docstring and an older log; I couldn't verify the current code gives the same
  fractions, and didn't rerun (two hours).

### H3. "Exact Kerr" for a first-order-in-spin swirl (major)

- **Where:** `docs/conclusion/step-by-step.md:126` ("step 4.2's equatorial orbits are exact Kerr's"), `:22` ("as
  exact Kerr's (equatorial)"); `docs/part4/spinning-bodies.md:61` ("reach exact Kerr's frame dragging");
  `docs/part4/conclusion.md:25`; `docs/conclusion/from-outside.md:82`.
- **What:** the model's swirl 2G J × r/c²r³ is linear in the spin. The test compares only "half the difference"
  between orbits with and against the spin, the part odd in the spin, and gets 0.9997 at spin 0.5. The part even in
  the spin (Kerr's quadrupole, at spin²) isn't in the model and isn't tested.
- **Why it matters:** "equatorial orbits are exact Kerr's" is false as written; the result is "Kerr to first order
  in the spin, for the part of the turning odd in the spin".
- **Fix:** `step-by-step.md:126`: "step 4.2's equatorial orbits match exact Kerr's frame dragging to first order in
  the spin". `spinning-bodies.md:61`: "reach Kerr's frame dragging, to first order in the spin". Add one line to the
  page: "The swirl is first order in the spin; at spin 0.5 the 0.9997 is the next order showing."
- **Confidence:** high on the wording; medium on the reason for 0.9997 (not checked by a run).
- Related, minor: Part 1's twist "matches exact Kerr" at "2 in 10⁴ (orbits)" (`part1/rotating-black-holes.md:55-62`,
  `step-by-step.md:12`) without saying whether 2 × 10⁻⁴ is the step's error. Every other Part 1 test shows the
  error falling with the step. I couldn't verify this one.

### H4. "The same flow": curved space also slows the flow (major)

- **Where:** `docs/part2/conclusion.md:20` ("fixed that without changing anything else: the same flow");
  `docs/part2/curved-space.md:36` ("space still flows as the potential flow"); `docs/part2/deriving-curved-space.md:73-75`
  ("is exactly the potential flow … Nothing is chosen"); `docs/conclusion/step-by-step.md:16,60-66` (step 2.2 adds
  only the stretch); `:80` gives "the flow slowed slightly" to step 3.3.
- **What:** the derivation's own line 61-62 says "the Φ² term makes the flow very slightly slower:
  u² = 2Φ(1 − Φ/c²)", and `curved-space.md:55-56` says so in brackets. The code does it at step 2.2:
  `FlowSpacetime(..., slower=True)` is the default (`engine/metric.py:209,261`), described in the module notes as
  "g_tt's Phi^2 (slower; GR's beta)".
- **Why it matters:** without the slowing, the metric has no Φ²/c⁴ term in its time part, which is general
  relativity's β. None of Part 2's tests (light and held clocks) can see β, so "for bodies at rest, to the first
  order beyond Newton, it is general relativity" (`part2/conclusion.md:45-46`) rests on a change the summaries say
  wasn't made.
- **Fix:** `part2/conclusion.md:20`: "the same clocks, the flow slowed very slightly (by a quarter of u²/c²), and
  space stretched across the flow". `deriving-curved-space.md:73`: "is the potential flow, slowed slightly at the
  next order, with clocks …". Step-by-step 2.2: add "and the flow slowed by a quarter of u²/c²"; take "the flow
  slowed slightly" out of 3.3 or say it is the same slowing with the bodies moving. Say on Curved Space that no test
  on the page checks the slowing.
- **Confidence:** high on the code default; I did not check each Part 2 study's arguments beyond a grep for `slower`.

### H5. Hulse–Taylor: six digits against the leading-order formula (major)

- **Where:** `docs/part5.md:146` ("**0.999991 of GR's**"); `docs/conclusion/step-by-step.md:112-113`; `docs/part5.md:13`
  ("The answer to each is yes").
- **What:** the binary "moves by EIH plus the reaction", the reaction being the Burke–Thorne potential, both general
  relativity's own. The comparator is the quadrupole (Peters–Mathews) rate. The page's "What is left" says general
  relativity's own rate is Peters' × (1 − 2.9x) against this motion's (1 + 1.5x); for this pulsar x is a few 10⁻⁶,
  so the model and general relativity differ at about the 10⁻⁵ level the figure quotes.
- **Why it matters:** "0.999991 of GR's" reads as agreement with general relativity to a part in 10⁵. It is
  agreement of an integration of general relativity's leading-order equations with general relativity's
  leading-order formula. The reaction is put in, not derived (From Outside says so at `:83`; Part 5 and the
  step-by-step table don't).
- **Fix:** "0.999991 of the quadrupole formula's rate (Peters and Mathews); general relativity's next order changes
  both at this level". In step-by-step 5.1 add "the reaction's potential is taken from general relativity". Question
  3's answer on `part5.md:13`: "yes, once general relativity's reaction potential is put into the flow".
- **Confidence:** medium-high. I estimated x from the pulsar's orbit, not from the study.

### H6. Ticks for things not run (major)

- **Where:** `docs/part4/conclusion.md:33-34` ("✅ argued"); `docs/part4/moving-with-its-own-space.md:110-111`
  ("✅ stays put: general relativity's equations, argued", "✅ 0: … argued").
- **What:** a green tick beside "argued". The footnote explains, but a reader scanning the scorecard sees three
  passes where one calculation (circular, in harmonic coordinates) was done.
- **Fix:** use a different mark ("◻ argued, not run") in both tables.

### H7. One column, two models, on Part 3's scorecard (minor)

- **Where:** `docs/part3/one-potential.md:90-96`; `docs/part3/conclusion.md:30-37`.
- **What:** the "One potential" column's light rows use `FlowSpacetime(one, transverse='constraint')` without the
  corrections; its Moon rows use `FreeFallTurning(...)`, which `one-potential.md:123` describes as "general
  relativity in the one potential's time" (`appendix-a/models.md:65-66` lists them as two models). The text says
  "For light those corrections are too small to matter" (`:86`), but that isn't shown, and the Moon row is then
  general relativity's metric transformed, compared with general relativity's metric.
- **Fix:** footnote the scorecard: "Light: without the corrections. The Moon: with them, which makes the model
  general relativity's first post-Newtonian metric in this time, so this row checks the change of time and the
  simulator." Or run light with the corrections too.

### H8. "No path changes at all" when the seam moves (minor)

- **Where:** `docs/part2/seams.md:85` ("makes no difference to any path"), `:293` ("no path changes at all"), `:326`.
- **What:** the table above line 85 gives "19–132 m" to "9–81 m" from general relativity's path, different for each
  placement.
- **Fix:** "changes no path by more than the model's own error at this order (tens of metres in a million
  kilometres)".
- Same page, `:127-133`: the particle test is "19 km" against "8.7 km" for one that never crosses, with "kilometres
  of noise". That supports "no kink of the size the rule prevents", not agreement with general relativity; the "In
  brief" row (`:327`) quotes only light's "few parts in 10⁸". Say that the particle comparison is limited by its
  starting conditions.

### H9. Sentences that read as "space really flows" (minor)

The pages mostly keep to "a picture of general relativity". These sentences state the flow as physical fact or
motivation and aren't tempered nearby:

| Where | Words | Suggested change |
| --- | --- | --- |
| `docs/part1/hypothesis.md:3-9` | "does it become a *something*? … would the same space be there later, or would it have moved? Is space fungible?" | Keep as motivation, but add after line 9: "General relativity doesn't need space to be a thing that moves. What follows asks how far the picture goes." |
| `docs/part1/hypothesis.md:41` | "Space moves (flows) towards a gravitational body" | "Space is described as flowing …" or keep and rely on line 45, moved up to sit directly under the list |
| `docs/part1/mechanics/index.md:13-15` | "if space itself were accelerated, its occupants would not be aware of it. Objects have no inertia against the motion of the very space they sit in" | Add "in this picture" |
| `docs/part1/mechanics/index.md:30` | "The Hypothesis says *that* space flows" | "The Hypothesis pictures space as flowing" |
| `docs/part1/conclusion.md:8-9` | "took it literally: space itself flows inward … a clock holding still is really moving through its space" | "took it as a picture: … is moving through its space" |
| `docs/part1/conclusion.md:40` | "with one physical idea added" | "with one picture added" |
| `docs/part1/mechanics/newtonian.md:74-75` | "the equivalence principle … here it isn't assumed: it comes from the particle simply being carried by its space" | Postulate 2 assumes it ("move and accelerate with the space … without feeling any force"). "here it is postulate 2: the particle is carried by its space" |
| `docs/part1/mechanics/four-clocks.md:20`, `docs/part3/dynamic-models.md:24` | "There is no preferred frame of reference" | The flow's time is a preferred way of setting clocks (observers at rest far away). Add: "The flow's time is a choice of clocks, not a preferred frame: any other choice describes the same physics" |
| `docs/part5.md:123-124` | "**the energy the waves carry off leaves through space's own motion**, with no force on the bodies" | "in this picture" |

The Seams reader's note (`part2/seams.md:13-16`) is the clearest statement of the site's position. The Synopsis or
Preface should carry it, since a reader who stops after Part 1 has only the Hypothesis's one line.

### H10. Comparisons with measurements, for set-ups the measurement didn't make (minor)

- **Where:** `docs/part2/curved-space.md:24-26,77-86`; `docs/part2/conclusion.md:36`; `docs/part3/conclusion.md:34,37`.
- **What:** "27 times lunar laser ranging's uncertainty" compares a mirror "held at a fixed distance in these
  coordinates", with the Sun and Earth held still, with the measured (2.8 ± 4.1) mm. The page admits general
  relativity's own +9.6 mm "comes from the mirror being held", and the scorecard quotes "measured" beside it.
- **Fix:** head the scorecard column "difference from general relativity (measurement's precision for scale)".
- Area 5 should judge the test itself.

---

## 5. Scientific risk: what a referee would challenge first

### R1. Agreement by construction

- From step 3.3 on, the model is defined as general relativity's first post-Newtonian metric in another time: the
  corrections are "from general relativity in this time" (`step-by-step.md:80`), the Moon's model is
  `FreeFallTurning`, "general relativity in the one potential's time", the two-body motion is computed in harmonic
  coordinates (H1), and the radiation reaction is the Burke–Thorne potential put in (H5).
- A referee will say the passes in Parts 3–5 test a change of coordinates and a simulator, not a model, and will ask
  what is derived. The honest answer is on From Outside and Prior Work, not on the scorecards.
- The Synopsis should say it first: Parts 1–2 find the flow by tests; Parts 3–5 show general relativity can be
  written that way, and check the writing.

### R2. A unit-lapse, free-fall slicing is singular, and the post-Newtonian expansion is done across the singularities

- The flow's observers cross: seams for bodies at rest, folds for moving ones (H2), a flow that diverges as r^(−1/2)
  at each point mass, and a time T = t + S/c² whose slope jumps at the seam. Numerical relativity abandoned geodesic
  slicing for this reason (Prior Work cites it).
- A referee will ask:
  - whether an expansion "to first post-Newtonian order" is well-defined in coordinates where the flow (the shift)
    is of order v/c, not (v/c)³, and jumps at seams;
  - whether Hadamard's averaging gives the same motion in a time that is singular at the body (argued in a docstring:
    "half powers of r, or odd in the direction");
  - whether one potential exists at all for general motion (built only for circles in a turning frame, and at
    Newton's order with folds off circles);
  - what fixes the choices (the seam's constant, which observers, J = 0), given that the Seams page shows other
    choices give other flows.
- The Seams page answers part of this well for bodies at rest. Nothing answers it for moving bodies.

### R3. What the tests compare, and what was never run

- Most "passes" compare the model with general relativity's first post-Newtonian metric run through the same
  simulator, in set-ups chosen for the simulator (bodies held still, a mirror held at a coordinate distance, the
  Moon over 90 days fitted with a free start), then quote a real measurement's precision beside the difference
  (H10). Coordinate-dependent quantities (a range "term", a path's distance from "general relativity's path") are
  compared across two ways of setting clocks.
- Precision claims of different kinds sit side by side: "exactly" for sympy identities, "to 1.5 parts in 10⁸" for
  step error, "k = +0.01" with a resolution of 0.02, "0.999991" against a leading-order formula.
- Not run: an eccentric binary as an orbit, the centre of mass, the Nordtvedt effect, anything off the plane
  (LAGEOS, Gravity Probe B, a binary's inclination), spin in a binary, anything at second post-Newtonian order. The
  three "argued" results are the ones binary pulsars and lunar ranging test hardest.
- A referee will ask for the eccentric binary run in the model's own metric before accepting step 4.1.

---

## 6. What the unwritten pages will need (from this area)

- **Synopsis:** the Seams note's position on what is physical; R1's split between "found by tests" and "general
  relativity rewritten"; one name for the model and one for its time.
- **Preface:** the sign and symbol conventions (T1), if they aren't made uniform.
- **Conclusion:** the "argued" and "not run" list with the same labels as the scorecards (H1, H2, H6), and the
  Kerr wording (H3).

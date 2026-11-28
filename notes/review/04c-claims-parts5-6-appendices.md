# Area 4c: Every claim — Parts 5 and 6, the Conclusion sub-pages, Appendices A and B

Pages covered: `docs/part5.md`, `docs/part6/index.md`, `docs/conclusion/step-by-step.md`,
`docs/conclusion/from-outside.md`, `docs/appendix-a/` (all six pages), `docs/appendix-b/` (six pages, not `index.md`).
Every claim is in `notes/review/claims-c.csv` (245 rows). Only the claims that are not plainly supported, and a few
notable ones, have a full finding here. Scratch scripts and rerun outputs are in `notes/review/scratch/area4c/`.

## Top findings (most severe first)

1. **C1 (major).** The Hulse–Taylor result is general relativity checked against general relativity. The study
   integrates GR's EIH equations plus GR's Burke–Thorne reaction and compares with GR's Peters–Mathews formula. The flow
   model is not run. The pulsar's orbit is eccentric (e = 0.617), and Part 4 says the model's motion off circles is
   "argued, not run". Part 5 and the step-by-step page present it as a test the model passed.
2. **C2 (major).** "0.999991 of GR's" is a ratio to the Peters–Mathews formula evaluated with the simulated orbit's
   own period and eccentricity and the repo's constants (−2.40345 × 10⁻¹²). The published GR value, which the study's
   docstring cites, is −2.40263 × 10⁻¹²; the page's −2.40343 × 10⁻¹² is 1.00033 of that. The ratio is also not
   converged: at other step counts it comes out between 0.99996 and 1.00015, so it is 1.0000 ± 0.0001.
3. **C3 (major).** What Comes From Outside says "all of them but three" can be derived from the flow. Its own table
   says "Partly" for the radiation reaction; "space at rest far away" is used as an input four times and never listed;
   and most "Yes" rows are one-sentence arguments with no study. The engine builds every multi-body step from GR's
   post-Newtonian metric.
4. **C4 (major).** "Every flat flow passes Newton and fails at the next order" (from-outside.md:58) is contradicted
   by Part 2's scorecard: two of the three flat flows fail Newton's g.
5. **C5 (major).** "Exact Kerr's" for the spin test (step-by-step.md:22, 96, 126; from-outside.md:82) overstates a
   weak-field agreement of the part odd in the spin, to 3 parts in 10⁴, at 55–400 M.
6. **C8 (major).** The step-by-step table says curved space "comes from" Einstein's Hamiltonian constraint and the
   corrections from the momentum constraint and Raychaudhuri's equation. Parts 2 and 3 never mention a constraint:
   they take both from GR's first post-Newtonian metric, re-sliced. The 13% / 82% / 10⁻¹⁰ figures appear on no Part
   page.
7. **C10 (major, medium confidence).** `chi=1` in `FreeFallTurning` is a body index, not a switch. The correction
   that keeps "clocks slowed only by their speed" is applied only in the lighter body's region; elsewhere the lapse's
   post-Newtonian part is simply dropped. Models.md describes it wrongly, and "the model is GR's whole first
   post-Newtonian metric" is wider than what is coded.
8. **C16 (major).** Appendix B's clocks table mixes two versions of the code. Rerun today, the study gives
   precession 0.33 of GR's, not the page's 0.667, for a potential in the clocks alone, and 0.665, not 0.834, for
   half of one. The page's "two thirds as much: so they do" rests on the old numbers.
9. **C11, C13, C14 (minor to major).** Three more sets of numbers could not be reproduced or traced: the simulator
   page's "2 parts in 10¹⁰" (a rerun gives 1.1 × 10⁻⁸), One Time or Many's Jupiter table, and Two Checks' scores out
   of 10.

**Not reached, or not verified:**
- `studies/binary_inspiral.py` and `studies/flow_reaction.py` hit the 900-second limit on a loaded machine before
  finishing. The circular rows, the first eccentric row and the first inspiral row were reproduced; the pulsar line
  was checked with a separate bounded script (see C2).
- `studies/metric_checks.py`: its `river` and `pn` checks were rerun; `isotropic` did not finish inside the limit, so
  the simulator page's precession, bending and fall-time figures were checked against the logs of 19 November only.
  The `shares` check behind Appendix B's clocks table was rerun, and disagrees with the page (C16).
- `./run_regression.sh` was run once, on a machine loaded by the other reviewers: 34 tests, all pass, 137 s
  (131 s of CPU time). The pages' "about 20 seconds" needs a run on an idle machine to settle (C11).
- Appendix B's split-model studies (seven) were not rerun; their numbers were checked against logs of 17–19 November.
- Viewers and File Formats were read, with spot checks against `web/viewer.js` and `engine/backgrounds.py`, not
  audited.
- No player was replayed in a browser; run contents were checked from their csv and log files.
- References were checked from memory only (Area 7 owns them).

## How the claims were checked

| Check | By | Result |
| --- | --- | --- |
| `horizon_peeling.py` | rerun (18 s) | identical to the published summary |
| `ball_law.py`, `field_from_bodies.py`, `constraints.py`, `curl_flows.py` | rerun | every number on the pages reproduced |
| `wave_source.py` | rerun (71 s) | identical to the log of 24 November |
| `frame_dragging.py` | rerun (9 minutes) | all four rows and the no-spin lines reproduced |
| `metric_checks.py pn` | rerun | 1.76 mm against the page's "within 1 mm" (C11) |
| `binary_inspiral.py` | rerun, stopped at 900 s | circular table and e = 0.6 first row reproduced; pulsar not reached |
| `flow_reaction.py` | rerun, stopped at 900 s | pointwise and the 3700 km row reproduced |
| `metric_checks.py river` | rerun | **differs** from the page (C11) |
| `metric_checks.py shares` | rerun (12 minutes) | **two rows differ** from Appendix B's clocks table (C16) |
| `grav_wave_curved.py` | rerun (7 minutes) | identical to the log of 24 November |
| `./run_regression.sh` | run | 34 tests pass; 137 s, not "about 20 seconds" (C11) |
| Appendix A code snippets | run (`scratch/area4c/snippets.py`) | all run; 1.741″ and 386 s reproduced |
| Hulse–Taylor, Hawking, Unruh, chirp figures | own calculation (`scratch/area4c/own_calc.py`) | see C2 and the Part 6 note |
| everything else | read against logs under `logs/` and `docs/runs/` | |

## Findings

### C1. The Hulse–Taylor decay is not a test of the flow model (major)

- **Where:** `docs/part5.md:10–13`, `:139–146`; `docs/conclusion/step-by-step.md:24`, `:112`.
- **What is wrong:** "Does a binary moving by the model's own rules lose energy at GR's rate … The answer to each is
  yes"; "New tests passed: the Hulse–Taylor pulsar's orbital decay".
- **What the code does:** `studies/binary_inspiral.py` uses `engine/radiation.py`'s `EIHBinary`, whose `conservative`
  method is the standard first post-Newtonian relative acceleration in harmonic coordinates, plus the Burke–Thorne
  acceleration. Nothing of the flow is in the run: no potential, no curved space, no averaging over a sphere. The
  comparator is the Peters–Mathews formula. Both sides are general relativity.
- **Why it matters:** the test rests on two arguments, neither run for this system.
  - The model's two-body motion is EIH. Part 4 establishes that exactly for circular orbits and says off circles it
    is "argued, not run as orbits". PSR B1913+16 has e = 0.617.
  - "A body moving with its space feels −∇Φ_RR at itself, whatever the masses" (`part5.md:141`).
    `flow_reaction.py` runs this for a 1 solar-mass body in a 10 solar-mass body's flow only.
  The agreement to 9 parts in 10⁶ then shows that Burke–Thorne on a nearly Keplerian orbit reproduces
  Peters–Mathews, a textbook identity, with first post-Newtonian corrections of that size.
- **The fix:** say so. In Part 5: "The binary is run by GR's two-body equations (EIH), which Part 4 argues the
  model's bodies follow, plus the reaction: this checks the reaction against Peters and Mathews, not the model's
  motion." In the step-by-step table, mark 5.1's test "argued" as Part 4's scorecard does, or move it to "Not yet
  run". The flow_reaction table (a light body moved by the model's own step) is the test that is run, and should
  lead.

### C2. "0.999991 of GR's" and −2.40343 × 10⁻¹² (major)

- **Where:** `docs/part5.md:146`; `docs/conclusion/step-by-step.md:112`.
- **What the study computes:** the orbit is started for P = 27906.98 s and e = 0.6171340 with Newton's speed, and
  comes out with P = 27911.22 s and e = 0.6171704. "GR's" is Peters–Mathews with those values and the repo's
  constants: −2.40345 × 10⁻¹² (`logs/binaryInspiral/binaryInspiral_2026-11-24_20-35-16/checks.log`).
- **Own calculation** (`scratch/area4c/own_calc.py`):
  - Peters–Mathews with the pulsar's period and eccentricity, masses 1.438 and 1.390, and the IAU GM☉:
    −2.4021 × 10⁻¹². With the 2010 masses 1.4398 and 1.3886: −2.4026 × 10⁻¹².
  - Published GR prediction (Weisberg and Huang 2016): −2.40263 × 10⁻¹². The page's −2.40343 × 10⁻¹² is 1.00033 of
    it.
  - The gap has three sources: `engine/constants.py` has G × MS = 1.32752 × 10²⁰, 3.0 × 10⁻⁴ above GM☉ (worth
    +5 × 10⁻⁴ in the rate); the orbit's period is 1.5 × 10⁻⁴ long (−2.5 × 10⁻⁴); its eccentricity is 3.6 × 10⁻⁵ high
    (+3.2 × 10⁻⁴).
  - The observed figure, 0.9983 ± 0.0016 of GR, is quoted correctly.
- **Why it matters:** a reader takes "0.999991 of GR's" beside "observed: 0.9983 ± 0.0016 of GR" as the same "GR".
  They are not the same number. The study's docstring says the comparison is "against GR's (Peters-Mathews)
  -2.40263e-12"; the code does not use that value.
- **The fix:** quote the ratio as what it is: "0.999991 of Peters and Mathews' formula for the same orbit". Drop the
  absolute −2.40343 × 10⁻¹², or start the orbit so its period and eccentricity are the pulsar's and use GM☉. Correct
  the docstring.
- **The six figures are not real.** I reran the same calculation (`scratch/area4c/pulsar_check.py`, which calls
  the study's own `oneOrbit`) at other step counts. The ratio to Peters–Mathews for the orbit's own P and e:

  | Steps over 1.2 periods | Orbit's own period (s) | Ratio |
  | --- | --- | --- |
  | 20,000 | 27911.349 | 1.000145 |
  | 25,000 | 27911.193 | 0.999960 |
  | 50,000 | 27911.193 | 0.999961 |
  | 100,000 | 27911.245 | 1.000023 |
  | 200,000 (the study) | 27911.22 | 0.999991 |

  It does not converge: it scatters by about 5 × 10⁻⁵. The cause is that the orbit is cut at the sample nearest the
  next periastron, so the period is known only to a step (0.17 s at 200,000 steps), and nearly all the power is at
  periastron. The result is 1.0000 ± 0.0001, not 0.999991. Interpolating the periastron time would fix the study.

### C3. "All of them but three" (major)

- **Where:** `docs/conclusion/from-outside.md:7–9`, table `:69–84`, `:86–96`.
- **What is wrong:** "The answer: all of them but three … Everything else follows from the flow and those three."
- **Against the page's own table:**
  - Row 5.1 says "**Partly** … The reaction's potential is taken from general relativity here, not derived".
  - "Space at rest far away" is the reason given in rows 1.1, 2.1 and 3.2 and in the flat-space section. It is a
    boundary condition brought in from outside, and it is not one of the three.
- **Against the studies:** of the thirteen rows, three are checked by computer algebra (1.1 by `ball_law.py`; the
  two 3.3 rows marked "checked" by `field_from_bodies.py`), and 2.2 partly (below). The others are arguments of one
  or two sentences: 1.2 clocks, 2.1, 3.1, 3.3's corrections, 4.1, spin. None is labelled "argued".
  - **3.3, the corrections** (`:78`): "They are the ball law … (Raychaudhuri's equation)". No study derives χ from
    the ball law. `engine/carried.py` computes it from GR's lapse (D χ/DT = c⁴(N² − 1)/2).
  - **2.2, curved space** (`:64`, `:75`): only the Hamiltonian constraint, one trace of R_ij, is checked
    (`constraints.py`). The claim is about every w^i w^j R_ij.
  - **4.1** (`:81`): that a spherical body's structure drops out is post-Newtonian theory's result, cited nowhere.
- **Against the code:** every multi-body step is built from GR's first post-Newtonian metric (`FreeFallPN`: "GR's
  first post-Newtonian metric … in the free-fall time"). The page's column "Brought in as" says this honestly; the
  headline does not.
- **The fix:** change the headline to "three, one boundary condition, and (so far) the radiation reaction". Add a
  column, or a word in each row, saying "checked" (with the study) or "argued". The page's own caveat at `:91–93`
  ("none of this derives general relativity from the flow without general relativity's content") is right and
  should come first.

### C4. "Every flat flow passes Newton" (major)

- **Where:** `docs/conclusion/from-outside.md:58–62`.
- **What is wrong:** "This explains the pattern of Part 2's scorecard. Every flat flow passes Newton and fails at
  the next order".
- **Contradicted by:** `docs/part2/conclusion.md:33`: flows added as vectors "❌ out by 74 m/s²", along g "❌ out by
  0.54 m/s²". Only the potential flow passes Newton. The 410 µas at `:62` is the potential flow's alone.
- **Why it matters:** the argument above it holds only for a flow that obeys Bernoulli's equation with Newton's
  potential, which is the potential flow. The sentence extends it to flows it does not cover.
- **The fix:** "The potential flow with flat space passes every Newtonian test and fails at the next order."

### C5. "Exact Kerr's" for the swirl (major)

- **Where:** `docs/conclusion/step-by-step.md:22`, `:96`, `:104–105`, `:126`; `docs/conclusion/from-outside.md:82`.
- **What is wrong:** "orbits … differ by exact Kerr's amount"; "step 4.2's equatorial orbits are exact Kerr's";
  "gives exact Kerr's frame dragging".
- **What the study shows:** `frame_dragging.py` compares the part of the precession odd in the spin with exact
  Kerr's, at 55–400 M: ratio 1.0000 at spin 0.1 and 0.9997 at spin 0.5 (reproduced by rerun for 55–100 M). The flow
  is the river plus a first-order swirl in flat space with N = 1, which is not Kerr. The parts even in the spin are
  not compared, nor anything closer in.
- **Also:** "Step 1.3's twist and the many-body model agree for one body" (`:104`). Each was compared with exact
  Kerr separately; they were not compared with each other.
- **The fix:** "the part odd in the spin matches exact Kerr's to 3 parts in 10⁴, for orbits 55–400 M out". In "Not
  yet run": "step 4.2's equatorial orbits match exact Kerr's frame dragging to first order in the spin".
- **Consistency:** step-by-step's table has three rows; Part 4's has four (233–400 M at spin 0.5 is left out).

### C6. The reaction is put in, and Part 5 does not say so (major)

- **Where:** `docs/part5.md:117–124`.
- **What is wrong:** "the energy the waves carry off leaves through space's own motion, with no force on the
  bodies".
- **Why it matters:** the Burke–Thorne potential is GR's, added to Bernoulli's equation by hand. From-outside.md
  `:83` says so plainly. Part 5 says "So put the reaction's potential into Φ", which a reader can take as derived.
  `studies/binary_waves.py`'s docstring is direct: "GR's quadrupole physics is put in, not derived".
- **The fix:** one sentence after `:113`: "The model takes this potential from general relativity; it isn't derived
  from the flow."
- **Related, minor (medium confidence):** `:116` "accelerates at −∇Φ, whatever its speed through the space". For a
  fast particle Bernoulli fixes the rate of change of momentum, not of coordinate velocity.

### C7. Statements that drop the order (minor)

- `docs/part5.md:70`: "The model is GR in the time of observers falling freely" → add "to the first order beyond
  Newton".
- `docs/part5.md:59`, `:166`: "held exactly" → "to first order in the wave's strain"; the run agrees to 9 × 10⁻⁶.
- `docs/conclusion/step-by-step.md:3`: "the flow that is general relativity for bodies moving each other" → the
  order is given only at `:26`.
- `docs/conclusion/step-by-step.md:21`, `:89`: "exactly general relativity's" → "general relativity's
  first post-Newtonian orbit, exactly".
- `docs/part5.md:179`: "GR's own rate is Peters' × (1 − 2.9x)" holds for equal masses (743/336 + 11η/4 = 2.899 at
  η = 1/4); say so.
- `docs/part5.md:134`: "they are the first post-Newtonian size": shown by two radii halving; the coefficient is not
  compared with a prediction. The radius figures are also net of a control that is 40–65% of them
  (`checks.log`: control 5.4 × 10⁻³ and 4.1 × 10⁻³ against 1.31 × 10⁻² and 6.2 × 10⁻³).
- `docs/part5.md:184`: "They cannot change the far wave" is argued; label it.

### C8. The step-by-step sources do not match the Part pages (major)

- **Where:** `docs/conclusion/step-by-step.md:15`, `:19`, `:64–66`, `:81`; `docs/part5.md:51–52`, `:78–79`.
- **What is wrong:** "Where it comes from: Einstein's Hamiltonian constraint"; "Einstein's momentum constraint and
  Raychaudhuri's equation are what fix them"; "The model already uses Einstein's constraints".
- **Against the pages:** the word "constraint" appears nowhere in Parts 1–3. Part 2's Deriving Curved Space gets
  the space by re-slicing GR's metric for bodies at rest; Part 3's One Potential takes the corrections from GR's
  metric in the one potential's time. "Raychaudhuri" appears only in the Conclusion.
- **Numbers on no Part page:** "fails by 13% typically and up to 82% … holds to 10⁻¹⁰". They are correct
  (`constraints.py`, rerun: median 0.13, max 0.82; curved, median 2–3 × 10⁻¹⁰, max about 10⁻⁹), but a reader
  following the link to Part 2 will not find them.
- **Stale text:** `part5.md:51–52` "(Einstein's constraint sets its shape round the bodies; [to be written
  up](part2/curved-space.md))". Curved Space is written.
- **The fix:** either give the column as the pages have it ("general relativity's metric for bodies at rest,
  re-timed") and keep the constraints as a check, or add a short section on the constraints to Part 2 and Part 3
  with these figures and cite `studies/constraints.py` there.

### C9. Part 5's studies are listed two ways (minor)

- **Where:** `docs/part5.md:189–190`; `docs/appendix-a/models.md:133`; `docs/appendix-a/results.md:59–61`, `:71`.
- **What is wrong:**
  - Part 5 names `binary_waves`, `grav_wave_curved`, `wave_source`, `flow_reaction`, `binary_inspiral`.
  - Models.md names `grav_wave`, `grav_wave_across`, `binary_waves`, `binary_outgoing`.
  - `grav_wave.py` gives the "about 10⁻⁵" at `part5.md:29` and the first player; `binary_outgoing.py` the third
    player. Neither is in Part 5's line.
  - Results.md says `grav_wave_across.py` is "not in the current pages"; models.md lists it under Part 5.
- **The fix:** one list, in both places: `grav_wave`, `grav_wave_curved`, `wave_source`, `flow_reaction`,
  `binary_inspiral`, `binary_waves`, `binary_outgoing`. Add rows to models.md for Spinning Bodies
  (`frame_dragging.py`), Seams, What Comes From Outside and Appendix B.

### C10. `chi=1` is a body index (major, medium confidence)

- **Where:** `docs/appendix-a/models.md:67`; `docs/conclusion/step-by-step.md:26`, `:79–81`.
- **What is wrong:** "`chi=1`: the flow's correction that makes that exact".
- **What the code does:** `engine/carried.py`, `FreeFallPN.__init__`: "chi: the index of a body round which the
  time is shifted by chi/c^4 (ChiTable), taking the lapse to 1 there". In `parts3`, the correction is applied
  `if … region == self.chiBody`. `ChiTable` raises unless that body is on a circle or at rest. With `lapse=False`
  the lapse is returned as 1 everywhere, so outside body 1's region its post-Newtonian part is dropped with nothing
  moved into the flow.
- **Why it matters:** for the Moon, which stays in the Earth's region, this is the model. But "With step 3.3 the
  model is general relativity's whole first post-Newtonian metric, written in the time of observers falling freely"
  describes more than is coded: the metric as run has N = 1 exactly only round one body of a two-body circular
  system.
- **Confidence:** medium. I read `parts3`, `shifted` and `lapseOffset`; I did not run a case in the Sun's region.
  The Part 3 reviewer should confirm.
- **The fix:** in models.md: "`chi=1`: the index of the body (here the Earth) round which the flow's correction is
  applied". In step-by-step, add "as run: for two bodies on circles, with the correction worked out round the
  lighter one".

### C11. The simulator page's "2 parts in 10¹⁰" (minor)

- **Where:** `docs/appendix-a/simulator.md:244–247`; also `:235`, `:207`.
- **What is wrong:** "runs one body's spacetime as Part 1's flow and again in isotropic coordinates … an orbit's
  ends agree to 2 parts in 10¹⁰ of the distance".
- **Rerun:** `python3 studies/metric_checks.py river` now gives "end points 6.24e-03 m apart (1.1e-08 of the
  distance)". Logs of 19 November give 2.4 × 10⁻¹⁰ (21:24) and 7.8 × 10⁻⁹ (21:28): the page has the first.
- **Also mis-described:** that check compares the flow through two engines in the same coordinates
  (`MetricCalculator` against the flow model's own step). End points in isotropic coordinates could not be compared
  directly.
- **The fix:** "The flow through the metric engine ends within 1 part in 10⁸ of the flow model's own step after two
  orbits. In isotropic coordinates the same orbit's precession is within 1.7 × 10⁻⁶ of exact …".
- **Same page, minor:**
  - `:235` "Three kinds of check" is followed by four bullets.
  - `:251` and `index.md:70`: "about 20 seconds" for the regression tests. My run took 137 s (131 s of CPU time,
    34 tests, all passing), with other reviewers' studies running. Medium confidence that it is well over 20 s on an
    idle machine too; re-time it and correct both pages.
  - `:207` "#1.741: GR's 1.75 at this distance". The snippet prints 1.7412; GR at 7 × 10⁸ m is 1.741. The 1.75 is
    for the Sun's true radius, 6.957 × 10⁸ m. Write "GR's 1.741 at this distance".
  - `:248` "to within 1 mm … after 5 days" is the value extrapolated to zero step (1.46 m at 30-second steps), and
    a rerun gives 1.76 mm (the log of 19 November: 1.05 mm). Write "within 2 mm, taken to zero step".

### C12. Results does not list every published run (minor)

- **Where:** `docs/appendix-a/results.md`; `docs/appendix-a/index.md:11` ("every published run").
- **Missing:** `docs/runs/seams/` (seven players in Seams), `docs/runs/frameDragging/` (Spinning Bodies),
  `docs/runs/curlRegions/` (The Step and the Geodesic).
- **Wrong section:** `:66–76` lists "Part 1's examples" among runs "not in the current pages", but
  `runs/part1/part1_bending.full.json` and `part1_radar.full.json` are embedded in Bending and Shapiro.
- **Checked:** all 37 listed files exist, and every study named exists.
- **The fix:** add the three runs (and a Part 2 row per Seams player), and move the Part 1 bending and radar runs
  up.

### C13. One Time or Many: the Jupiter table can't be traced (major)

- **Where:** `docs/appendix-b/one-time-or-many.md:16`, `:19–22`.
- **What is wrong:** "+1,757,180 | +1,606,733 | +106,274" µas for the carried flow; "+0.34 | −0.05 | −0.11" for GR;
  "A toy model of a circular seam gives 17″".
- **Searched:** every `summary.log` under `logs/modelChecks/` and `logs/multiBody/`, and `studies/`. None holds
  these figures. `studies/light_two_rays.py`, the study named, writes a different quantity (a ray at b less one at
  100 Jupiter radii): +782,950 and +710,218 µas for the carried flow at 1 and 10 radii.
- **Why it matters:** the conclusion (seconds of arc against microarcseconds) stands either way, but seven digits
  with no source is the kind of number a referee checks.
- **The fix:** regenerate the table from `light_two_rays.py` as it now runs, or name the study and command that
  made it. Round to two figures.

### C14. Two Checks: the scores have no source (major)

- **Where:** `docs/appendix-b/two-checks.md:11–20`.
- **What is wrong:** "Scored out of 10". No study prints a score and the page gives no rule for one.
- **Against the logs:**
  - "The potential flow | 10 | 9". `logs/modelChecks/flowGravity_*` has the potential flow matching g to 10⁻¹¹ at
    100% of points, the same as one body's 10. The page's next paragraph says only this flow falls at g.
  - "Each body carrying its flow (turning) | 10 | 4": no turning row in the flow-against-g logs; Part 3 says the
    turning flow passes Newton's g beside the Earth.
  - "Each body separately | 2–3": the conserved-quantities log has no split-model rows.
- **The fix:** replace the scores with what the studies measure (the median error against g; the energy's drift an
  orbit at zero step), or state the rubric and regenerate.

### C16. Appendix B's clocks table mixes two versions of the code (major)

- **Where:** `docs/appendix-b/clocks.md:10–26`.
- **What is wrong:** "| 1 | 0 | 0.667 | 0.500 |", "| 0.5 | 0 | 0.834 | 0.750 |", and "light then bends half as much
  and orbits precess two thirds as much: so they do".
- **Rerun** (`python3 studies/metric_checks.py shares`, 27 November):

  | λ | κ | Page: precession, bending | Rerun | Log of 19 November |
  | --- | --- | --- | --- | --- |
  | 0 | 0 | 1.0000, 1.0000 | 1.0000, 1.0000 | 1.0000, 1.0000 |
  | 1 | 0 | 0.667, 0.500 | **0.3305, 0.4988** | 0.6671, 0.5002 |
  | 0.5 | 0 | 0.834, 0.750 | **0.6653, 0.7495** | 0.8337, 0.7502 |
  | 0 | 1 | 2.35, 1.51 | 2.3472, 1.5055 | 2.3472, 1.5055 |
  | 0.5 | 0.5 | 0.9986, 1.0002 | 0.9986, 1.0002 | 1.3365, 1.0016 |
  | 1 | 1 | 0.9945, 0.9990 | 0.9945, 0.9990 | 1.3337, 1.0003 |
  | 0.25, 0.75 | = λ | 0.9996, 1.0003; 0.9968, 0.9998 | not in the study | not in any log |

- **Why:** the two κ = 0 rows are from the code before the lapse had its Φ² term; the κ = λ rows from after. The
  page's own formula puts 2λΦ²/c⁴ in the lapse at κ = 0, which is PPN β = 1 at λ = 1, and (2 + 2γ − β)/3 is then
  one third, as the rerun finds. Two thirds is the β = 0 case.
- **Why it matters:** the sentence "so they do" is checked against a number the present code does not give, and
  the table can't be reproduced by the command the page names.
- **The fix:** either state the κ = 0 rows as "with no Φ² term in the clocks (γ = 0, β = 0)" and make the study
  able to run them, or replace them with the rerun's 0.33 and 0.67 and change the text to "a third as much". Add
  the 0.25 and 0.75 rows to the study's `SHARES`, or drop them.

### C15. Smaller points

- **`docs/part5.md:150`** (minor): "spirals in from 150 km apart … last 0.4 seconds". From 150 km the inspiral takes
  1.87 s (Peters; the study says 1.9 s). The player keeps the last 0.4 s, which starts at 103 km
  (`docs/runs/binaryWaves/body1.csv`, first row). Write "from about 100 km".
- **`docs/part5.md:63`** (minor): TT column "5 × 10⁻⁶"; the log has 5.5 × 10⁻⁶.
- **`docs/part5.md:105`** (minor): "Half the wave … from the stress in the field": the source is put in at
  Newton's order (study docstring). Say "with the source at Newton's order".
- **`docs/part6/index.md:76–84`** (minor): the text quotes 0.49997 (the closest ray); the table uses the mean of
  three rays, 0.499923. The shortfall from 0.5 is the fit window, not the model, so the fourth-digit difference
  between "Temperature from it" and "Hawking's" is an artefact. Either say so or fit closer in.
- **`docs/part6/index.md:132–136`** (minor): the power column is σ·4πr_s²·T⁴ (own calculation reproduces all three).
  No study computes it. Say what it is in the header.
- **`studies/horizon_peeling.py`** docstring opens "a hunch, not for the docs" and says "within 1% of rs"; the code
  uses 0.001, as the page says.
- **`docs/appendix-a/index.md:3`** (minor): "Every number on these pages comes from a simulation". Several come from
  computer algebra or hand calculation.
- **`docs/appendix-a/index.md:14`** (minor): "needs Python 3.9 or later and numpy". Three studies need sympy.
- **`docs/appendix-a/index.md:67`** (minor): "The numbers on the pages come from the `summary.log`s". Part 5's come
  from `checks.log` files, none published with its runs.
- **`docs/appendix-a/models.md:83`** (minor): "`combine='squares'` … only for bodies at rest", but `:62–63` use it
  with a moving body.
- **`docs/appendix-b/clocks.md:37`** (minor): "Every member of the family is the same spacetime": only the
  κ = λ members, and to first order.
- **`docs/appendix-b/each-body-separately.md:24`** (minor): "General relativity's orbit turning is exact for any
  mass ratio" → "GR's first post-Newtonian formula holds for any mass ratio".
- **`docs/appendix-b/each-body-separately.md:39–40`** (major as a claim, low stakes): "it sits at η = −1". No log
  found.
- **`docs/appendix-b/step-and-geodesic.md:5`** (minor): "For every flow in the main text" is contradicted by the
  page's own last paragraph (a spinning body's swirl, a wave crossing the plane).
- **`studies/frame_dragging.py`** prints "step 4.3" for what the pages call step 4.2.

## Cross-page consistency

Every number or verdict in `step-by-step.md`, `from-outside.md` and `results.md`, against the Part pages.

| Item | Conclusion / Appendix A | Part page | Agree? |
| --- | --- | --- | --- |
| Newton's apple | 1.4272 s against 1.4271 s (step-by-step:39) | newtonian.md:116, 122, 128: the same | yes |
| Light's bending | 1.5 parts in 10⁸ (step-by-step:46) | bending.md:34, 44: 1.5 × 10⁻⁸ at the Sun; up to 5.9 × 10⁻⁸ at 7 r_s | yes, for the Sun |
| Mercury | 43.01″ a century (step-by-step:46) | precession.md:31, 34: 43.01; its player's run gives 42.60 (:43) | yes |
| Kerr, one body | 2 in 10⁵ light, 2 in 10⁴ orbits (step-by-step:49) | rotating-black-holes.md:62: the same | yes |
| Flat potential flow, lunar ranging | "fails by 11 cm" (step-by-step:59) | curved-space.md:25: "11 cm"; part2/conclusion.md:36: "0.12 m" | **no**: 11 cm against 0.12 m within Part 2 |
| Hamiltonian constraint | 13%, 82%, 10⁻¹⁰ (step-by-step:65; from-outside:56, 65) | on no Part page | **missing** (C8); the two Conclusion pages agree with each other and with the rerun |
| Curved space passes | lunar ranging, light past Jupiter (step-by-step:66) | part2/conclusion.md:36–37: 0.0 mm, 0.35 µas | yes |
| Light past Jupiter, flat | 410 µas (from-outside:62) | part2/conclusion.md:37: 410 µas, potential flow | yes |
| "Every flat flow passes Newton" | from-outside:58 | part2/conclusion.md:33: two flat flows fail | **no** (C4) |
| Pattern taken along | 26–52 m/s² (step-by-step:72) | carrying-the-flow.md:14, 41; part3/conclusion.md:32 | yes |
| Turning flow, light past the Sun | 9.6 mas (step-by-step:77) | part3/conclusion.md:18, 35: 9.60 mas short | yes |
| Turning flow curved still fails | the Moon, moving Jupiter (step-by-step:77) | part3/conclusion.md:36–37: 22.0 µas; k 0.49 | yes |
| The Moon | k = +0.01, 3.6 cm over 90 days (step-by-step:82) | one-potential.md:95–102: the same | yes |
| Source of 2.2 and 3.3 | Einstein's constraints, Raychaudhuri (step-by-step:15, 19, 81) | Parts 2–3: GR's metric re-sliced; no constraint named | **no** (C8) |
| Others' flow fails "three ways" | step-by-step:89 | part4/conclusion.md:32–34: 1.166; 0.17 m/s²; η −0.76 | yes |
| Without the moving potentials | "a third as fast" (step-by-step:90) | moving-with-its-own-space.md:72; part4/conclusion.md: 0.33 | yes |
| Circular binary | "general relativity's exactly" (step-by-step:21, 90) | part4/conclusion.md:21, 44: "exactly … for a circular binary" | yes; both drop "first post-Newtonian" in places |
| Own space off circles | "about 10⁻⁸ of its speed" (step-by-step:123) | moving-with-its-own-space.md:91: "1 to 3 × 10⁻⁸"; part4/conclusion.md:35: "3 × 10⁻⁸" | roughly: three wordings |
| Off circles | "argued, not run as orbits" (step-by-step:124) | part4/conclusion.md:33–34, 40: "argued" | yes; **but** Part 5:139 drops the label (C1) |
| Spin table | three rows (step-by-step:100–102) | spinning-bodies.md:42–45: four rows, same figures | yes; one row left out |
| No spin | "to 10⁻⁶" (step-by-step:104) | spinning-bodies.md: "a part in a million" | yes |
| Spin verdict | "exact Kerr's" (step-by-step:22, 96, 126; from-outside:82) | part4/conclusion.md: "1.0000, one body at rest"; table has 0.9997 | wording stronger than the table (C5) |
| Hulse–Taylor | 0.999991 (step-by-step:112) | part5.md:146: the same | yes; see C1, C2 |
| Radiation reaction derived? | "Partly … taken from general relativity" (from-outside:83) | part5.md:117–124: not said | **no** (C6) |
| Seam rule | "keeping energy and momentum along the seam" (step-by-step:14) | simulator.md:67: "energy in the seam's own frame" | the frame is missing from step-by-step |
| Bernoulli's equation | ∂φ/∂t + u²/2 = Φ (step-by-step:75); = U (from-outside:48) | part5.md:115: = −Φ, u = ∇φ; flows-with-curl.md:4: = Φ + J; step-by-step:55: u = −∇S | **no**: three conventions for one equation |
| Part 5's studies | models.md:133 | part5.md:189 | **no** (C9) |
| Published runs | results.md | docs/runs/ and the pages' players | **no**: three runs missing, two mis-filed (C12) |
| Metric engine check | 2 parts in 10¹⁰ (simulator.md:246) | rerun: 1.1 × 10⁻⁸ | **no** (C11) |

## From-outside: derived or put in, row by row

| Step | Page says | What the pages and code do | Verdict |
| --- | --- | --- | --- |
| 1.1 escape speed | Yes, exact | `ball_law.py`: R_nn = −∇·(Du/Dt), exact for any potential flow in flat space; needs "space at rest far away" | supported, given the boundary condition |
| 1.2 special relativity | No | the premise | supported |
| 1.2 clocks | Yes | standard: the slicing's observers accelerate at ∇ ln N | supported, argued |
| 2.1 no swirl | Yes, two ways | no study | argued |
| 2.2 curved space | Yes | the engine takes γ from GR's metric; `constraints.py` checks the Hamiltonian constraint only | overstated |
| 3.1 carried space | Yes | a boost | supported, argued |
| 3.2 Bernoulli, no constant | Yes | `ball_law.py`; boundary condition again | supported |
| 3.3 corrections (χ) | Yes | `engine/carried.py` computes χ from GR's lapse; no derivation from the ball law | unsupported as "derived"; argued |
| 3.3 source | Yes, checked | `field_from_bodies.py` A and B, exact, in harmonic coordinates | supported |
| 3.3 moving potentials | Yes, checked | `field_from_bodies.py` A | supported |
| 4.1 Hadamard | Yes | no study; standard post-Newtonian result | argued |
| 1.3, 4.2 spin | Yes; "exact Kerr's" | the swirl is GR's 1PN term put in; odd part matches Kerr to 3 × 10⁻⁴ | overstated (C5) |
| 5.1 reaction | Partly | Burke–Thorne put in | supported |
| seam rule | nothing to derive | not checked here | — |
| "three things left" | SR, masses and G, the ball law | plus the boundary condition, plus (for now) the reaction | overstated (C3) |

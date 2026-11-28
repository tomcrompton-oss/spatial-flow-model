# Area 6b: the simulator code — tests, structure, performance, scripts and the browser viewer

Reviewer: independent subagent, 2026-11-27. Scope: tests, structure, reproducibility, performance, `scripts/`,
`web/viewer.js`. Engine correctness and numerical methods are in `06a-code-engine.md`.

Nothing in `docs/`, `engine/`, `studies/`, `scripts/`, `web/`, `tests/` was edited. Scratch scripts and raw outputs are
in `notes/review/scratch/area6b/`. Study reruns wrote new folders under `logs/` (and `tests/logs/`), as the brief allows.

**A caveat on every timing below:** the machine was shared with the other reviewers' runs (load average 20–40 on 10
cores) for the whole session. Wall times I measured are roughly 2–4 times what an idle machine would give. Relative
shares inside a profile are still meaningful; absolute seconds are not.

## Top findings

1. **Major — the headline results of Parts 2, 3, 4 and 5 have no automated check.** The regression suite passes (34
   tests), but it guards the one-body engine, the potential flow's Newtonian limit, the plane wave and a few
   light-bending cases. Nothing asserts the lunar-ranging result, the Moon's `k` and residual (`lapse_moon.py`), the
   binary's 1.166 / 1.333 (`carried_bodies.py`), the exact `A = −3 + η` (`binary_regularized.py`), the frame-dragging
   ratio, the Hulse–Taylor 0.999991, the seam crossing rule against GR, or the hollow sphere. `engine/radiation.py`,
   `engine/wave_source.py`, `FreeFallTurning`, `FreeFallPN`, `CarriedBodies`, `WaveSpacetime`, the order-4 step and
   `shapiroDelay`/`grRayExact` are never touched by a test. See the table in section 1.3.
2. **Major — the study behind the central Part 3 claim cannot be rerun inside the review's own time limit, and is the
   slowest thing in the repository.** `lapse_moon.py` as the One Potential page runs it (order 4, 120 and 60 s steps,
   differenced, four models) took 65 minutes on 8 workers in the author's own log; de Sitter, `lunar_orbit.py`,
   `eccentric_flow.py` and `flow_field_equations.py` each take 50 minutes to 2 hours. None has a short mode that
   reproduces a quoted number.
3. **Minor (no claim is wrong) — one published run on two current pages no longer reproduces, and `results.md` misfiles it.**
   `docs/runs/part1` (2026-11-13, before the momentum step became the default in commit `eb32f75`, 2026-11-19) is
   embedded on the Bending and Shapiro pages but listed under "Other published runs … not in the current pages".
   Rerunning `part1_examples.py` today gives different data: 19 of 55 files differ (57.47° → 57.48° at 4 r_s; six
   orbits in 0.1256 s → 0.1258 s). The captions' rounded numbers still hold. The three other pre-2026-11-19 runs on
   current pages (`multiBodyPN`, `multiBodyClocks`, `gravWave`) I also reran: their players' csv data is identical;
   only fifth-figure or rounding-level lines of their summaries moved (2.5).
4. **Major (data loss) — `scripts/publish_run.py` deletes the published folder before it has checked anything.**
   `publish_run.py:29-31` runs `shutil.rmtree(target)` first. A mistyped run path destroys the published run and then
   fails; a `name` of `.` deletes all of `docs/runs/`; an absolute `name` deletes that path. Read only, not run.
5. **Minor to major — helpers live inside studies, so studies import each other by bare name.**
   `two_body_escapes.py` is imported by 30 other studies (for `writeViewerFiles`), `part1_examples.py` by 11,
   `multi_body_pn.py` by 8, `compare_second_order.py` by 7. Editing one "study" changes thirty. The speed of light is
   monkey-patched across modules in three different ways (`setC` in `lapse_moon.py`, `carried_bodies.py`,
   `de_sitter.py`).
6. **Good news, checked by rerunning:** of eight published runs rerun, four recent ones (`blackHoles`,
   `horizonPeeling`, `redshift`, `hollowSphere`) regenerate **bit for bit** from the docstring's run line (every csv, every log, `summary.log`; only
   the absolute paths that `publish_run.py` strips differ). All 52 site diagrams regenerate byte-identical from
   `scripts/draw_diagrams.py`. `docs/viewer/` is identical to `web/`. No published file contains an absolute path.

**Not done / not verified:** I did not rerun any study longer than a few minutes (so `lapse_moon`, `de_sitter`,
`four_tests`, `two_body_tests`, `carried_bodies`, `binary_inspiral` are assessed from logs and by reading). I did not
exercise the browser viewer in a browser; the viewer findings are from reading the source. I read
`scripts/draw_diagrams.py`'s helpers and writer closely but only skimmed its 60 diagram functions. Idle-machine
timings were not obtainable.

---

## 1. Tests

### 1.1 Result of `./run_regression.sh`

Run as `perl -e 'alarm 1800; exec @ARGV' ./run_regression.sh -v`; output in
`notes/review/scratch/area6b/regression.out`.

```
Ran 34 tests in 90.891s
OK
```

All 34 pass, none skipped (sympy is installed, so the two `FieldEquations` tests ran). The script runs only
`tests.test_regression`.

**F1.1 (minor) — "about 20 seconds" could not be confirmed.** `run_regression.sh:2`, `README.md:12`,
`docs/appendix-a/index.md:70`, `docs/appendix-a/simulator.md:251` all say about 20 s. I measured 91 s, but on a
machine at load 20–40, so this is not evidence the figure is wrong. Fix: re-time on an idle machine and correct the
four places if it has drifted. Confidence that it has drifted: low.

**F1.2 (minor) — a second test file is not run by the script.** `tests/test_flow_consistency.py` (9 scenario tests,
3 of them `expectedFailure` by design) is not run by `run_regression.sh`, while `tests/test_regression.py:6` gives
`python3 -m unittest discover tests` as the way to run, which does include it. A reader following the README never
runs it. Fix: either add it to `run_regression.sh` or say in the script's comment that it is separate and how long it
takes. (My bounded run of it: see 1.4.)

**F1.3 (minor) — without sympy the suite reports OK with two skips.** `tests/test_regression.py:789`. The two skipped
tests are the only automated checks of the field-equation claims on `conclusion/from-outside.md`. Fix: have
`run_regression.sh` print a line when sympy is missing, or list sympy in `requirements.txt` as needed for the tests.

### 1.2 What the suite covers

Read in full (`tests/test_regression.py`, 838 lines; `tests/test_flow_consistency.py`, 145 lines).

| Area | Tests | What is asserted |
| --- | --- | --- |
| One-body flow step | `testBlackHoleFallTime`, `testWhiteHoleFall`, `testLightLeavingABlackHole`, `testSecondOrderOrbit`, `testCloseOrbitPrecessesAsGR`, `testAdaptiveLightPastTheSun`, `testMomentumStep` | fall time to 1e-5; white-hole fall to 1e-6; outward light to 1e-6; precession to 2e-3 of exact GR; bending to 1e-6 of exact GR; second-order convergence (ratio 4 ± 0.2) |
| Exact GR formulae | `testExactGR`, `testKerrExact` | integrals against their series; Kerr photon orbits and ISCOs at spin 0 and 1 |
| Rotating hole | `testKerrRiver`, `testKerrBackgrounds` | bend to 2e-4 and precession to 2e-3 of exact Kerr at spin 0.9 |
| Metric engine | `testMetricEngine` | flow model = `FlowSpacetime` to 1e-11; isotropic bending to 2e-3; 1PN acceleration against EIH to 1% of the relativistic part |
| Potential flow | `testFlowDirection`, `testEikonalFlow`, `testEikonalSeam`, `testEikonalExact`, flow-consistency file | \|u\| and (u·∇)u = g; seam through the saddle; S equal either side; v kept across the seam to 1e-3 |
| Curved space | `testTransverseSpace`, `testSpaceFromTheFlow`, `testConstraintSpace` | light past Jupiter: cross term under 5 µas; light past the Sun in the turning flow within 0.01 mas; Hamiltonian constraint to 1e-7 |
| Carried flow | `testCarriedFlow`, `testTransportedTide` | bending within 0.01 mas; space falls at g to a fraction of the Sun's tide; `SlicedPN` lapse |
| Waves | `testGravitationalWave`, `testGravitationalWaveAcross` | flat-flow plane wave against TT and geodesic deviation |
| Appendix B models | `testSplitBodies`, `testSplitLorentz` | `engine/split.py` |
| Field equations | `testBallLawFlatFlow`, `testBoostedBodyAndBinding` | sympy identities |
| Plumbing | `testNewtonianOrbitAndLog`, `testCsvRowsWithAdaptiveSteps`, `testCalculatorNames`, `testRunStudyFromConfig`, `testOneKindOfRun`, `testBackgroundFrames`, `testViewerReadsAStudy` | log and csv format, end conditions, old names, the desktop viewer imports |

Three properties of the suite matter for reading the table in 1.3:

- **The assertions are bounds, not pinned values.** Only one test pins a number from an earlier run
  (`testAdaptiveLightPastTheSun`, `1.0000755 ± 5e-6`). The docstring says "against numbers from earlier runs", but a
  change that moved a published number by less than the bound would pass.
- **The bounds are 10 to 1000 times looser than the precision the pages quote**, because the tests use coarse steps to
  stay fast. Example: `testKerrRiver` allows 2e-4 on light and 2e-3 on orbits; `rotating-black-holes.md:62` quotes 2
  parts in 10⁵ and 2 in 10⁴.
- **No test runs a study's `main()`** and compares its `summary.log` with the published one. The four bit-identical
  reruns in 2.5 show this would work as a regression check for the short studies.

### 1.3 Every quoted result against its automated check

Sources: each page's *The code:* line and `docs/appendix-a/results.md`. "Guarded" means a test asserts the quoted
quantity at something like the quoted precision. "Partly" means a test asserts a related quantity, a looser bound, or
a different case. "None" means no test imports the study or touches the engine path.

| Page | Result quoted | Study | Automated check |
| --- | --- | --- | --- |
| **Part 1** | | | |
| Redshift | three redshift ratios equal to GR to 12 figures (`redshift.md:51-53`) | `redshift_pulses.py` | **None** |
| Bending | Sun: 8.4408e-6 rad; four calculators (`bending.md:27-30`) | `four_tests.py bending` | **Partly**: `testAdaptiveLightPastTheSun` at 0.2 R☉ to 1e-6; the Newtonian, Newtonian-flow and special-relativistic half-size bends are not tested |
| Bending | hole, 237,000 to 7 r_s, 1.5e-8 to 5.9e-8, a ninth at a third of the step (`bending.md:44-49`) | `four_tests.py bending` | **None** for the strong field or the convergence |
| Precession | Mercury's century: 42.60″ to 43.01″ by step (`precession.md:28-31`) | `four_tests.py mercury` | **None** (`testSecondOrderOrbit` allows 10%) |
| Precession | scaled orbits, −9.6e-6 to −3.3e-8 (`precession.md:58-60`) | `four_tests.py precession` | **Partly**: `testCloseOrbitPrecessesAsGR`, one scale, bound 2e-3 |
| Shapiro | round-trip delays to 5e-7 … 2.4e-4 (`shapiro.md:26-31, 53-57`) | `four_tests.py shapiro` | **None**; `shapiroDelay` and `grRayExact` are not called by any test |
| Black Holes | 16 signal arrival times equal to exact GR to 0.01 s (`black-holes.md:111-126`) | `black_holes.py` | **Partly**: `testBlackHoleFallTime` and `testLightLeavingABlackHole` check the two ingredients on a different case; the table itself is unguarded |
| Black Holes | flashes: rays escaping 3, 3, 1, 0 of 12 (`:156-159`); probe's trip times (`:190-193`) | `black_holes.py` | **None** |
| Rotating Black Holes | bends 23.4° / 30.5° / 26.4°; turning 37° / 74° / 50°; 2 in 10⁵ and 2 in 10⁴ of exact Kerr (`:60-62`) | `kerr_paths.py`, `kerr_comparison.py` | **Partly**: `testKerrRiver` at 10 to 100 times looser bounds, prograde orbit only |
| White Holes | the faller's speeds and clock (`white-holes.md:66-70`); arrival times in both times (`:120-126`) | `white_holes.py` | **Partly**: `testWhiteHoleFall` checks proper time and the time shift to 1e-6; the flashes (9, 9, 11 of 12) are unguarded |
| **Part 2** | | | |
| Two Body Problem / scorecard | vectors' flow out by 74 m/s², along-g out by 0.54 m/s² (`part2/conclusion.md:33`) | `multi_body_rules.py`, `flow_gravity.py` | **Partly**: the flow-consistency file expects the along-g flow to fail, with no number; `combine='vectors'` is not in any test |
| Hollow Sphere | times to 9 figures for options A–D (`hollow-sphere.md:125-128`) | `hollow_sphere.py` | **None** |
| Potential Flow | orbits round both holes: 34.6594° against 34.6595° etc. (`potential-flow.md:79-80`) | `two_body_tests.py` | **Partly**: `testEikonalFlow` checks one fall against Newton to 1e-5; no orbit |
| Potential Flow | clocks: vectors out by 69 and 20 µs a day; potential flow agrees (`:106-107`) | `multi_body_clocks.py` | **None** |
| Seams | every table: 19–132 m, 32 m, 3.5 parts in 10¹⁰, 15 km without the rule, 58,000 km for a moving body, the seam's 40% share (`seams.md:78-283`) | the seven `seam_*.py` | **None**. `testEikonalSeam` checks only that v is kept to 1e-3 and light stays light on the ray-table flow; `MetricCalculator.crossSeam` and `seamStep` have no test |
| Curved Space | lunar ranging: −0.1112 m flat, +0.0096 m curved, 0.0000 m from GR (`curved-space.md:79-80`) | `lapse_two_bodies.py` | **None** |
| Curved Space | light past Jupiter: +408 µas flat, +0.35 / −0.04 / −0.09 µas curved (`:101-102`) | `lapse_two_bodies.py` | **Partly**: `testTransverseSpace` asserts under 5 µas at 10 radii with `transverse=True`, not the page's `'flow'`; the flat 400 µas is in a docstring, not an assertion |
| Curved Space | hollow sphere, curved: 5.4% → 0.27% (`:123-124`) | `hollow_sphere_curved.py` | **None** |
| Multiple Bodies | 32.8775° against 32.8781°, 7.3013° against 7.3024° (`multiple-bodies.md:52-53`) | `three_bodies.py` | **None** for three bodies (`testFlowDirection` checks only that three bodies default to the ray tables) |
| **Part 3** | | | |
| Carrying the Flow | ball drifts 575 km; g out by 26–52 m/s²; carried: to 2e-8 m/s² (`carrying-the-flow.md:40-41`) | `moving_bodies.py` | **None** (`carried=True/False` not in any test) |
| Carrying the Flow | turning flow: g to 9e-5 m/s²; lunar term 1.8e-8 m (`:57-58`) | `turning_eikonal.py` | **None** (the tests import only its `bodies()`) |
| Curving the Turning Flow | 9.60 mas short flat; 0.0012 and 0.0019 mas over, curved (`:19-20, 53-54`) | `lapse_moving.py` | **Guarded at Cassini's level**: `testSpaceFromTheFlow`, 2 solar radii, bound 0.01 mas; the flat 9.60 mas and the 10-radii row are not asserted |
| One Potential | the Moon over 90 days: k +0.02 / +0.49 / …, residuals 0.029 m / 0.26 m / … (`one-potential.md:31-…`) | `lapse_moon.py` | **None**. `FreeFallTurning`, `chi`, `jacobi = 0`, `order=4` are in no test |
| One Potential | light past Jupiter: 2.1, 2.7, 22.0, 4.1 µas (`:51-52, 93`) | `light_two_rays.py` | **None** |
| One Potential | light at the Sun, one potential: 0.0000 mas (`:92`) | `lapse_moving.py` | **None** (`transverse='constraint'` on the turning flow is untested; `testConstraintSpace` is a different check) |
| **Part 4** | | | |
| Each Body in the Others' Flow | turning 1.166 / 1.333, 1.055 / 1.110; centre accelerates 0.17 / 0.18 m/s²; η −0.76 / −1.56 (`:37-38, 58-59, 82`) | `carried_bodies.py` | **None**; `CarriedBodies` is in no test |
| Moving With Its Own Space | A = −3 + η exactly; −3 + 5η without the moving potentials; ratios 1 and 0.73 (`:52-53, 77-78`) | `binary_regularized.py` (sympy) | **None**. This is the Part 4 headline and an exact symbolic result: the cheapest to guard |
| Moving With Its Own Space | averaged flow at 2e-10 m/s; own-space miss 1 to 3e-8 (`:29-30, 91`) | `binary_regularized.py`, `eccentric_bodies.py` | **None** |
| Spinning Bodies | spin's part of the turning, model / exact Kerr 1.0000, 0.9997 … (`spinning-bodies.md:42-43`) | `frame_dragging.py` | **None** (the model is a `Spacetime` defined inside the study) |
| **Part 5** | | | |
| Part 5 | flat flow 0.46 and 2.9; curved 9e-6 and 1.2e-6; TT 5e-6 (`part5.md:63-64`) | `grav_wave_curved.py` | **Partly**: `testGravitationalWaveAcross` pins the flat flow's miss at 45° (above 0.1, equal to the geodesic's); the curved-space result and `WaveSpacetime` are untested |
| Part 5 | energy lost +0.60% / +0.30%; radius +1.31% / +0.62% (`:131-132`) | `flow_reaction.py`, `binary_inspiral.py` | **None**; `engine/radiation.py` (689 lines) is in no test |
| Part 5 | Hulse–Taylor: −2.40343e-12, 0.999991 of GR; e = 0.6 within 1.5% and 2.9% (`:146-147`) | `binary_inspiral.py` | **None** |
| Part 5 | the wave from its source | `wave_source.py` | **None**; `engine/wave_source.py` is in no test |
| **Part 6** | | | |
| Part 6 | peeling rate and temperature against Hawking's, 4 figures (`part6/index.md:82-83`) | `horizon_peeling.py` | **None** (reproduced bit for bit by rerun, 2.5) |
| **Conclusion and appendices** | | | |
| What Comes From Outside | ball law; boosted body; binding | `ball_law.py`, `field_from_bodies.py` | **Guarded** (sympy, exact zero): `testBallLawFlatFlow`, `testBoostedBodyAndBinding` |
| What Comes From Outside | Einstein's constraint | `constraints.py` | **Guarded**: `testConstraintSpace` (1e-7) |
| Appendix A, Simulator | "the same spacetime two ways": 2 in 10¹⁰, 1.7e-6, 1–2e-8, 4e-7, 1 mm in 5 days (`simulator.md:243-248`) | `metric_checks.py` | **Partly**: `testMetricEngine` asserts 1e-11 on a short path, 2e-3 on bending, 1% on the 1PN acceleration; the 1 mm and 4e-7 are unguarded |
| App. B, Each Body Separately | split-body results | `split_*.py`, `binary_pulsar.py`, `cross_terms.py`, `flow_sign.py`, `frame_checks.py` | **Partly**: `testSplitBodies`, `testSplitLorentz` |
| App. B, Two Checks | E, L, J conserved; flow against g | `conserved_quantities.py`, `flow_gravity.py` | **Partly**: `testMomentumStep` checks E's convergence on one orbit |
| App. B, Flows With Curl | | `curl_flows.py` | **Partly**: `testMomentumStep` (the along-g flow against the geodesic) |
| App. B, The Step and the Geodesic | regions | `part1_examples.py` | **Partly**: `testMomentumStep` |
| App. B, One Time or Many | | `light_two_rays.py`, `engine/carried.py` | **None** for `light_two_rays`; `CarriedSpacetime` partly (`testCarriedFlow`) |
| App. B, Clocks | shares | `metric_checks.py` | **None** (`share`, `curve` parameters untested) |

**Count:** of 43 result blocks, 3 are guarded, 14 partly, 26 not at all. Every result of Part 4 and every dynamical
result of Part 5 is in the last group.

**F1.4 (major) — the model the site ends on has no test.** The final model is
`MetricCalculator(FreeFallTurning(bodies, lapse=False, chi=1, jacobi=0.0))` (`docs/appendix-a/models.md`, Part 3
table) and the exact binary of `binary_regularized.py`. Neither is imported by `tests/`. Why it matters: these are
the results a later edit to `engine/carried.py` or `engine/turning.py` would silently change, and the Synopsis and
Conclusion have yet to be written on top of them. Fix: see improvements 1–3.

**F1.5 (minor) — the tests import studies two ways.** `tests/test_regression.py` inserts `studies/` into `sys.path`
(lines 128, 196, 214, …) and also imports `studies.momentum_step`, `studies.kerr_comparison` as package modules. A
study imported both ways exists twice with separate globals. It works today; it would break a test that relied on a
module-level setting such as `setC`. Fix: one import style, set up once at the top of the file.

### 1.4 The flow-consistency tests

Run as `perl -e 'alarm 900; exec @ARGV' python3 -m unittest tests.test_flow_consistency`; output in
`notes/review/scratch/area6b/flow_consistency.out`.

```
Ran 9 tests in 214.573s
OK (expected failures=3)
```

The six potential-flow scenarios pass; the three along-g scenarios fail as intended (for example 19.9° off at
(0, 0.5) AU). 215 s on the loaded machine, so it is not a "quick" test, which is presumably why the script leaves it
out. It writes its logs to `tests/logs/flowtest/` and does not remove them (unlike `test_regression.py`).

---

## 2. Structure

### 2.1 Helpers live in studies (major for maintainability)

Import graph built with `notes/review/scratch/area6b/refs.py` (AST, not grep).

| "Study" | Imported by | What the others take from it |
| --- | --- | --- |
| `studies/two_body_escapes.py` | 30 studies | `writeViewerFiles` (the viewer's json files) |
| `studies/part1_examples.py` | 11 studies | `write`, `follow` |
| `studies/multi_body_pn.py` | 8 studies | `NODES`, `WEIGHTS` (Gauss points), `roundTrip`, `radar`, `bend`, Jupiter's constants |
| `studies/compare_second_order.py` | 7 studies and a test | `orbit`, `precession`, `growth`, `PERIHELION` |
| `studies/turning_eikonal.py` | 4 studies and 3 tests | `bodies()`, `OMEGA`, `MU` |
| `studies/lunar_orbit.py` | 4 studies | the lunar fit |
| `studies/seam_crossing.py` | 4 studies | `spacetime`, `run`, `compare` |

- **What is wrong:** `two_body_escapes.py` is a study of Newtonian escape paths that no page uses, yet it is the most
  depended-on file in `studies/`. `compare_second_order.py` and `compare_step_size.py` are named as comparisons and
  serve as the orbit-measuring library.
- **Why it matters:** a study is meant to be a frozen record of how a result was made. When 30 studies share a
  function that lives in one of them, editing that study for its own purposes changes the others. Importing a helper
  also runs the other study's module-level code (building constants, in some cases bodies).
- **Fix:** move the shared functions into the engine or a small `studies/common/` package:
  `writeViewerFiles` → `engine/logger.py` (it already owns the file formats); `orbit`/`precession`/`growth` →
  `engine/run.py` beside `OrbitCounter`; `NODES`/`WEIGHTS`/`roundTrip`/`radar`/`bend` → a new `engine/measure.py`;
  the Sun–Earth pair → `engine/constants.py` or a `scenarios.py`. Leave thin re-exports in the old places so nothing
  breaks.

### 2.2 Duplication between studies

Found with `notes/review/scratch/area6b/dups.py` (same top-level names; identical bodies; repeated constants) and a
similarity pass over same-named functions.

| Duplicated | Where | Evidence |
| --- | --- | --- |
| `falling`, `ray`, `fallR`, `row`, `dtAt`, `gpLessSchwarzschild`, `lightTime` | `black_holes.py` / `white_holes.py` | `falling` 19 lines, 98% identical; `ray` 91%; `gpLessSchwarzschild` identical body |
| `bend` (light's bending through a calculator) | `four_tests.py`, `lapse_moving.py`, `lapse_two_bodies.py`, `multi_body_pn.py`, `split_bodies.py`, `turning_eikonal.py`, and four times inside `tests/test_regression.py` | six study copies, 8–11 lines each |
| `roundTrip`, `lunar`, `jupiter` | `multi_body_pn.py`, `lapse_two_bodies.py`, `split_bodies.py` (+ `turning_eikonal.py`, `split_more.py`) | 57–60% similar |
| `Apsides`, `runFlow`, `runNewton`, `stopReason`, `period`, `tests` | `three_bodies.py` / `two_body_tests.py` | `stopReason` 86%, `runNewton` 77% |
| `lightChecks`, `fastChecks` | `grav_wave.py`, `grav_wave_across.py`, `grav_wave_curved.py` | 73%, 52% |
| `fit`, `harmonic`, `samples`, `setC` | `de_sitter.py`, `lapse_moon.py`, `lunar_orbit.py`, `carried_bodies.py`, `flow_sign.py` | same method, rewritten each time (similarity 0.1: same job, different code) |
| `adaptive` / `steps` | `gr_comparison.py`, `kerr_comparison.py`, `four_tests.py`, `compare_step_size.py` | identical body in two |
| Constants | `DMOON = 3.844e8` in 5 studies; `MASS = 4e6*MS` in 5; Jupiter's mass, radius, distance in 4 studies and a test; `RS = 2*G*MS/C**2` in 4; `COLUMNS`, `X_T` in 4 | |
| Boilerplate | `sys.path.insert(0, …)` 99 times in 78 files; the `folder = os.path.join(LOG_DIR, …, datetime.now()…)` / `summary.log` writer in most studies; `Pool(8)` (once `Pool(9)`) hard-coded 18 times | |

- **Why it matters:** the Moon-fit pipeline is the measuring instrument for the Part 3 and Part 4 headline numbers,
  and it exists in three hand-written variants. A fix to one (for example the stretch parameters added in
  `lapse_moon.grTrack`) does not reach the others, so `de_sitter.py`'s numbers and `lapse_moon.py`'s are not
  guaranteed to be the same measurement.
- **Fix:** one `engine/moonfit.py` (or `studies/common/moonfit.py`) with `samples`, `harmonic`, `grTrack`, `fit`;
  one `bend(calc, start, direction, until)` in the engine; a `holeFall` module shared by the black- and white-hole
  studies.
- **Severity:** minor each; major taken together for the Moon fit.

### 2.3 The speed of light is patched at run time, three ways (minor, fragile)

- `studies/lapse_moon.py:125-133` and `studies/carried_bodies.py:36-44`: `setC(scale)` walks `sys.modules` and
  assigns `m.C` on every `engine.*` module and `__main__`.
- `studies/de_sitter.py:50-51`: `split.C = flow.C = lo.C = C*scale`, three named modules.
- **What is wrong:** it works only because every engine function reads the module global `C` at call time. Any value
  computed from `C` at import time, any default argument, any object built before `setC`, and any helper module whose
  name does not start with `engine.` (for example `turning_eikonal`, `multi_body_pn`, `cross_terms`, each of which
  holds its own copy of `C` from `from engine.constants import *`) keeps the old value. The two `sys.modules` copies
  already differ in which names they patch.
- **Why it matters:** "differenced" runs (the model at c less the model at 1000 c) are how the Moon and binary
  results remove Newtonian error. A future module-level constant in the engine would corrupt them with no error.
  I found no present case of a stale `C` (checked: no module-level assignment in `engine/` uses `C`), so this is a
  risk, not a bug.
- **Fix:** pass `c` to the spacetime (`Spacetime(c=C)`), or put the constant behind `engine.constants.light()` with a
  context manager `with lightSpeed(scale): …`, and assert in `setC` that the patched set equals the set of loaded
  modules that have a `C`.

### 2.4 Dead and orphaned code

**Studies no page names and nothing imports** (they still run; they are not broken):

| File | Lines | What it is |
| --- | --- | --- |
| `descents.py`, `light.py`, `orbits.py`, `two_bodies.py`, `cli.py` | 228, 403, 140, 58, 48 | the old command-line studies with a `STUDIES` dictionary; `light.py:355-385` ends in commented-out result dumps |
| `gr_comparison.py` | 91 | superseded by `four_tests.py` and `kerr_comparison.py` |
| `two_body_between.py`, `flow_lines.py`, `light_echo.py` | 139, 64, 164 | early explorations |
| `hawking_stretch.py` | 150 | "a hunch, not for the docs" |
| `flow_field_equations.py` | 144 | a 50-minute sympy derivation named by no page; its docstring says it is where the J = 0 rules' post-Newtonian pieces come from, which is a claim the pages make |
| `two_body_escapes.py` | 124 | no page uses its run; kept alive by `writeViewerFiles` (2.1) |
| `compare_second_order.py`, `compare_step_size.py`, `momentum_step.py` | 171, 109, 168 | library and test fixtures in practice |

About 2,200 of the studies' 14,700 lines. **Fix:** move the first four rows to `studies/old/` (or delete; git keeps
them), and either cite `flow_field_equations.py` on One Potential or the Conclusion, where its result is used, or say
it is unpublished. Severity: minor. `flow_field_equations.py` not being cited is closer to major if a page relies on
its result: I did not trace that; area 4 should.

**Engine names defined and never used** (scan: `notes/review/scratch/area6b/dead.py`): `ProperDuration`
(`engine/flow.py:57`), `writeScalarFrames` (`engine/background_frames.py:155`), `accelerationOf`
(`engine/carried.py:48`), `onAxis` (`engine/wave_source.py:191`), and `RV`, `MINUTE`, `HOUR`, `N_PER_SECOND`,
`N_PER_HOUR` in `engine/constants.py`. Minor.

**Superseded but still live:** `engine/background_frames.py` (286 lines) is the old background format; `gravWaveAcross`
is the only published run that still uses it, and `scripts/convert_backgrounds.py` is a one-off migration from it.
The first-order step and `step='velocity'` are kept "for comparison" and are exercised by tests. `makeCalculator`'s
old names (`NewSpecialFlowCalculator`, …) exist for old logs.

**Stale docstrings** (minor, but they are what a reader follows to reproduce a run):

- `studies/horizon_peeling.py:2` — "a hunch, not for the docs". It is the only study behind Part 6. Fix: "the Part 6
  page (docs/part6/index.md): …".
- `studies/black_holes.py:18` — "the astronaut of the write-up's Part 2". The probe is in Part 1. Fix: "of the Black
  Holes page".
- `studies/four_tests.py:30` — "mercury: about 10 minutes at the default step". The published run's own log says
  2561 s (43 min) (`docs/runs/mercuryCentury/checks.log:1`), and the page's table says 12 min for a finer step than
  the published run used, so one of the three is from a different machine or code version.
- `studies/lapse_moon.py` docstring — "the model's track is run at 60 and 30 s steps"; the page's runs use
  `order=4` at 120 and 60 s, which the docstring gives only as an option. The page's own *The code:* line says so, so
  this is recoverable, but the exact command line for the page's table (which models string, which steps) is in no
  file. Fix: put the command in the docstring.

### 2.5 Reproducing published runs from their docstrings (checked by rerunning)

Method: run the docstring's `run:` line under `perl -e 'alarm 900; …'`, then compare the new folder with
`docs/runs/<name>/` file by file with date-times stripped (`notes/review/scratch/area6b/compare_run.py`; csv cells
compared as numbers, logs as text). Nothing was published.

| Published run | Study, command | Wall (loaded machine) | Result |
| --- | --- | --- | --- |
| `blackHoles` (2026-11-25) | `python3 studies/black_holes.py` | 15 s | **Identical**: 186 of 189 files; the 3 that differ are the `.config.json` files, by the absolute `path` lines `publish_run.py` strips |
| `horizonPeeling` | `python3 studies/horizon_peeling.py` | 23 s | **Identical**: 15 of 16, same exception |
| `redshift` (2026-11-26) | `python3 studies/redshift_pulses.py` | 20 s | **Identical**: 23 of 24, same exception |
| `hollowSphere` (2026-11-26) | `python3 studies/hollow_sphere.py` | 442 s | **Identical**: 29 of 31, same exception |
| `part1` (2026-11-13) | `python3 studies/part1_examples.py` | 43 s | **Does not reproduce**: 19 of 55 files differ. `bend4_flow`: 57.47° → 57.48°; `orbit_flow`: six orbits in 0.1256 s → 0.1258 s; `radar.csv` cells differ by up to 9%; the backgrounds file has a newer layout |
| `multiBodyPN` (2026-11-15) | `python3 studies/multi_body_pn.py` | 821 s | **The player's data reproduces; the summary does not quite.** `lunar_range.csv` is identical. `summary.log`'s light-past-Jupiter rows moved in the fifth figure (407.805 → 407.753 µas at 1 radius, 76.826 → 76.818 at 1000). The Curved Space page takes its Jupiter numbers from `lapse_two_bodies.py`, not from here |
| `multiBodyClocks` (2026-11-15) | `python3 studies/multi_body_clocks.py` | 279 s | **The player's data reproduces.** All csvs identical; one `summary.log` line differs at rounding level (the potential flow's signal count against GR, −1.998e-15 → −2.442e-15, both "agrees, to the rounding of the arithmetic") |
| `gravWave` (2026-11-13) | `python3 studies/grav_wave.py` | 46 s | **The player's data reproduces.** All six path csvs identical; three `checks.log` residuals of order 1e-15 differ in the third figure; the study still writes old-format `background_*.csv` frames and names them in its logs, which `publish_run.py` strips |

- **F2.5a (good).** Eight published runs rerun, seven reproduce their players' data exactly. The runs are fully deterministic: no random seeds, no time-dependent output beyond file
  names, and the docstring run line is sufficient. This is better than most research code.
- **F2.5b (minor) — `docs/runs/part1` is stale and misfiled.** `docs/appendix-a/results.md:64-76` lists it under
  "Other published runs … not in the current pages. They were made with earlier versions of the code, so their numbers
  may differ from the pages'". It is embedded at `docs/part1/tests/bending.md:57` and `docs/part1/tests/shapiro.md:77`.
  The captions' numbers (57° against 14°, 2.032 ms, 2.220 ms, 189 µs, 176 µs, 113 µs) still agree with a fresh run at
  the precision quoted, so no claim is wrong. Why it matters: the page shows a reader data that the current code does
  not produce, and the appendix tells them it is not on a page. Fix: rerun `part1_examples.py`, republish, and move
  the row into "Runs in the pages" (two rows: Bending, Shapiro).
- **F2.5c (minor) — three embedded runs are missing from `results.md`:** `curlRegions`
  (`appendix-b/step-and-geodesic.md`), `frameDragging` (`part4/spinning-bodies.md`), `seams` (`part2/seams.md`, 127
  files). Fix: add rows.
- **F2.5d (minor) — published names that the default would not give.** `publish_run.py` names the folder from the run
  folder's name up to the first `_`. `strongOrbit`, `mercuryCentury`, `lapseMoonResiduals`, `curlRegions`, `seams`,
  `eccentricBodies`, `frameDragging` were published with a hand-given name, or from a folder whose study name differs
  (`four_tests.py orbit` writes `logs/fourTests/…`). The name used is recorded nowhere but the folder. Fix: have each
  study's docstring end with its exact publish line, as `black_holes.py` does, including the name.
- **F2.5e (minor) — the published Mercury log calls the Sun a white hole.** `studies/four_tests.py:383` writes
  `BODY_LINES % 'white'`, so `docs/runs/mercuryCentury/perihelion_flow.log` reads "body 1: mass 1.989000e+30 kg … white".
  Presumably to stop the viewer drawing a horizon on a plot of arcseconds against years, but the run's preferences
  already set `showBodies: False`. A reader of the published log is told the wrong thing. Fix: write `black`.

- **F2.5f (minor) — nothing records the versions a run was made with.** `requirements.txt` lists `numpy` and `sympy`
  with no versions (this machine: Python 3.13.5, numpy 2.3.2, sympy 1.14.0), and no run's log records them or the git
  commit. The bit-for-bit agreement above holds on this machine with these versions; on another numpy it may hold only
  to rounding. Fix: `engine/logger.py` writes one line (`python`, `numpy`, commit) at the head of each `summary.log`,
  and the comparison of improvement 2 ignores that line.

### 2.6 Names and module boundaries

- **`engine/flow.py` (865 lines) holds five jobs:** the data classes (`Body`, `Particle`, `Config`), the end
  conditions (`Duration` … `MaxDistanceAndBelow`), the flow field of every combination rule
  (`flow`, `bodiesFlow`, `turningFlow`, `squaresFlow`, `flowDirection`, `carry`, `rayField`), the seam logic
  (`region`, `sideOf`, `seamStep`, `crossSeam`), and three integrators (`moveMomentum`, `moveFirstOrder`,
  `moveSecondOrder`). `Calculator.__init__` takes `direction`, `wave`, `combine`, `carried`, whose valid combinations
  are documented only in `docs/appendix-a/models.md` ("`combine='turning'` is only for two bodies … `'squares'` only
  for bodies at rest"). Fix: split into `bodies.py` (Body, Particle), `field.py` (a `FlowField` object per rule, with
  the validity checks raised as errors), `seams.py`, and leave the steppers in `flow.py`. Minor; large effort.
- **`engine/carried.py` (690 lines) mixes three models of different standing:** `CarriedSpacetime` (a model the site
  rejects), `CarriedBodies` (Part 4's first model) and `FreeFallPN` / `FreeFallTurning` / `ChiTable` (the final model,
  which is GR's 1PN metric re-sliced). The final model's class is named for what it is derived from, not what it is.
  Fix: `engine/one_potential.py` for `FreeFallTurning` and `ChiTable`, with a name such as `OnePotentialPN`.
- **Model selection by substring.** `studies/lapse_moon.py:84-118` builds the spacetime from tests such as
  `'no lapse' not in model`, `'chi' in model`, `"Einstein's space" in model`, `'from its body' in model`. A typo in a
  `models=` argument silently selects a different model (for example a misspelt `no lapse` gives the lapse). The model
  string is also the key in `tracks.npz` and the row label in `summary.log`, so the error would be invisible in the
  output. Fix: a dictionary of named models to keyword arguments, with an error for unknown names. **Severity: major
  for reproducibility of the Part 3 table**, since that table's rows are selected this way.
- **Unclear names:** `multi_body_pn.py` (the name suggests the post-Newtonian reference; it is the first lunar-ranging
  study and the Gauss-node library); `lapse_moon.py`, `lapse_moving.py`, `lapse_two_bodies.py` (none of the models
  they test has a lapse; the name is from an earlier idea); `two_body_tests.py` against `two_bodies.py` against
  `two_body_between.py`; `Particle.pt`, `p.q`; `Calculator.add` / `addSI` (velocity addition); logs written to
  `logs/multiBody/` and `logs/modelChecks/` by studies whose names give no hint of the folder (the docstrings do say).
- **Two classes named `Frame`** in `engine/backgrounds.py:87` and `engine/background_frames.py:201` with unrelated
  meanings.

---

## 3. Performance

### 3.1 The slowest studies

From the author's own logs: for each run folder, the time from the folder's date-time to its last file's
modification (`notes/review/scratch/area6b/durations.py`). These are wall times on the author's machine, most with 8
worker processes, so CPU time is several times larger.

| Study (as run) | Wall time | Behind |
| --- | --- | --- |
| `lapse_moon.py 90 differenced` | 34 min median over 27 runs; 65 min for the four-model, order-4 run of 2026-11-26 18:56 that matches the One Potential table; 2.4 h worst | Part 3 headline; Part 4 ("carried, flat") |
| `lunar_orbit.py` | 26 min to 2.2 h | "Other published runs"; imported by four studies |
| `de_sitter.py 90` | 30 min to 2 h per variant | Appendix B; the method One Potential cites |
| `eccentric_flow.py` | 1.7 h | Part 4, off circles |
| `cross_terms.py moon` | 54 min | Appendix B |
| `flow_field_equations.py` | 51 min | unreferenced |
| `carried_bodies.py` | 2 min median, 53 min worst | Part 4 |
| `four_tests.py mercury` | 43 min (2561 s in the published log) | Precession page |
| `conserved_quantities.py` | 37 min | Appendix B |
| `two_body_tests.py eikonal` / `eikonal-exact` | 30 min / 21 min | Potential Flow |
| `four_tests.py` (other parts) | 19–21 min | Part 1 tests |
| `binary_waves.py`, `binary_outgoing.py` | 2.5–20 min | Part 5 |

Bounded runs I timed (loaded machine): `black_holes.py` 15 s, `horizon_peeling.py` 23 s, `redshift_pulses.py` 20 s,
`part1_examples.py` 43 s, `hollow_sphere.py` 442 s (the published run's file times span about 75 s), the regression
suite 91 s, and generating all 52 diagrams in memory 128 s.

**F3.1 (major) — no headline study has a quick mode.** The brief's own limit is 900 s per run. A reviewer, or the
author after an engine change, cannot regenerate the One Potential table, the de Sitter result, the Mercury century
or the Potential Flow orbits within it. Fix: give each long study a `quick` argument (for `lapse_moon`: 10 days, GR
and the final model only, order 4, 240 and 120 s) whose expected numbers are recorded in the docstring and asserted in
a slow test tier (improvement 2).

### 3.2 Where the time goes

cProfile of `lapse_moon.py`'s inner loop (`MetricCalculator.move`, order 4, 120 s steps, 300 steps after one warm-up
step), one process, nothing written to `logs/`: `notes/review/scratch/area6b/profile_moon.py`, outputs
`profile_moon_*.txt`. Loaded machine, so compare the columns, not the seconds.

| Model | Setup before the first step | Per step | A 90-day run at 120 s (64,800 steps) |
| --- | --- | --- | --- |
| `turning, flat` (ray tables) | 15 s | 13 ms | 870 s |
| `GR` (`PostNewtonian`) | 0 s | 27 ms | 1,740 s |
| `GR in the turning time, chi, no lapse` (`FreeFallTurning`, the final model) | **310 s** | **125 ms** | **8,100 s** |

The One Potential table needs each model at two steps and, differenced, at two values of c: four runs a model, the
60 s ones twice as long. That is the 65 minutes on 8 workers.

Where the final model's 37.6 s (300 steps) went:

| Share | Where | Why |
| --- | --- | --- |
| 99.9% | `metric.py:603 step4` → `metric.py:125 force` → `metric.py:148 wideForce` | each Runge–Kutta step takes 4 forces; each force is an eighth-order centred difference of H, 16 evaluations of the spacetime (`19,200 / 1,200`); with the velocity's own evaluations, 77 calls of `Spacetime.parts` a step |
| 94% | `carried.py:569 parts3` (46,500 calls, two per `parts`) | the 1PN metric in the flow's time, built from scratch at each stencil point |
| 44% (31% its own time) | `carried.py:477 ChiTable.at` (139,500 calls, three per `parts3`) | a spline and Fourier lookup done with numpy on length-`m` arrays inside a Python call: `np.exp`, three `np.sum`, two `np.array` |
| 14% | `metric.py:408 terms` (the post-Newtonian sums) | the same code costs 67% of the plain GR model's step |
| 8% + 8% | `flow.py:101 turn` (793,200 calls), `flow.py:133 Body.at` (653,400 calls) | each body's place on its circle is recomputed for every term at every stencil point, though all 16 points of a stencil share one time |
| 4% | numpy scalar overheads (`np.array` 1.49 M calls, `np.sum` 418,500) | 2-vectors as numpy arrays |

For `turning, flat`, 82% is `flow.py:242 turningFlow` → `eikonal.py:81 accel` (the ray-table lookup).

**F3.2 (minor; the reason the headline study takes an hour).** The time is not in the physics but in differencing H
numerically with per-point Python calls. Three changes, in order of gain for effort:

1. **Cache the bodies' places per time.** Within one force evaluation all 16 stencil points share `t`. A one-entry
   cache on `(body, t)` in `Body.at` / `bodyVelocityAt` / `bodyAcceleration` removes most of the 1.4 M `turn` and `at`
   calls: about 15–20% for an hour's work, no change to any number.
2. **Evaluate a stencil as one array.** Give `Spacetime.parts` (and `ChiTable.at`, `PostNewtonian.terms`) a
   vectorised form taking the 16 points as a `(16, 2)` array. numpy's per-call overhead, which dominates on 2-vectors,
   is then paid once a force, not 16 times. A factor of 5–10 is realistic. `ChiTable.at` is the place to start: it
   is 44% of the step and is already array arithmetic inside.
3. **Use the gradients the code already has.** `ChiTable.at` returns chi's exact gradient, and the potential's
   gradient is closed-form, yet `force` differences H as a black box. An analytic `force` for `FreeFallTurning` would
   replace 16 evaluations by one or two. This changes results at the level of the differencing error, so it needs
   the tests of improvements 1, 2 and 5 first.

**F3.3 (minor) — the chi table is rebuilt in every worker for every job.** 310 s (loaded) before the first step of
the final model, against 15 s for the ray tables. `lapse_moon.run` builds the spacetime inside each pool job, so a
four-run model pays it four times, and a `quick` mode (F3.1) would be dominated by it. Fix: build it once in `main`
and pass it to the workers, or cache the table on disk keyed by its arguments (`rmin`, `rmax`, `radii`, `angles`,
`nodes`, the bodies).

**F3.4 (minor) — `Pool(8)` is hard-coded** in 18 places (`grep -n "Pool(" studies/*.py`), with "on 8 workers" in the
progress text (`lapse_moon.py:468`). On a machine with fewer cores, or with several studies running at once (as in
this review), it oversubscribes. Fix: `Pool(min(len(jobs), os.cpu_count()))` in one helper.

---

## 4. `scripts/`

Read, not run (`publish_run.py` never run; `draw_diagrams.py` imported and its diagram functions called in memory
only, writing nothing; `convert_backgrounds.py` read only).

### 4.1 `scripts/publish_run.py` (65 lines)

- **F4.1 (major, data loss) — the target is deleted before the source is checked.** `publish_run.py:26-31`:

  ```python
  run = os.path.abspath(run)
  name = name or os.path.basename(run).split('_')[0]
  target = os.path.join(RUNS, name)
  if os.path.exists(target):
    shutil.rmtree(target)
  ```

  - A run path that does not exist (a typo, or a relative path from the wrong folder) removes the published run, then
    `os.listdir(run)` raises. The site is left with a missing run.
  - `name` is not checked. `python3 scripts/publish_run.py logs/x/run .` makes `target` `docs/runs/.` and deletes
    every published run. An absolute `name` makes `os.path.join` return it unchanged, so
    `publish_run.py logs/x/run /some/path` deletes `/some/path`. `..` deletes `docs/`.
  - Publishing a folder that is itself the target (`publish_run.py docs/runs/gravWave`) deletes the source first.
  - Fix: check `os.path.isdir(run)` first; require `re.fullmatch(r'[A-Za-z0-9]+', name)`; copy into
    `target + '.new'`, then swap the folders. All of `docs/runs` is in git, so the loss is recoverable; hence major,
    not critical.
- **F4.2 (minor) — only `.config.json` is scrubbed of absolute paths.** `:48-55` removes `results[].path` and sets
  `selected` to `None`. Logs, `summary.log`, `.full.json` and `.prefs.json` are copied as they are. I grepped all of
  `docs/runs/` for `/Users/` and found nothing, so no path has leaked. But nothing stops a study from printing its
  folder into `summary.log` (most studies print "written to <absolute path>" to the terminal, one line away from
  writing it to a log). Fix: after copying, scan the target for the project root and the home folder and fail if
  either is found.
- **F4.3 (minor) — the default name is not the study's name.** `:27` takes the run folder's name up to the first `_`;
  for `logs/modelChecks/lapseMoon_90d_…` that is `lapseMoon`, and a later publish of a different `lapseMoon_*` run
  would overwrite it without notice. Fix: print what will be replaced and ask for the name when the target exists and
  came from a different run.
- **F4.4 (minor)** — `:32` opens every log without closing it; a `tracks.npz` or `progress.log` in the run folder would
  be published too (everything that is a file is copied). No size check; `docs/runs` is 46 MB.
- **F4.5 (minor) — nothing records what was published.** The published folder does not say which commit, which
  command line or which `logs/` folder it came from. Fix: write a `published.json` with the git commit, the study's
  `sys.argv` (the study would have to log it) and the date. This is the cheapest fix for F2.5b–d.

### 4.2 `scripts/draw_diagrams.py` (2,372 lines)

- **Checked by running in memory:** all 52 diagrams in `DIAGRAMS` render without error and each equals its file on
  disk byte for byte; every `.svg` under `docs/` (52) is drawn by the script and used by a page
  (`notes/review/scratch/area6b/check_diagrams.py`). No orphan images, no hand-edited images.
- **F4.6 (minor) — a mistyped diagram name does nothing.** `:2359` skips names not asked for; a name not in
  `DIAGRAMS` writes nothing and prints nothing. Fix: `sys.exit` listing unknown names.
- **F4.7 (minor) — `poly` returns a list where every other shape helper returns a tuple** (`:60-62`). A caller must
  write `shapes += poly(…)` but `shapes.append(line(…))`. `shapes.append(poly(…))` raises `ValueError` only at
  render time, from `Drawing.shape` (`:2336`), with a message that is the shape, not the diagram. Fix: return the
  tuple and let callers append, or have `svg()` flatten nested lists.
- **F4.8 (minor) — a zero-length arrow divides by zero** (`:2262-2263`, `n = math.hypot(…)`, `ux = (x2 - x1)/n`).
  `inflow` (`:76-88`) guards against `r` small, so no present diagram hits it.
- **F4.9 (minor) — the SVG's `<title>` is the diagram's key** (`:2365`, `svg(W, H, shapes, name)`), for example
  `<title>spinswirl</title>` with `role="img"`. A screen reader that reads the SVG's own title gets a code name. The
  pages' alt text covers the normal case. Fix: a one-line title per diagram.
- **F4.10 (minor) — slow for what it does.** Drawing all 52 took 128 s (loaded machine); the cost is the handful of
  diagrams that trace real flows (`twoCentre`, `tracePath`, the seam diagrams, which import the engine). Drawing one
  named diagram is quick. Not worth changing.
- **F4.11 (minor) — the docstring's output folders are out of date** (`:11-12` names three folders; `FOLDER` at
  `:2213` maps to Parts 1–6 and Appendix A). The 2,372 lines are one file of 60 functions with pixel coordinates;
  splitting by Part would make a diagram easier to find, at no other gain.

### 4.3 `scripts/convert_backgrounds.py` (119 lines)

A one-off migration from the old frames format. Only `gravWaveAcross` still has `background frames:` lines, and the
docstring says such runs cannot be converted, so the script has no remaining work.

- **F4.12 (minor) — frames are deleted even when the log was not rewritten.** `:107-113`: the log is rewritten with
  `text.replace('background frames: %s\n' % key, …)`, where `key` was stripped (`:59`). If the log's line had trailing
  spaces or `\r\n`, the replace changes nothing, the write succeeds, and `:111-113` then deletes the frames files the
  log still names. Fix: delete only if the replacement changed the text.
- **F4.13 (minor) — moving, spinning or non-default flows are rebuilt as something else.** `BODY` (`:25`) reads mass,
  place and black/white only; `calcFor` (`:36-49`) ignores a body's velocity, `circling` and `spin`, and maps any
  `flow direction:` line it does not recognise to `direction=None`, the default potential flow. A log from
  `direction='nearest'` or a moving body would be converted to a background of a different flow, without a message.
  Fix: return `None` (and say so) unless the direction line is one of the three recognised and the log has no
  `velocity`/`spin`.
- **Recommendation:** delete the script, or move it to `scripts/old/`, once `gravWaveAcross` is republished from a
  study that writes a backgrounds file.

---

## 5. The browser viewer

`web/viewer.js` (1,577 lines) and `web/index.html` (168 lines), read in part: file reading and parsing, `loadRun`,
the view, path drawing, the backgrounds decoder and sampler, the replay, and `setup`. Not read closely: the legend
boxes, hover text, the field arrows' drawing. Not run in a browser.

- **The copy matches.** `diff -q web/viewer.js docs/viewer/viewer.js` and the same for `index.html`: no difference.
  `docs/viewer/` is git-ignored and made in CI by `cp -r web docs/viewer` (`.github/workflows/pages.yml`).
  - **F5.1 (minor) — the local copy is made by hand and nothing checks it.** A local `mkdocs build` or `serve` shows
    whatever `docs/viewer/` was last copied. It can go stale after an edit to `web/` (the two `viewer.js` files had
    different modification times, 10:51 and 11:02 today, though the same content). Fix: a `hooks:` entry in
    `mkdocs.yml` that copies `web/` on build, used by CI as well, so there is one mechanism.
  - Note for whoever touches CI: `cp -r web docs/viewer` nests (`docs/viewer/web/`) if `docs/viewer` already exists.
    It does not in a fresh checkout, so CI is correct today.
- **F5.2 (minor, likely real) — dropping several files loses all but the first.** `viewer.js:1557-1575`,
  `droppedFiles`: the loop `for (const item of transfer.items)` calls `item.webkitGetAsEntry()` after an `await` on
  the previous item. A drop's `DataTransfer` items are only valid during the event dispatch; after the first `await`
  the remaining `webkitGetAsEntry()` calls return `null` in Chrome and Firefox. Dropping one folder works (one item).
  Dropping a selection of csv and log files reads only the first. Fix: collect the entries first,
  `const entries = [...transfer.items].map(i => i.webkitGetAsEntry && i.webkitGetAsEntry()).filter(Boolean);`, then
  walk them. Confidence: medium-high from the platform's documented behaviour; not tested here.
- **F5.3 (minor) — one empty or header-less csv aborts the whole run.** `viewer.js:63-72`, `parseCsv`: with no lines,
  `lines[0].split` throws; `loadRun`'s single `try` (`:188-231`) then reports "could not open the run" and shows
  nothing, although the other results were read. Fix: return an empty table when `lines.length === 0`, and wrap each
  result's parse so one bad file is skipped with a message.
- **F5.4 (minor) — `parseCsv` splits on every comma** (`:69`), so a quoted cell containing a comma shifts the columns.
  The studies do not write quoted cells; a column name such as `advance (arcsec)` is fine. Fragile only for
  hand-made files.
- **F5.5 (minor, performance) — the replay rescans every row of every result on every frame.** `timeRange` (`:1126`)
  loops over all of a path's times; `segments()` (`:1133`) calls it for every visible result; `replayRange()`,
  `currentSegment()` and `drawUntil()` each call `segments()`, and `drawUntil` is called once per result per draw
  (`:398`). In "in turn" mode that is (results)² × rows per frame; `blackHoles` has about 90 results. `drawPath` with
  graduated orbits also rescans the path from the start each frame to find the current orbit (`:461`). Fix: cache
  `timeRange` on the result when it is loaded, and compute `segments()` once per `draw()`.
- **F5.6 (minor) — a grid of one column or one row is read out of range.** `frameSample` (`:158-175`):
  `i0 = Math.min(Math.floor(fx), xs.length - 2)` is −1 when `xs.length` is 1, and `at()` then indexes before the
  array. Old-format frames only; no published run has such a grid.
- **F5.7 (minor) — `?run=` accepts any URL.** `viewer.js:1498-1501` resolves the parameter against the page and
  fetches it, so `viewer/index.html?run=https://elsewhere/x.full.json` loads another site's data into the project's
  page (subject to that site's CORS headers). I checked every `innerHTML` in the file (`:1291-1296`, `:1401`,
  `:1408`): each is a fixed icon or an empty string, and run-supplied text goes through `textContent`, `new Option`
  and the canvas. So this is not a script-injection hole, only a way to show foreign content under the site's
  address. Fix: refuse a `run` whose origin differs from `location.origin`.
- **Things I looked for and did not find:** the orbit counter's angle unwrapping (`:507`) is correct for negative
  differences; the int16 decode (`:689-698`) handles the sign and the "no value" code; `ticks()` cannot loop forever
  on a zero span (the step becomes NaN and the loop ends); `fit()` pads a zero-width range.

---

## 6. Suggested improvements, ranked by value for effort

| # | Change | File(s) | Sketch | Effort | Value |
| --- | --- | --- | --- | --- | --- |
| 1 | **Guard the exact binary result** | `tests/test_regression.py`, `studies/binary_regularized.py` | In `FieldEquations` (sympy): `from studies import binary_regularized as b`; `regularized(lines)` only appends text to `lines` today, so first make it also return `A` for each case; then `assertEqual(sympy.simplify(A - (-3 + eta)), 0)`, and the same for `-3 + 5*eta` without the moving potentials. If `regularized` only prints, first make it return `A`. | 30 min | The Part 4 headline, exact, a few seconds |
| 2 | **Pin each short study's `summary.log`** | new `tests/test_published.py`, `run_regression.sh` | For `black_holes`, `horizon_peeling`, `redshift_pulses`, `hollow_sphere`, `binary_regularized`, `frame_dragging`, `kerr_comparison`: run `main()` with `LOG_DIR` pointed at a temp folder, strip date-times, and compare `summary.log` (or `checks.log`) with `docs/runs/<name>/…` line for line. `notes/review/scratch/area6b/compare_run.py` already does the comparison. Run as `./run_regression.sh --published` (a few minutes), not in the 20 s tier. | 2–3 h | Turns 7 "None" rows of 1.3 into "Guarded", and catches a stale published run (F2.5b) automatically |
| 3 | **Make `publish_run.py` safe** | `scripts/publish_run.py:25-31` | `if not os.path.isdir(run): sys.exit(…)`; `if not re.fullmatch(r'[A-Za-z0-9]+', name): sys.exit(…)`; copy to `target + '.new'`, then `shutil.rmtree(target)` and `os.rename`. Then scan the new folder for `ROOT` and `os.path.expanduser('~')` and fail if found. Write `published.json` (git commit, source folder, date). | 30 min | Removes the data-loss path; records provenance |
| 4 | **Republish `part1` and fix `results.md`** | `docs/runs/part1`; `docs/appendix-a/results.md:64-76` | Rerun `part1_examples.py`, publish, check the two captions. Move `part1` into "Runs in the pages" (Bending, Shapiro); add rows for `curlRegions`, `frameDragging`, `seams`. `multiBodyPN`, `multiBodyClocks`, `gravWave` can stay (their data reproduces), or be republished for tidy summaries. | 30 min | Pages show what the code produces |
| 5 | **A one-step smoke test of the final model and the untested engine classes** | `tests/test_regression.py` | `calc = MetricCalculator(FreeFallTurning(bodies(), lapse=False, chi=1, jacobi=0.0), order=4)`; step a Moon for a day at 120 s and at 60 s; assert the two ends differ by the fourth-order ratio, and that the acceleration at the start equals `PostNewtonian`'s to the model's stated order. Same pattern, a few steps each: `CarriedBodies` (momentum of an equal pair stays zero), `WaveSpacetime('flow')` against `'tt'` (a round trip), `engine.radiation.Binary` (power against `peters`), `shapiroDelay` against its weak-field formula. | half a day | Every engine module touched by at least one test |
| 6 | **Quick modes for the long studies** | `studies/lapse_moon.py`, `de_sitter.py`, `four_tests.py`, `two_body_tests.py`, `carried_bodies.py`, `binary_inspiral.py` | A `quick` argument choosing a 10-day (or one-orbit) case with two models; the expected `k` and residual written in the docstring; asserted by the `--published` tier of improvement 2. | 1 day | The Part 3 and Part 5 headlines become checkable in minutes |
| 7 | **Name the models, don't parse them** | `studies/lapse_moon.py:84-118` | `MODELS = {'one potential': dict(cls=FreeFallTurning, lapse=False, chi=1, jacobi=0.0), …}`; `spacetime(name)` raises `KeyError` with the list on an unknown name. Put the page's exact command in the docstring. | 1–2 h | Removes the silent wrong-model risk from the Part 3 table |
| 8 | **Move the shared helpers out of studies** | `studies/two_body_escapes.py` → `engine/logger.py` (`writeViewerFiles`); `compare_second_order.py` → `engine/run.py` (`orbit`, `precession`, `growth`); `multi_body_pn.py` → new `engine/measure.py` (`NODES`, `WEIGHTS`, `roundTrip`, `radar`, `bend`) | Move, leave `from engine.x import y` re-exports behind, then update importers at leisure. Replace the ten copies of `bend` with the one. | half a day | Studies become independent records; removes the largest duplication |
| 9 | **One Moon-fit module** | new `engine/moonfit.py` from `lapse_moon.py:211-345`; used by `de_sitter.py`, `lunar_orbit.py`, `flow_sign.py`, `cross_terms.py` | `samples`, `harmonic`, `grTrack`, `fit`, with a test that GR fitted to GR gives `k = 0` and the floor residual on a 10-day case. | 1 day | One measuring instrument for Parts 3 and 4 |
| 10 | **Replace `setC`** | `engine/constants.py`, `studies/lapse_moon.py:125`, `carried_bodies.py:36`, `de_sitter.py:50` | `Spacetime.__init__(…, c=C)` and `self.c` in the engine's formulae; or one `engine.constants.setLight(scale)` that patches and then asserts every loaded module with a `C` was reached. | half a day to 2 days | Removes a silent-failure mode from every differenced run |
| 11 | **Fix the viewer's drop, empty-csv and replay-scan issues** | `web/viewer.js:1557`, `:63`, `:1126` | As F5.2, F5.3, F5.5. | 1–2 h | Robustness for readers who open their own runs |
| 12 | **Retire the orphans and fix stale docstrings** | `studies/descents.py`, `light.py`, `orbits.py`, `two_bodies.py`, `cli.py`, `gr_comparison.py`, `two_body_between.py`, `light_echo.py`, `flow_lines.py`; `horizon_peeling.py:2`, `black_holes.py:18`, `four_tests.py:30,383`; `scripts/convert_backgrounds.py`; the five unused engine names | Move to `studies/old/` or delete; edit four docstring lines; write `black` for the Sun. | 1 h | About 2,000 fewer lines for a reader to wonder about |
| 13 | **Copy the viewer with a MkDocs hook** | `mkdocs.yml`, new `scripts/mkdocs_hooks.py`, `.github/workflows/pages.yml` | `def on_pre_build(config): shutil.copytree('web', 'docs/viewer', dirs_exist_ok=True)`; drop the `cp` step from CI. | 20 min | Local builds can't show a stale viewer |
| 14 | **Split `engine/flow.py` and `engine/carried.py`** | `engine/` | As 2.6. | 2–3 days | Readability; do it last, after the tests of 1, 2 and 5 exist to protect it |

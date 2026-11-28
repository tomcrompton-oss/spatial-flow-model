# Review summary: the Spatial Flow Model, cold

Written last, 27 November 2026, by Claude Fable 5.2 from the nine area reports in this folder. It is a first check, not
a substitute for review by a physicist who works in general relativity.

## How the review was done

- **Thirteen reviewers, one per area.** Areas 4, 5 and 6 were split by Part; their part files are `04a`–`04c`,
  `05a`–`05b` and `06a`–`06b`, with a short index file for each area.
- **Claims:** 709 collected in `claims.csv`: 539 supported, 108 overstated, 34 contradicted, 28 unsupported. 191 were
  checked by rerunning a study or by an independent calculation, 518 by reading logs and code.
- **What I checked myself.** Each finding below is marked:
  - **[rerun]** I reran the check;
  - **[read]** I confirmed it against the page or code;
  - **[reviewer]** it rests on the reviewer's own run or derivation, which I did not repeat.
- **Limits.**
  - The machine was heavily loaded throughout, so several bounded runs hit their time limit.
  - No study longer than about 15 minutes was rerun: `lapse_moon`, `de_sitter`, `four_tests shapiro`,
    `eccentric_flow`, `two_body_tests` and `carried_bodies` were assessed from existing logs.
  - Nothing in `docs/`, `engine/`, `studies/`, `scripts/`, `web/`, `tests/` or `mkdocs.yml` was edited. Reruns wrote
    new folders under `logs/` and `tests/logs/`.

## The ten most important findings

### 1. The Moon test's general-relativity comparator has a wrong-sign term (critical)

- **Where:** `studies/lapse_moon.py:275`, in `eihParticle`: `0.5*(-d @ ab)`. `studies/cross_terms.py:64` has
  `+0.5*(d @ ab)` with the same `d`, which is the standard Einstein–Infeld–Hoffmann sign. **[read]**
- **Effect [reviewer]:** refitting the published tracks with the standard sign:

  | Track | Published | Standard sign |
  | --- | --- | --- |
  | General relativity check | k +0.019, 2.9 cm | k −0.0007, 0.5 mm |
  | One potential | k +0.011, 3.6 cm | k −0.009, 2.65 cm |
  | Turning flow, flat | k +0.49, 0.26 m | k +0.47, 0.28 m |

- **Why it matters:** the "floor of the method" the pages quote was this error. One potential still keeps the de
  Sitter turn to about 1%, but its 2.65 cm is about fifty times the corrected floor, and the cause was not found.
- **The fix:** correct the sign, rerun `lapse_moon.py`, and regenerate every Moon number: One Potential, the
  residuals player, and the Part 3, Part 4 and step-by-step scorecards. Then find what the 2.65 cm is.
- **Detail:** `05b-tests-parts3-6.md`, finding 1.

### 2. Part 2's curved-space model is not first post-Newtonian general relativity for a moving mass among several bodies (major)

- **Where:** `docs/part2/deriving-curved-space.md:54-68`, `curved-space.md:57-60`, `seams.md:18-20`,
  `part2/conclusion.md:45-46`, step 2.2 of `conclusion/step-by-step.md`.
- **What is wrong:** keeping the clocks' rate at exactly 1 at the next order needs a further shift of time (Part 3's
  chi), which turns the flow as well as slowing it. The page keeps only "very slightly slower".
- **Evidence [rerun]:** a 3,000 km/s particle between two bodies at rest, against `PostNewtonian`. The model's
  difference is 7.9 km then 8.7 km (never crossing the seam) and 13.5 km then 19.0 km (crossing) as the step halves.
  An exact re-slicing through the same engine falls four times per halving: 5.8 to 1.5 km, and 8.6 to 2.2 km.
- **Why no test caught it:** every curved-space test in Part 2 uses light, which does not see this term.
- **A second error it causes:** `seams.md:127-133` puts the particle rows' 8.7 km and 19 km down to "kilometres of
  noise from converting the starting velocity". They are this missing term. **[rerun]**
- **The fix:** say on the Part 2 pages that the model is general relativity to this order for light, clocks and a
  single body, and that masses moving among several bodies need Part 3's correction. Add a massive-particle test.
  Reword the Seams sentence.
- **Detail:** `05a-tests-parts1-2.md`, F1–F3.

### 3. From step 3.3 on, the passes are general relativity compared with itself (major)

- **"One potential" is two codes [reviewer].** In Part 3's tables, light runs in the J = 0 flow without its
  corrections. The Moon runs in `FreeFallTurning`, which is general relativity's harmonic metric re-timed. The
  uncorrected flow misses the Moon by about 97 km in an old log, and the page does not say so.
- **The circular binary [read].** `docs/part4/moving-with-its-own-space.md:62` says "the rows below it are computed in
  the model's own form". The docstring of `studies/binary_regularized.py` says each body moves "as a regularized
  geodesic of GR's harmonic 1PN metric". The "one potential = 1" column is Einstein–Infeld–Hoffmann divided by itself.
- **The label is dropped [read].** The page calls the step to the model's form "argued, not computed" once.
  `conclusion/step-by-step.md:21, 89` and `part4/conclusion.md:21` say "exactly", with no label.
- **`chi=1` is a body index, not a switch [read].** `engine/carried.py:524, 583` applies the correction only in that
  body's region. `appendix-a/models.md:67` describes it as a switch.
- **Why it matters:** this is what a referee would challenge first. The re-timing algebra itself checks out by hand
  (two reviewers), so the passes are sound as checks of a change of coordinates and of the simulator. They are not
  tests that could have failed on physics.
- **The fix:** say so plainly on One Potential and Moving With Its Own Space, keep "argued" wherever the result is
  quoted, and show the uncorrected flow's Moon result beside the corrected one.
- **Detail:** `04b-claims-parts3-4.md`, findings 2 and 5; `05b-tests-parts3-6.md`, findings 2 and 3.

### 4. The Hulse–Taylor "0.999991 of GR's" is not converged, not against the published value, and not a test of the model (major)

- **Where:** `docs/part5.md:146`, `conclusion/step-by-step.md:112`; `studies/binary_inspiral.py`.
- **What it is [reviewer]:** Runge–Kutta on hard-coded Einstein–Infeld–Hoffmann plus Burke–Thorne, compared with
  Peters and Mathews at the simulated orbit's own period (27,911 s, where the pulsar's is 27,907 s). No flow or engine
  is involved.
- **Not converged [reviewer, two independent reruns]:** at four step counts the ratio is 0.99996, 0.99996, 1.00002
  and 0.99999. Newton plus the reaction, which should give 1, gives 0.99990. The result is 1.0000 ± 0.0001.
- **Not the published comparison [reviewer]:** the page's −2.40343 × 10⁻¹² is 1.00033 of the published prediction,
  −2.40263 × 10⁻¹². The repo's G·M☉ is 3 × 10⁻⁴ high.
- **The orbit is eccentric** (e = 0.617), where Part 4 says the model's motion is "argued, not run".
- **The fix:** quote "1.0000 ± 0.0001 of Peters and Mathews' rate", say that the motion and the reaction are both
  general relativity's, and that the pass against the measurement (0.9983 ± 0.0016) stands.

### 5. Part 1's only example of its relativistic step is one where the step gives the wrong path (major)

- **Where:** `docs/part1/mechanics/special-relativistic.md:39-56` against
  `docs/appendix-b/step-and-geodesic.md:17-31`. **[read]**
- **What is wrong:** Part 1 shows light curving across a shear flow, ending at (0.75c, −0.14c), and calls it Thomas
  precession. Appendix B says the true path in that flow does not turn, ending at (1.00c, −0.80c), and that the
  simulator steps on momentum for that reason.
- **The fix:** change Part 1's example to a flow without swirl, or move Appendix B's correction into Part 1 as a
  note. Check or drop the "Thomas precession" identification, which no reviewer could verify.
- **Found independently by** areas 1, 2 and 3.

### 6. The light-past-Jupiter test depends on choices the page does not give (major)

- **Ray length [reviewer].** `studies/light_two_rays.py:37` defaults to 2 AU either side **[read]**; the published
  numbers are for 0.6 AU. The project's own 2 AU log puts one potential at −12.0 µas at 1 Jupiter radius, outside the
  page's bar of about 10 µas, where the page shows a pass at 4.1 µas. Whether that is physics or numerics is not
  known.
- **Sensitivity [reviewer].** The test cannot see the velocity-dependent field: 0.7 µas against a floor of 2–4 µas.
  In Part 2, "which general relativity makes 0.25 µas" is step noise: general relativity's own figure runs 0.2465,
  0.2526, 0.3895 across three steps.
- **The measurement [reviewer, web].** `docs/part3/one-potential.md:40` says Jupiter passed "within a few of its own
  radii". Fomalont and Kopeikin give 3.7 arcminutes, about 14 radii.
- **The fix:** state the ray length, resolve the 2 AU result, and correct the description.

### 7. Numbers on the pages with no run behind them, or contradicted by one (major)

- **`curved-space.md:124`:** "0.000592850 s, 0.27% longer" appears in no study, log or published run. **[read]**
- **`curved-space.md:129`:** "to 7 parts in 10⁸" could not be reproduced; the study's 120-second limit stalled every
  curved run under load. Unverified, not shown wrong. **[reviewer]**
- **`curved-space.md:9`:** "by less than a micrometre"; the study's log gives 25 µm. **[reviewer]**
- **`seams.md:153-161`:** the energy-by-distance table has no source. **[reviewer]**
- **`seams.md:85, 294, 326`:** "where the seam is put makes no difference to any path". For light at 45° the
  distance from general relativity's path goes 132, 99, 81, 62, 20 m as the seam moves. **[reviewer]**
- **`multiple-bodies.md:60-62`:** the 0.83 AU separation from Newton is put down to relativity without a test.
  **[reviewer]**
- **`appendix-b/clocks.md`:** the table mixes two versions of the code. A rerun gives 0.3305 where the page has
  0.667. **[reviewer]**
- **`appendix-a/simulator.md`:** "2 parts in 10¹⁰" reruns at 1.1 × 10⁻⁸, and "within 1 mm" at 1.76 mm.
  **[reviewer]**
- **`curving-the-turning-flow.md:40-42`:** the caption says the Sun's paths turn back two thirds of the way to the
  Earth; the published path ends at 0.333 AU. **[read]**
- **The Nordtvedt limit:** "under 10⁻⁴" on three Part 4 pages is not in the cited source, which has
  (4.4 ± 4.5) × 10⁻⁴. **[reviewer, web]**

### 8. "Exact Kerr" for spinning bodies is Kerr to first order in the spin, and the metric is already published (major)

- **Where:** `conclusion/step-by-step.md:126` ("step 4.2's equatorial orbits are exact Kerr's") **[read]**;
  `part4/spinning-bodies.md:61`; `conclusion/from-outside.md:82`.
- **What is right [reviewer]:** the swirl's factor and sign are the Lense–Thirring ones, and the part odd in the spin
  is converged at three step sizes.
- **What is overstated [reviewer]:** by sympy the model's metric equals Kerr at first order in the spin. Only the
  odd part is compared, the agreement is 0.9997 at spin 0.5, and the scorecard shows 1.0000.
- **Prior work [reviewer, from the abstract]:** this one-body spacetime is Baines, Berry, Simpson and Visser,
  "Painlevé–Gullstrand form of the Lense–Thirring spacetime" (arXiv:2006.14258). The site does not cite it. **[read]**
- **Related:** `KerrFlowCalculator` is first order, not second as `engine/flow.py:864` labels it, so Part 1's "2
  parts in 10⁵" and "2 in 10⁴" for the rotating hole are step error. Two reviewers measured this independently.

### 9. What Comes From Outside, and the step-by-step page, claim more is derived than is (major)

- **`from-outside.md` [reviewer]:**
  - "No swirl, by Frobenius" is wrong; the site's own spin swirl has curl.
  - Kelvin's theorem holds only at Newton's order.
  - Several "Yes" rows mean "it satisfies Einstein's equation", where the corrections were taken from the known
    metric.
  - "All of them but three" conflicts with the page's own "Partly" row.
  - "Every flat flow passes Newton" contradicts Part 2's scorecard.
- **`step-by-step.md:15, 64-66`:** curved space is attributed to Einstein's Hamiltonian constraint, with figures of
  13%, 82% and 10⁻¹⁰. The figures rerun correctly, but Parts 1–3 never mention a constraint.
- **"It is general relativity"** appears five times in Parts 3 and 4 without "to the first order beyond Newton".
- **"The same flow":** Part 2's conclusion and Curved Space say curved space changed nothing else, but the flow is
  slowed (`deriving-curved-space.md:61`; `slower=True` at `engine/metric.py:209`). **[read]**

### 10. The headline results have no automated check, and two code faults (major)

- **Coverage [reviewer]:** of 43 quoted result blocks, 3 are guarded, 14 partly and 26 not at all. No test touches
  `FreeFallTurning`, `engine/radiation.py` or the order-4 step. The regression suite itself passes: 34 tests.
- **`MetricCalculator.crossSeam` (`engine/metric.py:640-649`) [read]:** the kept energy includes the rest energy and
  the loop stops at 10⁻¹⁵ of it. A 1 km/s particle is changed by about 2 cm/s at a crossing. No published number
  looks affected. A six-line fix is in `scratch/area6a/t12_fix_and_tau.py`.
- **`scripts/publish_run.py:28` [read]:** it deletes the published run before reading the new one, so a mistyped
  path destroys the published copy.
- **The first three improvements to make:** a sympy test of the circular-binary result, pinning the short studies'
  summaries against `docs/runs/`, and making `publish_run.py` check before it deletes.

## Does the central claim hold, as written?

The claim: the model is general relativity to the first order beyond Newton, in the time kept by free-falling clocks.

- **As a statement about the final model, yes, with qualifications.** The final model's spacetime is general
  relativity's first post-Newtonian metric with the time changed. Two reviewers checked that algebra by hand, and the
  engine's `PostNewtonian` matches an independently written Einstein–Infeld–Hoffmann acceleration.
- **As a result the flow arrives at and the tests demonstrate, not yet.**
  - The Part 2 model is that metric for light only (finding 2).
  - The corrections of step 3.3 are taken from the known metric, and are never stated in Part 3.
  - The Moon test's evidence needs regenerating, and leaves 2.65 cm unexplained (finding 1).
  - The binary and Hulse–Taylor results do not test the model (findings 3 and 4).
  - One potential is built only for circles. Off circles, the eccentric flow is at Newton's order with the result
    largely built into how it is launched.
- **Part 1 is sound.** Every exact formula checks against independent integrals, and the published tables are
  consistent with the step's order.
- **"A new picture, not a new theory" is mostly kept.** The area 9 report lists nine sentences that read as "space
  really flows", with rewrites.
- **What looks new survives a bounded search.** No prior many-body first post-Newtonian metric in a unit-lapse,
  free-fall slicing was found in about 45 searches. One paper that could hide an equivalent was not readable
  (arXiv:1310.6666).
- **Confidence.** High on findings 1, 2, 5 and the code-side facts marked [read] or [rerun]. Medium on the sizes
  quoted from old logs (the 97 km Moon miss, the 2 AU Jupiter result). A physicist should check finding 2's
  derivation and the claim that the re-timing does not change the averaged motion of a body.

## What to fix before the Synopsis, Preface and Conclusion are written

**First, the results those pages will quote:**

1. Fix the sign in `lapse_moon.py`, rerun, and regenerate the Moon numbers everywhere.
2. Decide what Part 2's model is claimed to be, and add a massive-particle test.
3. Requote Hulse–Taylor, and label the circular binary "argued" wherever it appears.
4. Resolve the Jupiter test's dependence on ray length.
5. Give every number in finding 7 a run, or remove it.

**Then, the argument's shape:**

6. State step 3.3's corrections in Part 3, where they enter. Areas 1 and 3 both found that Part 4, Part 5 and the
   step-by-step page rely on them by name.
7. Fix Part 1's shear-flow example.
8. Rewrite Part 5 on the pattern of Parts 2–4. It has a leftover "[to be written up]" at line 51, "GR" fourteen
   times, about twenty undefined terms, and no opening or scorecard.
9. Move Seams to just before Part 2's conclusion and move its later sections to Appendix B. It is 36% of Part 2 and
   uses T = t + S/c² two pages before it is explained.
10. Bring the Hamiltonian constraint into Curved Space, or take it out of the step-by-step page.
11. Settle one sign and one symbol for the potential and for the flow's potential. Φ changes sign across pages, the
    flow's potential is S then φ, η means two things on one page, and `c` is both the seam's constant and the speed
    of light on Seams.

**Then, the edges:**

12. Add the missing prior work: Baines and others for step 4.2, Visser's heuristic derivation, Jaén and Molina,
    Natário's metric class, and Parikh and Wilczek for Part 6. Reword the Kerr no-flat-slicing claim at
    `appendix-c/prior-work.md:13`.
13. Point each measurement claim at its reference, and add the missing entries (`07-references.md` supplies the
    text).
14. Fix `bounce.svg`, which draws a mirror image where the text describes a film run backwards
    (`scripts/draw_diagrams.py:722`), and the player axis labels (`web/viewer.js:416`).
15. Bring `appendix-a/results.md` and `models.md` up to date with the runs on the pages.

**What the unwritten pages will need to say** (from areas 3 and 9): the Synopsis and Preface should state the claim
with its order and its slicing, say that from step 3.3 the model is general relativity's metric re-timed, and say
which results are run and which argued. The Conclusion's introduction should not use "exactly" for the binary or
"exact Kerr" for spin.

## The files

| File | Area |
| --- | --- |
| `01-reading-level.md` | Reading level |
| `02-readability.md` | Readability, diagrams, players, alt text |
| `03-flow.md` | Flow of the document |
| `04-every-claim.md`, `04a`–`04c` | Every claim |
| `05-every-test.md`, `05a`–`05b` | Every test |
| `06-simulator-code.md`, `06a`–`06b` | The simulator code |
| `07-references.md` | References |
| `08-prior-work.md` | Prior work |
| `09-anything-else.md` | Terminology, links, layout, honesty, scientific risk |
| `claims.csv` | Every claim from area 4 (`claims-a`, `-b`, `-c` merged) |
| `scratch/` | The reviewers' scripts and rerun output |

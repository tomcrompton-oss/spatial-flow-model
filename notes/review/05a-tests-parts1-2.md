# Area 5a: every test, Parts 1 and 2

Reviewer: Claude Fable 5.2, cold. Scope: `docs/part1/`, `docs/part2/`, the studies behind them, `engine/exact.py`,
`engine/kerr.py`, `engine/metric.py` (as comparator and as the Part 2 model), `notes/seam-investigation.md`.
Scratch scripts: `notes/review/scratch/area5a/`.

## Top findings

1. **F1 (major).** The Part 2 curved-space model is first-post-Newtonian general relativity for light, for clocks
   at rest and for one body, but **not for moving masses among two or more bodies**: with N = 1 the 1PN flow also
   changes direction (a further time shift S1, Part 3's chi), and Part 2's model and the Deriving Curved Space page
   keep only its change of speed. Rerun: a particle's path differs from 1PN GR by 7.7-16.5 km where flat space is
   off by 42 km, independent of the step; my exact re-slicing agrees to under 100 m and converges. Four pages say
   "it is general relativity to the first order" without the qualification.
2. **F2 (major).** Seams: the particle rows' "kilometres of noise from converting the starting velocity" is not
   noise; it is F1 (plus F3). The crossing rule itself is right for massive particles (shown here to 136 m,
   converging), so the page's conclusion stands on better evidence than it gives.
3. **F4/F5.** The crossing rule is exactly the covector transformation of momentum under T = t + S/c^2 (energy
   kept, momentum changed by E/c^2 times the jump in grad S). So it is right, "works on any boundary" is right, the
   moving-body condition is right, and "the space made is bookkeeping" follows, for the model read as GR re-sliced.
   The page argues these from residuals; the identity is not stated. Caveat: in flat space (before Curved Space)
   the two sides are not one spacetime, and there the rule is only a rule.
4. **F6/F7/F9 (minor, but they change how the scorecard reads).** Three tests pass for structural reasons: the
   redshift and the Earth/GPS clocks by construction, and lunar ranging (a two-way light time; no orbit) for any
   flow of the right speed whatever its direction (the study's own log has "along g" with curved space passing it
   exactly). Light past Jupiter is the only Part 2 test that needs "no swirl".
5. **F8/F12 (minor).** Two quoted precisions are the step's error: the rotating hole's "2 parts in 10^5" (the same
   with no spin, and converging at first order, not second), and light past Jupiter's "+0.35 / +0.25 uas" (the
   Sun-alone bend moves by 0.14 uas when the step changes; "which general relativity makes 0.25 uas" is false).

Part 1 is sound: Gullstrand-Painleve and Doran are used correctly, `engine/exact.py` is right formula by formula,
the comparisons are with exact GR at the path's own constants, and the tables converge at second order.

Not got to: the Part 1 mechanics pages line by line; `engine/two_centre.py`; the seam-space flux numbers; rerunning
`four_tests.py`, the hollow sphere, the clocks and the seam energy studies (read only). See the last section.

## My derivation check (Deriving Curved Space)

Script: `notes/review/scratch/area5a/derive_1pn.py` (sympy; pointwise algebra, 2D).

Start from the standard 1PN metric in harmonic gauge (Poisson and Will's form, the one `engine/metric.py`'s
`PostNewtonian` uses):

    g_tt = -c^2 + 2U + 2(psi - U^2)/c^2,   g_tj = -4 U_j/c^2,   g_jk = (1 + 2U/c^2) delta_jk

and put t = T - S(x,T)/c^2 (the page's T = t + S/c^2), with S = S0 + S1/c^2. Reading the result in the 3+1 form
`-N^2 c^2 dT^2 + gamma_ij (dx^i - u^i dT)(dx^j - u^j dT)`:

    N^2 = 1 + (|grad S0|^2 - 2U - 2 dS0/dT)/c^2
            + [ (|grad S0|^4 - 12 U |grad S0|^2 - 4U^2 - 8 psi - 32 U_j d_j S0)/4
                + 2 grad S0 . grad S1 - 2 dS1/dT ] / c^4                      (second line: with Bernoulli used)
    u^i  = -d_i S0 + [ (3U - |grad S0|^2/2) d_i S0 - d_i S1 + 4 U_i ] / c^2
    gamma_ij = (1 + 2U/c^2) delta_ij - d_i S0 d_j S0 / c^2 + O(c^-4)

What follows from these three lines:

1. **Newtonian order.** N = 1 needs `dS0/dT = |grad S0|^2/2 - U`: Bernoulli's equation with no constant (phi = -S0).
   For bodies at rest, `|grad S0|^2 = 2U`: the page's eikonal equation. Correct.
2. **Space.** `gamma = delta + (u^2 delta - u u)/c^2` with u^2 = 2U: the page's result. Correct, at O(c^-2), which
   is all 1PN needs of g_ij.
3. **The lapse at 1PN, bodies at rest.** With S0 alone, N^2 = 1 - (6U^2 + 2 psi)/c^4: the lapse is **not** 1 at the
   order g_00 is needed to (c^-4). N = 1 at this order needs a further term in the time, S1, with

       grad S0 . grad S1 = 3U^2 + psi          (bodies at rest)

   The flow is then `u^i = -(1 - 2U/c^2) d_i S0 - d_i S1/c^2`. Its speed is `|u|^2 = 2U(1 - U/c^2)` (for psi = 0),
   the page's "very slightly slower", which is right. But its **direction** is that of grad(S0 + S1/c^2), not of
   grad S0. For one body the two are the same (everything is radial). For two or more they differ by an angle of
   order U/c^2, because S1 is the integral of 3U^2/|grad S0| along each flow line and varies across the lines. In
   other words: S = S0 + S1/c^2 solves `|grad S|^2 = 2U(1 + 3U/c^2)`, a different eikonal equation, and the 1PN
   flow is `-(1 - 2U/c^2) grad S`, which is not parallel to the leading-order potential flow. (The contravariant
   flow is also no longer exactly a gradient: its curl is `2 grad U x grad S / c^2`.) This S1 is what Part 3 calls
   chi (`engine/carried.py` `ChiTable`: "D chi/DT = Q = c^4 (N^2 - 1)/2"), so the authors have it there; it is
   missing from Part 2's model and from this page.
4. **What the Part 2 model actually is.** `FlowSpacetime(flow, transverse='flow')` has N = 1,
   `u = -(1 - U/2c^2) grad S0`, and the gamma above. Against the exact re-slicing by S0 (N = 1 - 3U^2/c^4,
   `u = -(1 - 2U/c^2) grad S0`), g_TT and gamma agree, and g_Ti differs by `(3U/2c^2) d_i S0`. The gradient part
   of that is a further change of time (harmless); the rest, whose curl is `(3/2c^2) grad U x grad S0`, is a
   spurious "gravitomagnetic" term of order c^-3 in g_0i, the same order as the real 4U_j/c^3. So:
   - for **light**, **clocks at rest** and **one body**: the model is 1PN GR (the error is 1.5PN for light, zero for
     one body);
   - for a **moving mass among two or more bodies at rest**, it is **not** 1PN GR: the error in the force is of
     relative order (v u / c^2) sin(angle between g and the flow), a 1PN-sized term.
5. **Moving sources.** The general formulas show what else is needed and where: the vector potential enters the flow
   as `+4U_j/c^2` (a swirl; not a gradient) and the lapse condition through `-8 U_j d_j S0`; psi (the v^2, the
   body-body cross terms and the superpotential's d^2X/dt^2 term) enters only the lapse condition, i.e. S1; and
   Bernoulli's time derivative appears at Newtonian order. None of these is on this page, which is headed "for
   bodies held still", so that is consistent; Part 3 is where they are claimed.
6. **psi for bodies at rest.** The standard N-body 1PN g_00 has the cross term
   `-2 sum_a (G m_a / r_a) sum_{b != a} G m_b / r_ab / c^4` even with every velocity zero. The page's metric
   `-(1 - 2Phi/c^2 + 2Phi^2/c^4)` leaves it out. For bodies at rest it is a constant rescaling of each mass,
   `m_a -> m_a (1 - sum_b G m_b / r_ab c^2)`, so nothing measurable changes if the masses are the ones seen from
   far away, but (a) the page should say so, and (b) the engine's comparator `PostNewtonian` **does** include it
   while the model does not, which puts a 1PN-sized difference into every particle comparison between them (see
   the numerical check below). Also: a metric with bodies "held still" and no stresses holding them is not a
   solution of Einstein's equations at this order; the page could say "held still (whatever holds them is left
   out)", as Two Body Problem does in passing.

**Verdict on the page.** The algebra shown is right. The statement "general relativity for bodies at rest, with time
kept by clocks falling from rest far away, is exactly the potential flow with clocks slowed only by their speed
through space, and space stretched across the flow" is right at leading order in the flow and at O(c^-2) in space,
which is what light and clocks at rest need. It is not the whole 1PN metric: at the order moving masses need, the
flow is not the potential flow slowed down, it also changes direction (S1/chi), and the page's "At the next order,
the Phi^2 term makes the flow very slightly slower" hides that. Confidence: high (algebra by sympy, and confirmed
numerically below).

### Numerical confirmation (rerun, my own scripts)

Scripts: `notes/review/scratch/area5a/particle_1pn.py`, `particle_1pn_b.py`. Setup: `studies/seam_crossing.py`'s (two
solar masses 2 x 10^8 m apart, at rest; a particle at 3,000 km/s), each path compared with `PostNewtonian` from the
same start, with the same exact conversion of the starting velocity, `v_T = v_t/(1 + grad S0 . v_t/c^2)`. Four
spacetimes through the same `MetricCalculator`:

- **model**: the site's, `FlowSpacetime(flow, transverse='flow')`;
- **model + psi**: the same with PostNewtonian's cross term put in the lapse (isolates item 6 above);
- **exact + psi**: my re-slicing of the static 1PN metric by S0, `N = 1 - (3U^2 + psi)/c^4`,
  `u = -(1 - 2U/c^2) grad S0`, `gamma = (1 + 2U/c^2) delta - (1 - 2U/c^2) grad S0 grad S0/c^2`;
- **flat**: the potential flow in flat space.

Largest distance from general relativity's path (m), over about 6 x 10^8 m:

| Path | Step (s) | model | model + psi | exact + psi | flat |
| --- | --- | --- | --- | --- | --- |
| particle, never crossing the seam | 0.2 | 8,749 | | | 42,450 |
| | 0.1 | 8,934 | 7,722 | 368.5 | 42,630 |
| | 0.05 | 8,975 | 7,764 | 91.6 | |
| particle, across the seam | 0.1 | 20,670 | 16,250 | 565.7 | |
| | 0.05 | 21,110 | 16,690 | 136.1 | |

Reading:

- **exact + psi falls by 4 each time the step is halved** (368 -> 92, 566 -> 136): it is the step's error and goes to
  zero. So the comparison itself is clean to under 100 m; there is no "kilometres of noise from converting the
  starting velocity".
- **The model's 8.9 km and 21 km do not change with the step.** They are the model's own error: about 7.7 km (16.5
  km) from the flow's missing 1PN direction, and about 1.2 km (4.4 km) from the psi cross term the comparator has and
  the model has not. Flat space's error on the same path is 42 km, so the Part 2 curved-space model removes only
  about 80% of the first post-Newtonian error for a particle. It is not "general relativity to the first order beyond
  Newton" for moving masses.
- **Good news for the seam rule:** the exact re-slicing, crossing the engine's seam by the engine's `crossSeam`,
  matches general relativity to the step's error (136 m and falling as the step squared) for a massive particle.
  That is a much sharper confirmation of the crossing rule than the page's own 19 km.

Confidence: high. (Checked by rerunning; the 8.7 km of `seam_crossing.py` is reproduced to three figures.)

The same check for light (the 45-degree ray of `seam_crossing.py`, which crosses the seam): model 81 m at a 2 ms
step and 76 m at 1 ms (so it is the model's own error, as the page says); my exact re-slicing 8.4 m and 2.1 m
(falling as the step squared, to zero). So for light too the crossing rule is exact, and the page's "a few parts in
10^8, the model's own error at this order" is right; the error is of order (u/c)^3, from the same missing piece of
the flow, not (u/c)^4 as `seam_crossing.py`'s docstring says.

## Findings

Severity: critical / major / minor. "Rerun" means I ran it; "read" means I only read the page, study and log.

### F1 (major). The Part 2 curved-space model is not first-post-Newtonian GR for moving masses, and three pages say it is

- **Where:** `docs/part2/deriving-curved-space.md:54-56` ("At the next order, the Phi^2 term makes the flow very
  slightly slower") and `:66-68` ("is exactly the potential flow ..."); `docs/part2/curved-space.md:57-60` ("To the
  first order beyond Newton ... what comes out is exactly this"); `docs/part2/seams.md:18-20` ("the model *is*
  general relativity to the first order beyond Newton ... so a path's shape in space should be general
  relativity's exactly"); `docs/part2/conclusion.md:45-46` ("for bodies at rest, to the first order beyond Newton,
  it is general relativity"); `docs/conclusion/step-by-step.md` step 2.2; `engine/metric.py:33-37` and
  `FlowSpacetime.flow` (`slower`).
- **What is wrong:** see the derivation above, items 3 and 4. With N = 1 the 1PN flow is
  `-(1 - 2U/c^2) grad(S0 + S1/c^2)`, `grad S0 . grad S1 = 3U^2 (+ psi)`. The model keeps the right speed but the
  leading-order direction. For two or more bodies that leaves a spurious c^-3 term in g_0i, a first-post-Newtonian
  error in the motion of anything with mass. Rerun: 7.7 km of 42 km (never crossing) and 16.5 km (crossing), not
  step error.
- **Why it matters:** it is the central claim of Part 2, and it is true only for light, clocks at rest and one
  body. Every Part 2 test of the curved model happens to use light (lunar radar, Jupiter, the seam rays), so
  nothing on the pages fails; but the claim as written is wrong at the order claimed, and the seam page's
  explanation of its particle rows is wrong because of it (F2).
- **The fix:** on Deriving Curved Space, replace the "slightly slower" sentence with the full statement: N = 1 at
  this order needs a further small change of time, S1 (Part 3's chi), which slows the flow *and turns it slightly*;
  for one body it only slows it; for light, and for clocks at rest, it does not matter at this order, and those are
  what Part 2 tests; moving masses need it, and Part 3 adds it. Qualify the three "is general relativity"
  sentences the same way ("for light and for clocks", or "once Part 3's correction is added"). Optionally add the
  static chi to `FlowSpacetime` (Part 3's `ChiTable` already allows "a body ... at rest") and show a particle
  matching GR. Add a massive-particle test to Part 2 either way, since at present none exists.
- **Confidence:** high.

### F2 (major). Seams: the particle rows' "kilometres of noise from converting the starting velocity" is not noise

- **Where:** `docs/part2/seams.md:127-133` and `:183-184`; `notes/seam-investigation.md:51-57`;
  `studies/seam_crossing.py:127-129`.
- **What is wrong:** "the comparison itself has kilometres of noise, from converting the starting velocity between
  the two ways of setting clocks". The conversion is exact; with the exact re-slicing the same comparison is good
  to under 100 m and converges as the step squared (table above). The 8.7 km and 19 km are the model's 1PN error
  (F1) plus the comparator's psi term (F3).
- **Why it matters:** the page uses the never-crossing particle as the yardstick ("the one that crosses is within a
  few times the one that doesn't"), so its evidence that the rule is right for massive particles is weak: 19 km
  against 8.7 km, in a comparison whose error was misattributed. The rule *is* right (my exact re-slicing crosses
  the same seam by the same code to 136 m, converging), so the conclusion stands; the evidence and the explanation
  should be replaced.
- **The fix:** say the particle rows show the Part 2 model's own first-post-Newtonian error for moving masses, which
  is there with or without a crossing; and, better, add the exact re-slicing (a `Spacetime` like my `ExactPsi`, 20
  lines) to `seam_crossing.py` so the particle rows read "tens of metres, falling with the step", as the light rows
  do.
- **Confidence:** high (rerun).

### F3 (minor). The comparator `PostNewtonian` and the page's static metric differ by the body-body cross term

- **Where:** `docs/part2/deriving-curved-space.md:36-39`; `engine/metric.py:394,419` (`psi`'s `- others`).
- **What is wrong:** the page's g_00 is `-(1 - 2Phi/c^2 + 2Phi^2/c^4)`; the standard N-body 1PN g_00, and the
  engine's comparator, also have `-2 sum_a (GM_a/r_a) sum_{b != a} GM_b/r_ab /c^4`. For bodies at rest it is a
  constant rescaling of each mass (7 x 10^-6 for the seam studies' pair), so it is physically harmless, but it is a
  1PN-sized difference between model and comparator: 1.2 to 4.4 km in the particle comparisons. For light it is
  under a metre in 81.
- **The fix:** a sentence on the page ("each M is the mass seen from far away; general relativity's cross term
  between the bodies is a constant change of each mass, taken into M"), and either rescale the masses given to
  `PostNewtonian` in static comparisons or put psi in the model's lapse. Also say that whatever holds the bodies
  still is left out (its stresses would enter at this order).
- **Confidence:** high on the term; medium on how much the pages' printed numbers would change (light: not visibly).

### F4 (minor to major). The crossing rule is exact, and the page could say why instead of arguing from residuals

- **Where:** `docs/part2/seams.md:89-104`, `:205-237`, `:299-301`; `engine/metric.py:626-652`.
- **Judgment (the brief's question "is it right?"):** yes. Under T = t + S_k/c^2 the momentum is a covector:
  `p_T = p_t`, `P_i = p_i - p_t d_i S_k/c^2`. Between two regions `P(1) - P(0) = (E/c^2) grad(S_1 - S_0)`, E the
  conserved energy including rest energy. So the energy is kept, the momentum along the level sets of S_0 - S_1 is
  kept, and the change is along the flow's jump (`u = -grad S`). `crossSeam` keeps H and the momentum
  perpendicular to the jump and solves for the rest, which is the same thing (it must pick the right root; it
  starts Newton's method from the incoming value, which is the right one for small jumps). To lowest order
  `Delta w = -Delta u`, so v is kept, as the page says. For a moving boundary the engine keeps `H - V.p`; on a level
  set of the time difference carried at V that is exactly what the covector law gives (`phi_T = -V.grad phi`). So
  the three conditions in "What makes a seam" are right, and "works on any boundary when the body is at rest" is
  right (p_t is the same in both times and nothing depends on t).
- **What is wrong:** the page presents the rule as a physical argument ("the seam is at rest ... so the crosser's
  energy should be the same") checked by residuals of 3-130 m. It is a two-line identity, and saying so would make
  "the rule isn't special to seams" and "the space made is bookkeeping" follow by logic rather than by tables.
  Caveat to state: the identity holds between two slicings *of the same spacetime*. In Part 2's flat-space
  potential flow the two sides are not that (the model is not GR there), so there the rule is a rule, and the
  hollow sphere's 5.4% is flat space's error, not the rule's.
- **The fix:** add the identity (in words: "energy and momentum together are one object; changing the clock by
  S/c^2 adds E/c^2 times the slope of S to the momentum; across a seam the two sides' S differ, and that difference
  is the jump") to "The rule away from seams".
- **Confidence:** high.

### F5 (minor). "The space made is bookkeeping": follows, but from the re-slicing, not from the 6%

- **Where:** `docs/part2/seams.md:274-301`, `:311-318`.
- **Judgment:** the conclusion is right *for the curved-space model read as GR re-sliced*: the 4-geometry is smooth
  at the seam, the slicing `T = t + min(S_0, S_1)/c^2` has a crease (its extrinsic curvature has a delta function,
  K = -div u), and the "space made" is the expansion of a congruence of observers that starts there. That is a
  statement about a family of observers, not about matter or geometry. The page's two arguments (the amount changes
  6% when the seam is moved; one body has a seam for other observers) are good illustrations, and the second is
  exact (I checked `|grad S|^2 = 2GM/r` for `S = 2 sqrt(GM(r + n.x))` by hand, and the half-line).
- **What is missing:** (a) "no path changes at all" (`:293`) was shown for light only, to 20-130 m; with F1, a
  massive particle's path in the model *does* depend on where the seam is, at the model's 1PN error (the spurious
  term is built from whichever S0 the point is given). With the full 1PN flow it would not. (b) "No conservation law
  broken" (`:297-301`) is about test bodies; nothing is said about the field's own energy, which is fine at this
  order but should not be read as a general statement. (c) Taking the smaller S is the standard first-arrival
  ("viscosity") solution of the eikonal equation; naming it would tell a physicist the construction is unique given
  the constant, and that seams are its shocks. (d) `:287-290` "space was never conserved": in GR's terms the flow's
  convergence is the trace of the extrinsic curvature of the slices; worth one clause.
- **Confidence:** high on the judgment; (a) is inferred from F1, not run.

### F6 (minor). Lunar ranging in Part 2 is a two-way light-time test, blind to the flow's direction

- **Where:** `docs/part2/curved-space.md:6-24`, `:66-84`; `docs/part2/conclusion.md:36`;
  `studies/lapse_two_bodies.py:78-110`.
- **What it tests:** the two-way light time along a straight coordinate line to a mirror held at a fixed coordinate
  distance, the Sun at rest, less the Earth alone. No orbit is run. With N = 1 and space stretched across the flow,
  the light cone is isotropic to this order whatever the flow's direction, so the two-way time depends only on
  |u|. The study's own log shows it: "along g, N = 1, space from u: cos D +0.0096 m", identical to GR and to the
  potential flow. So this test confirms the stretch, and cannot tell a potential flow from any other flow of the
  right speed. Light past Jupiter (one-way) is the test that needs "no swirl" (along g with curved space: -1,129
  uas).
- **Why it matters:** the scorecard reads as if the potential flow with curved space were singled out by both
  tests. And "lunar laser ranging ✅ 0.0 mm" suggests the Moon's orbit was tested; it was not until Part 3 (and by
  F1 the Part 2 model would not pass an orbit test at 1PN).
- **The comparator and the limit:** fair. Model and GR share spatial coordinates, the round trip is taken at one
  place so the time shift cancels, and the Earth clock's rate is applied in both. Williams, Turyshev and Boggs
  (2004) is quoted correctly ((2.8 +- 4.1) mm in cos D). It is a limit on the *orbit's* cos D term; a light-time
  term of the same signature would be confounded with it, so using it here is reasonable but should be said. GR's
  own +9.6 mm is a coordinate artefact of the fixed-coordinate mirror, as the page says.
- **The fix:** call the test "the light-time part of lunar ranging"; add the along-g curved row to the scorecard or
  a sentence that this test fixes the stretch and Jupiter fixes the direction.
- **Confidence:** high (read; the isotropy is a two-line calculation).

### F7 (minor). The clocks test in Potential Flow passes by construction

- **Where:** `docs/part2/potential-flow.md:91-110`; `studies/multi_body_clocks.py`.
- **What is wrong:** "agrees, to the rounding of the arithmetic". A clock's rate in the model is
  `sqrt(1 - |v - u|^2/c^2)`; after the study removes the `u.v/c^2` part as a change of time (legitimate only
  because the flow has no swirl), what is left is `1 - (u^2/2 + v^2/2)/c^2` with `u^2 = 2 Phi` by definition. The
  test cannot fail for any flow whose speed is the escape speed and which has no swirl. It is a test that fails the
  vector sum, not a test the potential flow passes. Also, "GPS would notice within seconds" compares with a static
  Sun; the real Earth is in free fall, where the Sun's potential at the Earth cancels against the orbital motion
  and only its tide is seen, so the real constraint on such a cross term comes from comparing clocks round the
  Earth, and is weaker than the sentence suggests.
- **The fix:** say it is by construction ("the potential flow has general relativity's g_00 exactly, so clocks at
  rest must agree; the run confirms the code") and drop or soften the GPS sentence.
- **Confidence:** high on the first part, medium on the GPS remark.

### F8 (minor). Rotating Black Holes: the quoted precision is the step's, and the step converges at first order

- **Where:** `docs/part1/rotating-black-holes.md:62`; `engine/kerr.py` `moveSecondOrder`;
  `studies/kerr_comparison.py`.
- **Rerun** (`scratch/area5a/kerr_conv.py`): light at b0 = 12 M, bend / exact Kerr - 1:

  | spin | step fraction 3e-4 | 1e-4 | 3e-4, started 3x further out |
  | --- | --- | --- | --- |
  | 0.9, against | -2.138e-5 | -7.22e-6 | -2.115e-5 |
  | 0.9, with | -2.107e-5 | -7.19e-6 | -2.078e-5 |
  | 0 | -2.098e-5 | -7.12e-6 | -2.074e-5 |

  The error is the same with no spin, so "2 parts in 10^5" is not the river model's disagreement with Kerr; and it
  falls by 3 for a step 3 times smaller: first order, although the calculator is called second order. The part
  that depends on the spin is a few parts in 10^7.
- **Judgment on the physics:** `engine/kerr.py`'s metric is Doran's in the equatorial plane, correctly (I checked:
  with R^2 = r^2 + a^2, Doran's radial term is `[dR + sqrt(2M/r)(dt - a dphi)]^2` and the angular term R^2 dphi^2;
  alpha = (a y, -a x)/R^2). `engine/exact.py`'s Kerr formulas are right (R(r), the phi equation, F(u) and its
  factoring, the photon orbit, the ISCO; checked by hand). Comparing at the light's own L/E and the orbit's own
  apsides in Boyer-Lindquist r is fair: Doran's r is Boyer-Lindquist's.
- **The fix:** say "to the step's error, 2 parts in 10^5 (light); the part that depends on the spin agrees to parts
  in 10^7". For the engine: find why the velocity step is first order (the final `p.w` is built from `p.w + boost +
  turn` with the boost evaluated about the middle but applied to the start's w; or the end-of-run overshoot).
- **Confidence:** high on the numbers (rerun); the cause is not diagnosed.

### F9 (minor). Redshift: the test cannot fail

- **Where:** `docs/part1/tests/redshift.md:55-58`.
- **What is wrong:** "matches general relativity's to 1 part in 10^13". The clocks' rates are put in as
  `sqrt(1 - u^2/c^2)`, which is GR's by the identity on the Hypothesis page, and in a steady flow every pulse takes
  the same time. The simulation checks that the light step is time-translation invariant, nothing else. The page
  does explain the mechanism honestly, and calls it "exactly"; the 10^-13 is arithmetic.
- **The fix:** one clause: "(as it must: the run checks the code, not the physics)". A sharper test would be a
  moving emitter (the redshift of a clock in orbit or in free fall, which mixes the Doppler shift with the flow).
- **Confidence:** high.

### F10 (minor). White holes: what the faller meets at 2324.0 s

- **Where:** `docs/part1/white-holes.md:30-41`, `:72-75`, `:130-139`.
- **What is wrong:** "Nothing can enter it ... never arrives" and the alt text's "its clock has stopped". In
  Schwarzschild's full spacetime the faller reaches r = r_s after 2324.0 s of its own time and goes on: it crosses
  the *future* horizon into a black-hole region, which the white hole's time (outgoing Gullstrand-Painleve) does
  not cover. The white hole's (past) horizon is a different surface, which indeed nothing enters. The page's own
  conclusion ("the two holes differ only in their own time") is right and implies this, but it never says what
  happens to the faller after 2324.0 s, and a reader will take "never arrives" as physical.
- **The fix:** add: "By its own clock the faller reaches the horizon at 2324.0 s and carries on, as into a black
  hole. The white hole's time never gets there: its clocks are the ones coming out, and none of them is present at
  that crossing." 
- **Confidence:** high.

### F11 (minor). Hollow sphere: the 5.4% is a first-order failure, and the page calls it "a small additional complication"

- **Where:** `docs/part2/hollow-sphere.md:161-164`; `docs/part2/curved-space.md:109-131`.
- **What is wrong:** the faller's clock across the inside is long by `1/sqrt(1 - r_s/R)`, i.e. by r_s/2R: first
  order in the potential. It is the flat-space flow model's first disagreement with general relativity (before
  lunar ranging), not a complication. I checked GR's figure by hand: 2R sqrt(1 - r_s/R)/(c sqrt(r_s/R)) = 5.911 x
  10^-4 s for R = 10 r_s, the page's 0.000591234 s. Curved Space then explains it correctly, and its 0.27%
  remainder is of second-order size ((r_s/R)^2 = 1%).
- **The fix:** in the reader's note, "this is the first sign that flat space is not enough".
- **Also:** `curved-space.md:118` "rho = 9.51 r_s" uses u^2 = c^2 r_s/rho (self-consistent); the faller's 0.000592850
  s implies u = 0.3161 c. Neither is explained; one sentence would do. Not checked by rerunning.
- **Confidence:** high on the order; medium on the rho detail.

### F12 (minor). Light past Jupiter: the sub-microarcsecond figures are the step's error, not general relativity's

- **Where:** `docs/part2/curved-space.md:99-107`; `docs/part2/conclusion.md:37`, `:41-42` ("which general
  relativity makes 0.25 uas"); `studies/lapse_two_bodies.py:113-120`.
- **Rerun** (`scratch/area5a/jupiter_conv.py`, 1 Jupiter radius, both less each alone):

  | Model | step fraction 0.004 | 0.002 (the study's) | 0.001 |
  | --- | --- | --- | --- |
  | GR (first post-Newtonian) | +0.2465 uas | +0.2526 | +0.3895 |
  | potential flow, space curved | +0.2360 | +0.3509 (the published +0.35, reproduced) | not finished (machine load) |

  The Sun-alone bend is 1388.6181 uas at 0.004 and 0.002 (both are held by the study's cap of 0.01 AU/c a step, so
  they are the same run) and 1388.4805 at 0.001: it moves by 0.14 uas when the step actually changes. So the
  differences of a few tenths of a microarcsecond are step error. General relativity's true cross term here is far
  smaller (second order: of order 16 mas x 2 x 10^-9).
- **Why it matters:** the test's verdict is safe: flat space fails by 300-400 uas, curved passes to under 1 uas,
  against 10 uas. But "+0.35", "+0.25", "-0.04" are not physical numbers, and "which general relativity makes 0.25
  uas" is false.
- **The fix:** print "under 0.5 uas (the step's error)" for the curved model and for GR, and delete the 0.25 uas
  clause; or tighten the cap in `bend` and extrapolate.
- **The measurement:** "positions to better than 10 microarcseconds" is the right order for the 2002 VLBI
  measurement of Jupiter's deflection (Fomalont and Kopeikin 2003, about 10 uas); it needs the citation. Note that
  experiment had Jupiter moving, which Part 2 does not (Part 3 does).
- **Confidence:** high on the non-convergence (rerun); medium on the size of GR's true cross term (estimated).

### F13 (minor). Two Body orbits and Three Bodies: Newton-level only, and limited by the step

- **Where:** `docs/part2/potential-flow.md:77-89`; `docs/part2/multiple-bodies.md:50-62`;
  `studies/two_body_tests.py:47` (`STEP = 0.002`).
- **Judgment:** these compare the flat potential flow with Newton, crossing seams. The differences (0.00005 to
  0.0011 degrees an orbit, i.e. up to 2 x 10^-5 rad) are 10-100 times general relativity's own precession at 2-5 AU
  from two solar masses (about 10^-7 rad an orbit), and of the size the Mercury table gives for a step this coarse
  ((0.002/3e-4)^2 x 4 x 10^-8 rad = 2 x 10^-6 rad, more with seams). So they test Newton's limit to about 10^-5 rad
  an orbit and say nothing about first post-Newtonian order or about the seam beyond that level. The pages claim
  no more ("Newton's gravity is the test"), but "its precession to within 0.0005 degrees" should be labelled as the
  step's error, and no step-halving is shown for the flow's runs (only for Newton's, in Multiple Bodies).
- **The fix:** one row at half the step, or the sentence "the difference is the step's".
- **Confidence:** medium (read, with an estimate; not rerun).

### F14 (minor). The moving-boundary test crosses once, and its inside is not the model

- **Where:** `docs/part2/seams.md:217-237`; `studies/seam_moving.py`; `logs/modelChecks/seamMoving_2026-11-26_23-45-56`.
- **What:** the log shows "level set: crossings 1": the level set of phi through (R, 0) is an open curve at V =
  0.1 c, and the light goes in and never comes out, so the "boundary where the two times agree" is crossed once
  per ray, two rays. The "circle fixed in space" row rests on one ray (the other never touched it). Inside is
  `SlicedPN`, general relativity re-sliced exactly (lapse not 1), not the flow model; the page's "inside, the
  model's time" is accurate but easy to read as "the model". The 0.7-2 km left is 1-2% of the deflection (angle
  from GR 1.6-4.8 x 10^-6 rad of about 2 x 10^-4), which is (V/c)^2: consistent with two 1PN truncations in
  different slicings differing at the next order, as the page guesses. Not rerun.
- **The fix:** say "crossing once", and "inside, general relativity in the model's time".
- **Confidence:** medium-high (read from the log and code).

## Per-test table

Comparator: what the model is measured against. Order: the order at which the test bites. "Wrong reason?": could it
pass for a reason other than the model being right.

| Test (page) | Comparator | Order tested | Converged? | Could pass for the wrong reason? | Verdict |
| --- | --- | --- | --- | --- | --- |
| Redshift (P1 tests) | exact Schwarzschild clock ratio | all orders (static clocks) | n/a: arithmetic | yes: by construction (F9) | sound but not a test |
| Bending of light (P1) | exact Schwarzschild integral at the ray's own b = cL/E (`grDeflectionExact`, checked by hand) | all orders, to 7 r_s | yes: 9x for a third of the step (read) | no; the b/(1 + u/c) point is handled correctly | sound |
| Mercury's precession (P1) | exact integral for the orbit's own apsides (`grPrecessionExact`, checked by hand) | all orders; 1PN at Mercury, higher at 65 r_s | yes: 11x per 3.3x step; extrapolates to 5.020828 vs 5.020830 e-7 (read) | no | sound; "43.01" is the extrapolated value, the century run shown gives 42.60 |
| Shapiro delay (P1) | exact Schwarzschild ray time (`grRayExact`, checked by hand), round trip, areal r | all orders | yes: about 10x per third of step; error grows outward at fixed fraction (read) | no: round trip removes the GP-Schwarzschild offset, which the page explains correctly (formula checked: 0.1402 s at 1 AU) | sound; the 2 r_s/c = 19.7 us offset against the textbook formula is right |
| Black hole fall, probe, signals (P1) | exact GP-time results | exact | to 1e-7 (read; I checked 2299.0, 3831.6, 2944.9, 2621.7 s by hand, with the engine's GM) | no | sound |
| White holes (P1) | exact, in outgoing GP time | exact | read | no | sound; interpretation gap (F10) |
| Rotating hole (P1) | exact equatorial Kerr at the path's own constants | exact | first order, not second (F8, rerun) | no: the spin-odd part agrees to parts in 1e7 | sound; precision mislabelled |
| Hollow sphere, flat (P2) | exact shell: interior flat, clocks at sqrt(1 - r_s/R) | first order | read | n/a (it fails, 5.4%) | sound; understated (F11) |
| Hollow sphere, curved (P2) | the same | fails at second order, 0.27% | read | the "7 parts in 1e8" case puts GR's interior in by hand: an engine check, as the page says | sound |
| Orbits round two holes (P2 Potential Flow) | Newton, RK4 | Newtonian | not shown; differences are step-sized (F13) | at 1PN: untested | sound at Newton's level only |
| Clocks, Earth and GPS (P2) | 1PN rate, static Sun | 1PN in g_00 | n/a | yes: by construction (F7) | fails the vector sum; not a test of the potential flow |
| Lunar ranging (P2 Curved Space) | two-way light time in `PostNewtonian`, same coordinates | 1PN, light | quadrature, not stepping (read) | yes, partly: blind to the flow's direction (F6) | sound for the stretch; not a test of the Moon's orbit |
| Light past Jupiter (P2) | `PostNewtonian`, both less each alone | 1PN, light, one-way | no at the 0.3 uas level; yes at 10 uas (F12, rerun) | no: needs both the stretch and no swirl | sound; decimals not real |
| Seam: light crossing (P2 Seams) | `PostNewtonian`, same start, path shape | 1PN for light; model error (u/c)^3 | model's 76-81 m is real; exact re-slicing converges to 0 (rerun) | no: without the rule it fails by km | sound |
| Seam: particles crossing (P2 Seams) | the same | 1PN | the 9-21 km do not converge away (rerun) | the pass is declared against a misattributed "noise" (F2) | conclusion right, evidence wrong; the model is not 1PN here (F1) |
| Seam placement (P2 Seams) | `PostNewtonian` | light only | read | particles not tried; would show F1 | sound for light |
| Seam energy (P2 Seams) | conservation of H | n/a | read | weak: H is what `crossSeam` solves for, so the crossing step keeps it by construction | an engine check |
| Rule away from seams, at rest (P2 Seams) | `PostNewtonian` all the way | 1PN, light | read | no | sound; it is an identity (F4) |
| Rule with a moving body (P2 Seams) | `PostNewtonian` (moving), inside `SlicedPN` | 1PN; residual (V/c)^2 x 1PN | not shown | one crossing per ray (F14) | sound in outline |
| Other observers' seam (P2 Seams) | exact: S = 2 sqrt(GM(r + n.x)) | Newtonian (eikonal) | exact (checked by hand) | no | sound |
| Space made at a seam (P2 Seams) | none (a flux integral) | n/a | read | n/a | not a test; numbers not checked |
| Three bodies (P2) | Newton | Newtonian | Newton's side only | as two holes | Newton's level only |
| Deriving Curved Space (P2) | the standard 1PN metric | claimed 1PN | n/a | n/a | algebra right; claim too wide (F1, F3) |

Gullstrand-Painleve and Doran as written on the Part 1 pages and in `engine/exact.py`: correct throughout
(Hamiltonian `c sqrt(c^2 + p^2) + u.p`, the GP-Schwarzschild time difference, E = eps(1 + u.w/c^2) and the impact
parameter, proper times of fall, Doran's equatorial metric). Confidence: high.

## Observational limits quoted in Parts 1 and 2

- Williams, Turyshev and Boggs 2004, (2.8 +- 4.1) mm: correct; see F6 for what it limits.
- VLBI near Jupiter, 10 uas: right order; uncited (F12).
- 1.75 arcseconds at the Sun's limb; 43 arcseconds a century (42.98 from the formula, 43.01 exact for the apsides
  used): correct. "99% of the observed 1.75" for b = 7 x 10^8 m: correct (b is 0.6% more than the Sun's radius).
- GPS: no limit quoted, only "would notice within seconds" (F7).
- Not quoted and worth one line each: Cassini's Shapiro measurement (gamma - 1 = (2.1 +- 2.3) x 10^-5, Bertotti,
  Iess and Tortora 2003) on the Shapiro page; VLBI light bending (gamma to about 10^-4) on the bending page; Pound
  and Rebka, and Gravity Probe A (7 x 10^-5), on the redshift page. Part 1 compares only with GR, which is the
  stronger comparison, but the reader is told these are "tests" and never told how well nature has been tested.

## Missing tests (Parts 1 and 2)

In order of what a general-relativity physicist would ask first:

1. **A massive particle among bodies at rest, against 1PN GR** (an orbit round one of two held bodies, or the Moon
   round a held Earth with a held Sun). It is the test that exposes F1, it is cheap (my script is 60 lines), and
   Part 2 has none: every curved-space test is light.
2. **The constraints and field equations for the Part 2 metric.** The step-by-step page quotes the Hamiltonian
   constraint (13% / 82% flat, 10^-10 curved). The momentum constraint and the vacuum evolution equation for the
   static curved model are not quoted in Part 2; the momentum constraint is exactly where the missing S1 term
   would show (it is what fixes the flow at c^-3).
3. **One-way light time (Shapiro) past two bodies**, e.g. a Cassini-like conjunction with Jupiter or the Earth held
   nearby. Bending is tested; the delay with two bodies is not, and it is the more precisely measured quantity.
4. **A clock that moves through the seam** (a GPS-like orbit round the Earth crossing the Sun-Earth seam: its
   proper time against 1PN GR). The clocks test holds or circles clocks well inside the Earth's region.
5. **A redshift test with a moving emitter or receiver** (F9).
6. **Hollow sphere off the axis.** Only the line through the centre is run. A chord, or light crossing the shell
   obliquely, would test the rule's "momentum along the boundary" half, which the axial fall cannot.
7. **Kerr off the equator** (known and stated on the step-by-step page), and a Kerr test near the horizon or
   ergosphere (the runs stop at 12 M for light, 17.5 M for orbits).
8. **Second post-Newtonian order for two bodies**: nothing is claimed, but the hollow sphere's 0.27% is the only
   place the next order is seen, and it would be worth saying that the multi-body model is not expected to be right
   there.
9. **Step-halving for the flow's own runs** in Potential Flow and Multiple Bodies (F13), and for Jupiter (F12).

## What I did and did not do

- **Rerun (my scripts):** the sympy derivation; massive particles and light against `PostNewtonian` with the
  site's model, with psi added, and with my exact re-slicing, at two or three steps; Kerr light bending at two
  steps and two starting distances; light past Jupiter at three step fractions (the curved model's finest run was
  cut short by the machine's load).
- **By hand:** every formula in `engine/exact.py`; Doran's metric in `engine/kerr.py`; the Black Holes page's times;
  the GP-Schwarzschild offset; the hollow sphere's GR figure; the parabolic-observer S; the covector law for the
  crossing rule, at rest and moving.
- **Read only:** `four_tests.py`'s published tables (their step columns are internally consistent with second
  order), `redshift_pulses.py`, `black_holes.py`, `white_holes.py`, `hollow_sphere*.py`, `two_body_tests.py`,
  `three_bodies.py`, `multi_body_clocks.py`, `seam_energy.py`, `seam_space.py`, `seam_frames.py`.
- **Not done:** the Part 1 mechanics pages line by line; `engine/two_centre.py`'s exact two-centre flow (taken on
  trust; my exact re-slicing built on it converging to GR is indirect evidence that its flow satisfies the eikonal
  equation and that its seam and regions are consistent); the seam-space flux numbers; the hollow sphere's rho;
  the moving-boundary residual; any published player against its study.

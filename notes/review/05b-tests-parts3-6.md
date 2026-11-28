# Area 5b: Every test, Parts 3–6 and What Comes From Outside

Reviewer: independent subagent (Claude Fable 5.2), 2026-11-27. Scratch scripts and their outputs are in
`notes/review/scratch/area5b/`. Nothing outside `notes/review/` was edited. Study reruns wrote new folders under
`logs/modelChecks/` (binaryRegularized_2026-11-27_11-14-37, and a partial lapseMoon run that I stopped).

## Top findings (most severe first)

1. **The GR comparator in the Moon test has a wrong-sign term** (`studies/lapse_moon.py:259`, `0.5*(-d @ ab)`; the
   standard EIH term is `+0.5*(d @ ab)`, as `studies/cross_terms.py:64` has it). Checked against the geodesic of
   the 1PN metric with sympy: the standard sign matches to 10 digits, the study's does not. Its size at the Moon is
   a few cm. Refitting the published tracks with the right sign: the GR check goes from k +0.019, 2.9 cm to
   k −0.0007, 0.5 mm, so the quoted "floor of the method" was this error; one potential goes to k −0.009 with
   2.65 cm left, fifty times the corrected floor, not "at the floor". See the last section.
2. **"One potential" is two different models in one table column.** For light it is the J = 0 flow with Einstein's
   space and no corrections; for the Moon it is GR's harmonic 1PN metric transformed to the model's time
   (`FreeFallTurning`, model name "GR in the turning time, chi, no lapse"). The first of these, run on the Moon,
   misses by about 97 km (k ≈ −10⁵; log of 2026-11-21). The page does not say so. The Moon "pass" is a check of a
   coordinate transformation, not a test the physics could fail.
3. **Part 4's "exact" circular binary is EIH rederived from the harmonic 1PN metric**, not computed from the
   model's flow form. The page's "The rows below it are computed in the model's own form" is not what the code
   does (all five rows use the same harmonic Lagrangian). And the self-field average contributes nothing: the
   result −3 + η comes from the other body's field with its binding term; the Hadamard step is not exercised.
4. **Hulse–Taylor "0.999991 of GR's" is not converged and is not a test of the model.** It is the work of the
   Burke–Thorne force on a hard-coded EIH orbit against Peters–Mathews. With 25,000, 50,000, 100,000 and 200,000
   steps the ratio is 0.99996, 0.99996, 1.00002, 0.99999; Newton + Burke–Thorne, which should give 1, gives
   0.99990. The last three digits are noise.
5. **"Off circles: argued" rests on a Newtonian measurement that is close to built in.** The eccentric flow is
   Newtonian (no c), on given Kepler paths, with each body's flow lines launched isotropically in the body's
   frame; the "1 to 3 × 10⁻⁸" measures how well that launch condition survives, and says nothing at 1PN.
6. **From-outside: "no swirl, by Frobenius" is wrong**, and "Kelvin keeps swirl zero" fails at 1PN by the model's
   own moving potentials and spin swirl. Several "Yes" rows amount to "it is Einstein's equation".
7. The Jupiter test cannot see the velocity-dependent field (0.7 µas, under its 2–4 µas floor).
8. Frame dragging is right (factor, sign) and converged; "exact Kerr" should read "Kerr to first order in the
   spin". The metric is the known Painlevé–Gullstrand form of Lense–Thirring (Baines, Berry, Simpson, Visser 2021),
   which should be cited.

**Not got to / unverified:** a three-step-size convergence rerun of the Moon (stopped at the time limit under
machine load; the published 120 s and zero-step values agree, which is the only evidence); `carried_bodies.py`,
`grav_wave*.py`, `wave_source.py`, `flow_reaction.py`, `horizon_peeling.py`, `ball_law.py`,
`flow_field_equations.py` were read (docstrings, logs) but not rerun; `field_from_bodies.py` was rerun (part A
seen, zeros). The claim that the χ and scale corrections follow from Raychaudhuri's equation was not verified.

## Per-test table

| Test (page) | What is actually run | Comparator | Order | Converged? | Could pass for wrong reason? | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Ball beside moving Earth, clocks (3, Carrying) | carried flow, engine | Newton; boost invariance | Newtonian | not rerun | no | sound (read only) |
| LLR Sun term, turning flow (3) | turning flow | (2.8 ± 4.1) mm, Williams et al. | 1PN | not rerun | passes because Earth's flow excludes the Sun's potential; fine | sound (read only) |
| Light grazing the Sun (3) | bending less same family's Sun-alone bending | 1PN metric, same differencing | 1PN, differential | not rerun | the one-body bending is not in this test (differenced out) | sound for what it is; say it is differential |
| Light past moving Jupiter (3) | J = 0 flow + Einstein's space, no corrections | PostNewtonian metric, moving bodies, angle at one observer | velocity term is v/c × 16 mas = 0.7 µas | floor 1.6–2.1 µas (at rest case) | yes: any flow that follows Jupiter's position passes; 4U_j is below the floor | tests position-following, not the velocity field |
| Moon's de Sitter turn (3) | GR 1PN metric retimed (FreeFallTurning, χ, lapse 1) | EIH test particle, fitted, 7 free parameters | 1PN | 120 s vs zero step agree (0.0098, 0.0106); earlier midpoint runs scattered 0.25, −0.18, −0.07 | yes: it is GR by construction; comparator has a sign error (F1) | not a model test; with the comparator fixed, k −0.009 but 2.65 cm left against a 0.5 mm floor |
| Binary periastron, others' flow (4) | CarriedBodies, 12 orbits | 6πGM/c²p | 1PN | 2000/4000 steps, Richardson | no (a failure, consistent with sympy −3 + 3η) | sound (read only) |
| Centre of pair, Nordtvedt, others' flow (4) | CarriedBodies | 0 | 1PN | not rerun | no | sound (read only) |
| Circular binary "exact" (4) | sympy, harmonic 1PN Lagrangian | EIH A = −3 + η | 1PN | exact algebra, rerun | yes: it is the comparator's own metric; self-field average is null | textbook result, not the model's form |
| Periastron "1, 1, 1, 1" (4) | hard-coded EIH coefficients | itself | 1PN | n/a | tautology (GR/GR) | not a test |
| Own space off circles (4) | Newtonian flow on Kepler paths | 0 | Newtonian | not rerun | yes: isotropic launch about the body's velocity is the construction | weak; does not support 1PN conclusions |
| Frame dragging (4) | PG river + swirl, 4 orbits | exact Kerr, same apsides, odd part | all orders in M/r, first in spin | yes: odd part −2.487555e-2 at 3 step sizes | no; it is an identity at O(a), verified by sympy | sound; reword "exact" |
| Plane waves (5) | flow form of TT wave | TT metric | first order in h | not rerun | no | sound (read only) |
| Wave source (5) | numerical integral | quadrupole formula | leading | not rerun | no | read only |
| Reaction in the flow, 1 + 10 M☉ (5) | engine step in corrected flow | quadrupole power, Peters | leading; 1PN left in | not rerun | Φ_RR is put in, so the power is an identity; what is tested is the Bernoulli mechanism | sound as a mechanism check |
| Hulse–Taylor (5) | RK4 on EIH + Burke–Thorne ODE | Peters–Mathews with the orbit's own P, e | leading (2.5PN) | **no** (±6 × 10⁻⁵ with steps) | yes: arithmetic identity; no flow in it | quote to 4 digits; say what it is |
| Horizon peeling, temperatures (6) | radial light ray in PG | exact; c/2r_s | exact one-body | plausible (0.49997 is the finite-distance value) | no; the temperature is rate × ħ/2πk_B | sound; all numbers checked by hand |

## Findings

### F1. EIH comparator sign error in the Moon fit (critical; confidence high on the sign, medium on its effect)

- **Where:** `studies/lapse_moon.py:259`, in `eihParticle`: `+ 0.5*(-d @ ab)/c2` with `d = xs[b] - x`.
- **What is wrong:** EIH has `+½ (x_B − x_A)·a_B` (A the body moved, B the source), i.e. `+0.5*(d @ ab)`.
  `studies/cross_terms.py:64` has the right sign. Two-body check: the m_A coefficient must be −1 − ½ − 7/2 = −5;
  the study's sign gives −4.
- **Check run:** `scratch/area5b/eih_sign.py`. Test-particle acceleration from the harmonic 1PN Lagrangian (sympy),
  two bodies on circles, generic point: 1PN coefficient (26.77940827, 16.65587114). EIH with the standard sign:
  the same. With the study's sign: (27.259, 16.992).
- **Why it matters:** this function is the "general relativity" fitted to every model's Moon on One Potential,
  and to the GR check row. The error is δa = −g_E (d·a_E)/c², amplitude 2.5 × 10⁻¹¹ g_E, varying as the cosine of
  the Moon's angle from the Sun. A forced-oscillator estimate gives several cm in range, the size of the quoted
  floor (0.029 m, k = +0.02) and of one potential's 0.036 m. So the "floor" may be the comparator's error.
- **Fix:** change the sign, rerun the fits (`refit` on the saved tracks is enough), and update the table, the
  floor and the residuals player. Add a regression test of `eihParticle` against `cross_terms.eih`.
- **Refit:** done; see the last section. The floor was the sign error.

### F2. "One potential" on the Moon is GR's metric retimed; without the corrections it fails by ~100 km (major)

- **Where:** `docs/part3/one-potential.md:84-103` and the tests table at 90-96; `docs/part3/conclusion.md:35-37`;
  `docs/conclusion/step-by-step.md` step 3.3.
- **What:** the Moon row's model is `engine/carried.py` `FreeFallTurning(..., chi=1, lapse=False)`: PostNewtonian's
  U, U_j, ψ put through t = T + φ/c² + χ/c⁴. The light rows' model is `FlowSpacetime(J = 0, transverse='constraint')`
  with no corrections (`studies/light_two_rays.py`, `lapse_moving.py`). The table column is one name.
- **Evidence from the logs:** `logs/modelChecks/lapseMoon_90d_differenced_2026-11-21_21-53-39`: "turning J = 0,
  Einstein's space" k −106,478, rms 97,525 m; "turning J = 0, flat" k −7.8, rms 2.9 m. Dropping one correction
  from the GR form: "no scale" 105 km, "no space" 23 km, "no moving" k +0.77, rms 0.49 m (2026-11-22). These runs
  used the midpoint rule and predate a fix worth ~200 m, so the small ones are unreliable, but 97 km is not.
  Also: GR retimed with the turning flow's own J ("carried J") passes as well (k +0.0005, rms 0.033 m), so the
  tests do not show that J = 0 is what fixes the Moon.
- **Why it matters:** the page reads as "set J = 0 and the Moon passes". What passes is general relativity's
  metric in a new time coordinate. That is a valid consistency check of the transformation and the engine, and
  the conclusion page says "because it is general relativity, re-timed", but the ✅ rows and "The fix is to go
  back to Parts 1 and 2: J = 0" say more. "The Moon hardly needed it" (Part 4, of the moving potentials) is
  contradicted by the only run there is (k +0.77).
- **Fix:** split the column ("one potential" / "one potential with general relativity's corrections"); add the
  uncorrected model's Moon result; say in the text that the corrections are taken from GR's 1PN metric and that
  the Moon test checks the re-timing. Rerun "no moving" with the current code before keeping "hardly needed".
- **Term-by-term check (mine, by hand):** harmonic 1PN, ds² = −A c²dt² − 8U_j dx^j dt/c² + (1 + 2U/c²)dx²,
  A = 1 − 2U/c² + 2(U² − ψ)/c⁴. With t = T + φ/c², u₀ = ∇φ, and the 3+1 form g_ij = γ_ij, g_Ti = −γ_ij u^j,
  g_TT = −N²c² + u·γu:
  - γ = (1 + 2U/c²)δ − u₀u₀/c²: matches step 2.2 when u₀² = 2U.
  - γu = u₀[1 + (φ_T − 2U)/c²] + 4U_j/c²; with Bernoulli φ_T = U − u₀²/2 the factor is 1 − (U + u₀²/2)/c²: the
    "flow slowed", and the 4U_j.
  - N² = 1 + [u·γu − u₀²]/c² + (φ_T² − 4Uφ_T + 2U² − 2ψ)/c⁴: 1 at Newtonian order because 2φ_T − 2U = −u₀².
  These agree with the `FreeFallPN` docstring. χ with Dχ/DT = Q removes the 1PN lapse. So the model's form is a
  correct re-timing (confidence high). Note N = 1 is a gauge choice always available; it carries no physics.
  The corrected flow has curl (∇ × 4U_j ≠ 0), so "one potential" and "no swirl" no longer describe it.
- **Numerics:** the published run is order 4 at 120 and 60 s; k 0.0098 at 120 s and 0.0106 at zero step, rms
  0.0361 both. Runs the same day with the midpoint rule gave k +0.25, −0.18, −0.07, rms 0.1–0.6 m. Only one
  configuration gives the published number. χ is tabled only round the Earth; in the Sun's region the lapse's 1PN
  part is dropped without it. My three-step rerun did not finish.

### F3. The "exact" circular binary (major)

- **Where:** `docs/part4/moving-with-its-own-space.md:38-63`, 109; `docs/part4/conclusion.md:21,32,43`;
  step-by-step 4.1 "exactly general relativity's".
- **Rerun:** `studies/binary_regularized.py` reproduces −3 + η, −3 + 5η, −3 + 3η exactly in the mass ratio q
  (so unequal masses are covered). EIH's circular result in harmonic coordinates is ω² = (GM/a³)[1 − (3 − η)GM/ac²];
  A = −3 + η is right. Without 4U_j: α 3 + η → 3 − 7η, ΔA = +4η, advance 3 − 8η: I confirm by hand.
- **What is wrong:**
  1. Every row is computed from the harmonic-time Lagrangian L = v²/2 + U + ε(v⁴/8 + 3Uv²/2 − U²/2 + ψ − 4g U_j v_j)
     (I checked it is the 1PN geodesic Lagrangian). "The rows below it are computed in the model's own form"
     (line 62-63) is false.
  2. `scratch/area5b/reg_variants.py`: own field kept and averaged, binding term dropped: −3 + 3η. Other body
     alone, no self field, binding term kept: −3 + η. So the self-field finite part is zero here, and the whole
     difference is the term −m_B U_A(z_B)/d_B in ψ, which is regular at body A. "the term where a body's own
     field changes how the other's acts on it is exactly what averaging keeps" (line 67-68) is not what happens.
  3. The periastron table's "1, 1, 1, 1" column is GR's coefficients divided by themselves.
- **Is "exact" justified?** As algebra, yes. As a statement about the model, it is the textbook derivation of EIH
  plus an argued equivalence. The circular separation a is the same at equal T and equal t to this order (the
  shift is along the velocity), so comparing a across the two times is fair for circles (confidence medium-high).
- **Fix:** say "general relativity's 1PN metric gives EIH's ω² (a known result, reproduced); the model is that
  metric in another time (argued)". Remove "computed in the model's own form" or do it: transform L by
  dt = (1 + φ_T/c²)dT + ∇φ·dx/c² and take the finite part in T. Drop the "1" column or label it.

### F4. Hulse–Taylor (major)

- **Where:** `docs/part5.md:146`; step-by-step 5.1; `studies/binary_inspiral.py:141-156`.
- **What is computed:** `EIHBinary.conservative` is the standard EIH relative acceleration, typed in. Burke–Thorne
  is added. Over one orbit the reaction's work gives dE/dt; Ṗ = −(3/2)(P/E)dE/dt with Newton's E = −Gm₁m₂/2a; a, e
  from the harmonic-coordinate apsides. Compared with Peters–Mathews at the orbit's own P, e. No flow, no engine.
- **Convergence (`scratch/area5b/pulsar_conv.py`):** steps 25,000: 0.9999597; 50,000: 0.9999607; 100,000:
  1.0000229; published 200,000: 0.999991. The orbit's measured period moves by 0.05 s between step counts
  (periastron is found on the step grid). Newton + Burke–Thorne, an identity, gives 0.9998973 at 25,000 steps.
- **Other points:** the orbit's period comes out 27,911.2 s, not the pulsar's 27,906.98 s, because it is started
  with Newton's speed. The repo's G·M☉ is 1.32752 × 10²⁰ (M☉ = 1.989 × 10³⁰ kg), 3 × 10⁻⁴ high, so the "GR" value
  is −2.4033 × 10⁻¹² where the literature has −2.40263 × 10⁻¹². GR's real 1PN correction to Ṗ for this pulsar is
  about +2 × 10⁻⁵ (Blanchet and Schäfer 1989), which the calculation does not contain; the page's "What is left"
  admits the 1PN flux is not GR's. The observed 0.9983 ± 0.0016 (Weisberg and Huang 2016) is quoted correctly.
- **Fix:** "equal to the quadrupole formula's rate to about 1 part in 10⁴ (the calculation's accuracy)"; say it is
  EIH plus Burke–Thorne integrated as equations; use GM☉ = 1.32712440 × 10²⁰; start the orbit for the right period.

### F5. Off circles (major; confidence medium-high)

- **Where:** `docs/part4/moving-with-its-own-space.md:82-103`, scorecards "✅ argued".
- **What:** `studies/eccentric_flow.py` is "at Newton's order", G = M = a = 1, bodies on given Kepler ellipses,
  paths "launched equally every way" from each body with φ constant along the body's path by construction.
  `eccentric_bodies.py` then averages u − v_body on rings at 0.002–0.1 a from launch at 0.001 a.
- **Why it matters:** the periastron advance, the centre and the Nordtvedt effect are 1PN (v²/c² ≈ 3 × 10⁻⁵ for
  the site's binary). A Newtonian flow on Newtonian paths cannot bear on them. The page's rule "moves with the
  space round it, averaged over a small sphere" (a rule for velocity) is also not the rule the sympy uses
  (regularized geodesic acceleration). At 1PN the corrected flow near a body has terms like −2V U_self/c² and
  4U_self V/c², which diverge as 1/r on a small sphere, so the plain average is not defined; the finite part
  differs from V by O(U/c²). The two rules are asserted equal, not shown.
- **Verdict:** the syllogism (model = GR's 1PN metric; GR's bodies obey EIH) is sound as far as it goes, and it is
  labelled "argued". The measured table adds no support at the order that matters and should say so.
- **Fix:** say the 10⁻⁸ check is Newtonian and by construction; state the 1PN rule as the regularized geodesic.

### F6. Light past a moving Jupiter (major as a claim about what is tested; confidence medium-high)

- **Where:** `docs/part3/one-potential.md:38-55, 93-94`.
- The 2002 measurement's ~50 µas is the change in the bending's direction from where Jupiter is when the light
  passes. The velocity-dependent part of the field (4U_j) changes the bending by about v/c × 16 mas = 0.7 µas at
  one radius. The model run has no 4U_j and agrees to 2.5–4.1 µas; the at-rest floor is 1.6–2.1 µas.
- So the test shows the flow follows Jupiter, which the turning flow with its constant did not do at 10 radii.
  It does not test the moving potentials. At one radius one potential (4.1) is worse than the turning flow (2.7).
- Facts: closest approach was 3.7 arcminutes, about 14 Jupiter radii, not "within a few of its own radii";
  result 0.98 ± 0.19 of the predicted 51 µas (Fomalont and Kopeikin 2003).
- **Fix:** state what the test can see; correct the distance.

### F7. Spinning bodies (minor to major)

- Factor and sign: the swirl gives 2g_Ti dT dx^i = −4G(J × r)·dx dT/c²r³, the Lense–Thirring term, equal to
  g_0i = −4U_i/c³ for a rotating body. Correct (confidence high).
- `scratch/area5b/kerr_linear.py`: the model metric, taken to Schwarzschild time and φ → φ + h(r), equals Kerr in
  Boyer–Lindquist coordinates in every component at O(a). h depends on r only, so apsis-to-apsis angles are
  unaffected. The odd part is therefore Kerr's at first order in spin for all M/r; the comparison is fair. The
  O(a²) parts differ (the model's even part: 0.28377 against Kerr's 0.28428 and Schwarzschild's 0.28350).
- Convergence (`fd_conv.py`): odd part −2.487554e-2, −2.487555e-2, −2.487555e-2 at step fractions 6, 3, 1.5 × 10⁻⁴;
  ratio 0.99965. The 3 × 10⁻⁴ shortfall at spin 0.5 is real (O(a³)), not step error. About 3.7% of the "odd part"
  is Schwarzschild's turning at the two orbits' different apsides, on both sides alike.
- **Wording (major, `spinning-bodies.md:34,47-50`; step-by-step 4.2 "equatorial orbits are exact Kerr's";
  from-outside row "gives exact Kerr's frame dragging"):** say "Kerr's, to first order in the spin".
- "it gives 4% less ... and 19% less": the model is 19% more than Lense–Thirring; Lense–Thirring is 16% less.
- `spinning-bodies.md:66`: "The swirl is the one place the model's flow has curl": the 4U_j of moving bodies
  has curl too.
- **Citation:** Baines, Berry, Simpson, Visser, "Painlevé–Gullstrand form of the Lense–Thirring spacetime",
  Universe 7, 105 (2021), arXiv:2006.14258, is this metric.

### F8. What Comes From Outside (major)

- **Row 2.1, Frobenius** (line 74): the observers of any 3+1 slicing are normal to the slices whatever the curl
  of the shift; the site's own spin swirl has curl and one time. What forbids curl in flat-space vacuum is the
  momentum constraint (∇ × ∇ × u = 0), which the Spinning Bodies page states. Kelvin's theorem holds at Newton's
  order only; at 1PN moving matter makes curl (4U_j). Fix: replace Frobenius by the momentum constraint and add
  "at Newton's order" to Kelvin.
- **Row 4.1, Hadamard** (line 81): the finite part is not the average over a small sphere (which diverges); and
  that a body's structure drops out is a result of GR's field equations, brought in. See F3: in the one case
  computed the average contributes nothing.
- **Rows 2.2, 3.3 (χ, scale), spin:** "Yes" here means "it satisfies Einstein's equation". In the code the
  corrections were obtained by transforming the known 1PN metric, not by solving the ball law. The page's "What
  is left" admits the ball law is Einstein's equation; the opening "all of them but three" should carry that.
  I did not verify that Raychaudhuri alone fixes χ and the scale term.
- **Missing from "what is left":** the Burke–Thorne potential (the table says "Partly"; the list omits it); the
  gauge choices (N = 1, harmonic-like space); the boundary conditions (space at rest far away, no incoming
  waves); point masses as the source.
- **Correct as stated (checked by hand):** R_nn = −∇·(Du/Dt) for the flat N = 1 flow; N = 1 from geodesic
  observers; 4U_j as a boosted static field, half from clocks and half from space; the −6 = −4 − 2 cross term.
  `field_from_bodies.py` part A reran with zeros.
- "light past Jupiter failed by 410 µas" (line 62) is a Part 2 number; not checked here.

### F9. Smaller points

- `curving-the-turning-flow.md:9`: Cassini is 2.3 × 10⁻⁵ on γ, so 1.2 × 10⁻⁵ on the bending, 0.010 mas at 870 mas.
  "2 parts in 10⁵" and "0.01 mas" disagree; the study's log prints 0.0200 mas. Cassini measured the delay's rate.
- The Sun test is differential (less the Sun-alone bending); the table shows absolute angles.
- `part5.md:51-52`: "[to be written up]" is left in. Part 5's Bernoulli sign (−Φ, u = ∇φ) differs from Part 3's.
- `part5.md:27,59`: "exactly" for the wave forms means to first order in h; the runs agree to 10⁻⁵ at h = 10⁻⁶.
- Part 6: du/dr = c/2r_s, T, the peeling rates, the powers and the Unruh argument all check by hand.
- Nordtvedt: "under about 10⁻⁴" fits recent analyses (Hofmann and Müller 2018); Williams et al. give
  (4.4 ± 4.5) × 10⁻⁴. Cite one. De Sitter 19.2 mas/yr and 0.6% (Williams et al. 2004) are right.

## Missing tests a GR physicist would ask for first

1. The circular binary, or any binary, computed in the model's own form (flow, curved space, χ), not in harmonic
   time. This is the one step between "GR re-timed" and the Part 4 claims.
2. An eccentric binary run as an orbit through the engine, with its periastron advance, centre and a falling
   pair (the page lists these as not run).
3. The Moon in one potential with each correction removed, on the current code, published.
4. Frame dragging off the plane (Lense–Thirring nodal precession, gyroscope precession), and a test of 4U_j for
   a moving body that the Jupiter test cannot give: for example the Moon's orbit without it.
5. Anything at 2PN, or a strong-field two-body case: none exists; the site should say plainly that the model is
   not defined beyond 1PN for more than one body.
6. Shapiro delay and light bending with the 1PN corrections in, to show they do not spoil the light tests.
7. A Hulse–Taylor decay with the reaction actually carried by the flow for comparable masses (the flow-borne
   reaction is run only for a light body round a heavy one).

## Confidence

- F1 sign: high. Effect on the floor: high (refitted). Cause of one potential's remaining 2.65 cm: unknown.
- F2 model identity and term-by-term match: high. The 97 km figure: medium-high (old run, but far above its artefact).
- F3: high. F4: high. F5: medium-high. F6: medium-high. F7: high. F8 Frobenius: high; the rest medium.

## Refit with the corrected comparator

`scratch/area5b/refit_sign.py` and `refit_sign_plus.py` refit the published tracks
(`logs/modelChecks/lapseMoon_90d_differenced_2026-11-26_18-56-47/tracks.npz`) with `eihParticle` replaced in the
process; no study file was changed.

| Model's track | Study's sign (published) | Standard EIH sign |
| --- | --- | --- |
| GR (the check) | k +0.0186, rms 0.0288 m (reproduced) | **k −0.0007, rms 0.0005 m** |
| One potential ("GR in the turning time, chi, no lapse") | k +0.0106, rms 0.0361 m (published; not refitted here) | **k −0.0087, rms 0.0265 m** |
| The turning flow, flat | k +0.4939, rms 0.2564 m (published) | k +0.4745, rms 0.2770 m (still fails by half) |

What this changes:

- The "floor of the method" (k = 0.02, 2.9 cm) was the comparator's sign error. With the right sign the pipeline
  recovers GR to k = −0.0007 and half a millimetre.
- One potential's Moon then has the de Sitter turn to about 1% (k = −0.009), which is a better result for k than
  the page claims. But it leaves 2.65 cm, about fifty times the corrected floor, so "at the method's floor" and
  "as close as general relativity itself run the same way" no longer hold. Since this model is GR's metric
  re-timed, 2.65 cm is the error of the re-timing as implemented (χ table, flow tables, the lapse left at 1
  outside χ's region, or the mapping back to harmonic coordinates). It needs tracking down; I did not.
- Every number on One Potential's Moon tables, the residuals player, and the k and floor quoted in Part 3's and
  Part 4's scorecards and in step-by-step 3.3 needs regenerating.


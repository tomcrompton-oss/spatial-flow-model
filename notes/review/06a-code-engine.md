# Area 6a: the simulator code (engine/) — correctness and numerical methods

Reviewer scope: `engine/` only (correctness and numerics). The test suite, structure, performance and `web/viewer.js`
are another reviewer's. Nothing in `engine/` was changed. Scratch scripts are in `notes/review/scratch/area6a/`
(`t1_…` to `t13_…`); each finding says which script it rests on, or "by reading".

## Top findings (most severe first)

1. **Major — `MetricCalculator.crossSeam` loses the energy of a slow particle to rounding** (engine/metric.py:640-649).
   A 1 km/s particle crossing the Sun–Earth seam has its energy changed by 17–21 J/kg and its velocity by about
   2 cm/s; the flow model's own `crossSeam` changes it by 1e-6 J/kg. A six-line fix is tested (F1).
2. **Major (docs/claims) — `KerrFlowCalculator` is first order, not second** (engine/kerr.py:172-197). It converges to
   the true Kerr geodesic, but its error only halves when the step halves. The class and `CALCULATORS` call it
   "second order" (F2).
3. **Minor — "exact" results have rounding limits not stated**: `grDeflectionExact` at the Sun 8e-11,
   `grPrecessionExact` for Mercury 3e-9, and `kerrPrecessionExact` is wrong by 33% for a Mercury-sized orbit
   (engine/exact.py:67, 81, 222-244). All are fine at the precision the site quotes (F4).
4. **Minor — the flow model's force has a floor that does not fall with the step**: `flowForce`'s second-order
   difference is off by a fixed 3–6e-11 of the force, and its rounding noise at the Moon is 4e-11 to 2.4e-10 m/s²,
   the size of the Moon's relativistic acceleration (engine/flow.py:741-747, engine/geodesic.py:46-47) (F5).
5. **Minor — latent errors with moving bodies**: `Calculator.gravity`, the `'min'`/`'max'` end conditions, the orbit
   counter and two flow directions take the bodies where they were at t = 0 (F7).

Everything else I checked came out right: the equations of motion, the step orders, the conserved quantities, every
formula in `exact.py`, the two-body potential flow, `PostNewtonian` against EIH, `FreeFallPN`'s 3+1 form, the
radiation reaction against Peters, and `CarriedBodies`' order (section "What was verified").

**Not done / not verified**
- `engine/split.py` (the split model, 566 lines): read only its header; it is not one of Appendix A's models.
- `engine/wave_source.py`, `engine/backgrounds.py`, `engine/background_frames.py`, `engine/logger.py`: not reviewed.
- `SlicedPN` (metric.py:437-507): read, formulas not rederived or run.
- `ChiTable` and `LocalTurningFlow` (carried.py:379-501, turning.py:73-176): read for method only; their stated
  accuracies (0.1% of the lapse's gradient; g to 1e-10) were not measured.
- `FreeFallTurning` as a whole was not run against GR by me (I checked its algebra by hand, F-V6); the studies'
  "method's floor" runs are the check, and those are the other areas'.
- The ray tables (`eikonal.py`) under `MetricCalculator`'s wide stencil (±2e-3 of the distance, against table cells
  3e-3 rad wide and linear in angle): not measured.
- No study was rerun.

---

## Findings

### F1. `MetricCalculator.crossSeam` rounds away a slow particle's energy — major
- **Where:** engine/metric.py:640-649.
- **What is wrong:** the quantity kept across the seam is built with the rest energy in it,
  `... + (C*length(q) if p.light else C*math.sqrt(C*C + q @ q))`, about 9e16 J/kg, whose last place is 16 J/kg; and
  Newton's method stops at `abs(miss) <= 1e-15*abs(target)`, i.e. 90 J/kg. The rest of the module takes care never to
  do this (`reduced`, `energy`), and flow.py's `crossSeam` (line 456, `kinetic`) does it properly.
- **Measured** (`t3b_seam.py`, `t12_fix_and_tau.py`; Sun and Earth at rest, exact potential flow, crossing 2.6e8 m
  sunward of the Earth):

  | Calculator | start speed | energy change in `crossSeam` | velocity change |
  | --- | --- | --- | --- |
  | `SpecialFlowCalculator` | 1 km/s | 9.5e-7 J/kg | 4e-6 m/s |
  | `MetricCalculator`, flat | 1 km/s | 20.7 J/kg | 2.1e-2 m/s |
  | `MetricCalculator`, `transverse='flow'` | 1 km/s | 17.1 J/kg | 1.7e-2 m/s |
  | `MetricCalculator`, `transverse='flow'` | 30 km/s | −22.3 J/kg | 7e-4 m/s |

- **Why it matters:** any slow body crossing a seam under `MetricCalculator` gets a random kick of 1e-3 to 1e-2 m/s
  (the size is 16 J/kg over its speed across the seam). A Moon on the static Sun–Earth potential flow crosses the seam
  twice an orbit (the seam is 2.3–2.6e8 m from the Earth on the Sun's side; the Moon is at 3.8e8 m). With c scaled up
  (the studies' "differenced" runs at c × 1000) the rounding would be 10⁶ times larger.
- **What it does not affect, as far as I can tell:** light (the error is relative, 1e-16); `studies/seam_energy.py`
  and `seam_crossing.py` (speeds of 10⁶ m/s and up, so 16 J/kg is 1e-11 of the kinetic energy); the Moon in the
  turning flows (I checked: at J = 0 and at the carried J the Moon's whole orbit is in the Earth's region, so it never
  crosses). So no published number looks wrong because of it, but I did not rerun the seam studies.
- **The fix** (tested as a subclass in `t12_fix_and_tau.py`: the crossing step's energy change falls from 17 J/kg to
  5e-5 J/kg, an ordinary step's; light is unchanged):
  ```python
  keepH = lambda q, side: S.energy(p.pos, q, p.t, p.light, side) - moving @ q   # no rest energy
  ...
      dx = miss/slope
      x -= dx
      if abs(dx) <= 1e-15*max(abs(x), length(along)):
        break
  ```
  Also warn if the 30 iterations run out, or if `slope` is near zero (a grazing crossing divides by it).

### F2. `KerrFlowCalculator` converges at first order — major for the docs, minor for the physics
- **Where:** engine/kerr.py:33-41 ("order as SpecialFlowCalculator (2 by default)"), 172-197 (`moveSecondOrder`);
  engine/flow.py:864 (`'KerrFlowCalculator, second order'`).
- **Measured** (`t5_kerr.py`): against an independent RK4 integration of the equatorial Doran metric's Hamiltonian
  (H = c√(c² + |W|²) + u·p, W = p + (p·u)α/c; reference converged to 2e-6 m), one orbit from 20 M, spin 0.5:

  | steps an orbit | 1000 | 2000 | 4000 | 8000 | 16000 |
  | --- | --- | --- | --- | --- | --- |
  | position error (m) | 5329 | 2669 | 1335 | 667 | 334 |

  Order 1.00 throughout; the same at spin 0.9 (12 M) and spin 0. E and L drift in proportion to the step
  (dL/L = −5.9e-4 at 16000 steps).
- **What is right:** the error goes to zero, so the river model with its twist does follow exact Kerr's equatorial
  geodesics. That is an independent confirmation of the page's claim. I also checked the metric
  (`ds² = −c²dt² + |dx − u(dt + α·dx/c)|²` is Doran's in the equatorial plane with R² = r² + a²) and the conserved
  `E = γ(c² + u·w)`, `L = x×w + a(u·w)/c` by hand.
- **Why it matters:** the page's "2 parts in 10⁵ for light and 2 in 10⁴ for orbits" are then the step's error, not
  the model's, and can't be improved by Richardson's (4a − b)/3, which assumes second order. `flow.py`'s docstring
  does say the velocity steps "are only first order" close to a hole; `kerr.py` doesn't.
- **The fix:** either say "first order" in kerr.py and on the page next to the two numbers; or (better, about 30
  lines) give `KerrFlowCalculator` a momentum step on the Hamiltonian above, as `moveMomentum` does for the plain
  flow. `t5_kerr.py`'s `make_H` is that Hamiltonian, already checked against the engine.

### F3. Adaptive steps: a symmetric light fly-by does not converge as the square — minor
- **Where:** engine/flow.py:593-602 (`stepSize`); docs/appendix-a/simulator.md "Step size … should fall as the square
  of the step".
- **Measured** (`t9_adaptive.py`): light past the Sun's limb, fractions 0.04/0.02/0.01/0.005: bend/exact − 1 =
  +2.6e-3, +3.9e-4, +6.9e-5, +9.0e-6, ratios 6.5, 5.7, 7.7 (not 4). Richardson from the last two gives −1.1e-5, no
  better than the finer run. At 30 r_s the ratios are 3.9, 3.9, then 3.2 as the finite start (10⁴ r_s) shows.
- **Why:** on a path symmetric about closest approach the leading error term largely cancels.
- **Fix:** none needed in the engine. Where a light result is "taken to zero step", fit the order from three runs
  rather than assume 2. With fixed steps on orbits the square law holds exactly (see V1), and that is where the
  studies use Richardson.

### F4. `exact.py`: rounding limits and one silent failure — minor
All formulas are right (V3). Three limits (`t4_exact.py`, against 40-digit mpmath):
- **exact.py:67** `return 2*integral - math.pi`: at the Sun's limb the result is good to 8.3e-11 (π's rounding over
  8.4e-6 rad). Fix: integrate the difference from the straight-line integrand, or just say so in the docstring. The
  site's "1.5 parts in 10⁸" is well clear of it.
- **exact.py:81** `4*integral - 2*math.pi`: for Mercury 5.0201439006e-7 against 5.0201438859e-7, 2.9e-9 relative.
  Fix: with ε = r_s(u₁+u₂+… ) write the integrand as 1/√(1−x) − 1 = x/(√(1−x)(1+√(1−x))) and drop the −2π.
- **exact.py:222-244** `kerrPrecessionExact`: good to 1e-11–1e-14 for the orbits used (55–100 M, 233–400 M, 8–20 M),
  but for a Mercury-sized orbit at spin 0 it returns 6.65e-7 against 5.02e-7 (33% out): the quartic's coefficients
  cancel (E² − 1 ≈ 1e-8) and `np.polydiv` loses the rest. Fix: a docstring line "strong fields only (GM/c²a above
  about 1e-4)", or raise below that.

### F5. The flow model's force: a truncation floor and rounding noise — minor
- **Where:** engine/flow.py:741-747 (`flowForce`), engine/geodesic.py:46-47: second-order centred differences,
  h = 1e-5 of the distance.
- **Measured:**
  - Truncation (`t1`, `t2`): the force is off by a fixed 2.6e-11 to 5.9e-11 of itself (for u ∝ r^-½ the error is
    0.625 h²/r²). `GeodesicCalculator`'s E and L settle at 1–2e-10 however small the step (its position error's order
    falls from 4.05 to 2.86 at 4000 steps), where `MetricCalculator(order=4)` reaches 5e-13. On Mercury's real orbit
    it moves the planet 73 m in 2 orbits and 1080 m in 6 (growing faster than linearly), but the perihelion by only
    1e-6 to 4e-6 of GR's advance, so the four tests are unaffected.
  - Rounding (`t7_noise.py`, the Moon's place in the Sun–Earth potential flow): scatter of the force from point to
    point 4e-11 to 2.4e-10 m/s² for `flowForce`, 6e-13 for `Spacetime.force`, 9e-14 for `wideForce`. The Moon's
    relativistic acceleration is about 1e-11 to 1e-10 m/s².
- **Why it matters:** any lunar-precision run must go through `MetricCalculator`, not `SpecialFlowCalculator`, even
  for flat space (`FlowSpacetime(flow)` with nothing added). The docs' Models page offers both for the potential flow
  without saying so.
- **Fix:** make `flowForce` call the same fourth-order, power-of-two-width difference as `Spacetime.force` (or say in
  the docstring and on the Models page that it is good to 1e-10 of the force).

### F6. `crossSeam` and `seamStep`, smaller points — minor (by reading)
- flow.py:452-453: `crossSeam` works out the momentum from `p.w` (`p.w/math.sqrt(1 - w²/c²)`), not from the kept
  `p.q` (`momentum(p)`), so close to c it loses what `moveMomentum` took care to keep. Fix: `q, light = momentum(p)`.
- flow.py:465-471 and metric.py:644-650: neither Newton loop warns when it runs out of iterations.
- flow.py:412-413: a step is split only if it *ends* on the other side; a step that crosses and comes back (a grazing
  path) is taken wholly with one side's flow. Unlikely with small steps; worth a line in the docstring.
- The rule itself is right: H and the momentum along the seam are kept; for a moving seam H − V·p is kept
  (flow.py:446-447, metric.py:638-641); the normal is the flow's jump, which I confirmed numerically is along
  ∇(S₀ − S₁) (V4); and with curved space the jump in γ is handled because `keepH` is evaluated on each side.

### F7. Bodies taken at t = 0 where they should be at t — minor, latent (by reading)
- flow.py:498-505 `gravity(pos)` uses `b.pos`: `NewtonianCalculator`, `rk4Gravity` and `flow_lines.line` are wrong for
  moving bodies. No study I found uses them so.
- run.py:68, 91, 93: `self.calc.nearest(p.pos)` without `p.t`, so `('min', m)` and `('max', m)` measure from where
  the bodies started. Only `kerr_paths.py` uses them (one body at rest).
- run.py:31-32 `OrbitCounter` takes the centre of mass at t = 0.
- flow.py:338-343: directions `'nearest'` and `'centre'` use `b.pos`.
- flow.py:284 `carry` uses `b.velocity`, which is 0 for a circling body.
- Fix: pass `t` through (`gravity(pos, t=0.0)` with `b.at(t)`; `nearest(p.pos, p.t)`).

### F8. Other small points — minor (by reading)
- flow.py:645-650 `NewtonianCalculator.move` is the first-order (symplectic Euler) step; the docs don't say. It
  keeps orbits closed but its phase error falls only as dt.
- flow.py:613 `for n in range(int(duration/config.dt))`: with fixed steps a run stops up to one step short of its
  duration (the adaptive branch ends exactly).
- flow.py:86 and 452, 795; metric.py:574: "light if |w| is within 1e-9 of c". A particle with γ above about 22,000
  silently becomes light. Documented in `momentum`; `initPW` could warn.
- metric.py:551 `nearestScale` with no bodies is `max(1, max|x|)`: for a wave travelling in the plane
  (`WaveSpacetime`, `along=`), the difference is then 2e-3 |x| wide whatever the wavelength. Fine near the centre;
  far out it should be capped at a fraction of c/f.
- metric.py:586-601: the midpoint step sums `p.pos` plainly; only `step4` uses the compensated (Kahan) sum
  (metric.py:618-621), though the reason given there (3e-5 m a step at 1.5e11 m) applies to both.
- split.py:68 `POTENTIAL = os.environ.get('SPLIT_POTENTIAL', 'particle')`: an environment variable changes the
  engine's physics, which no log records.
- carried.py:375 defines its own `length` (`math.sqrt(v @ v)`) *after* the classes that use it, shadowing nothing but
  differing from `engine.vectors.length`; harmless, confusing.
- "The null condition is kept" is true by construction, not a check: light's |w| is set to c after every step
  (flow.py:755, 766) and `MetricCalculator` uses the massless H. The real diagnostics for light are E, L and b.

---

## What was verified

**V1. The equations of motion and the step orders** (`t1_step_order.py`; derivation by hand).
For ds² = −c²dt² + |dx − u dt|² the mass shell gives −p_t = c√(c² + p²) + u·p, so dx/dt = u + w, dp/dt = −∇(u·p),
dτ/dt = √(1 − w²/c²): Appendix A's equations, and what `moveMomentum`, `GeodesicCalculator.rates` and
`Spacetime.velocity/force/rate/momentum/lightMomentum` compute (each checked line by line, including
`reduced`'s cancellation-free form). Against an independent RK4 with analytic gradients (orbit from 40 r_s, 0.6 of a
period):

| Calculator | error at 1000 steps | measured order |
| --- | --- | --- |
| `SpecialFlowCalculator` (momentum) | 52 m | 2.08, 2.04, 2.02, 2.01 |
| `MetricCalculator` order 2 (same flow) | 52 m (identical) | 2.08 … 2.01 |
| `MetricCalculator` order 4 | 2.3e-3 m | 4.04, 4.02, 4.01, 3.99 |
| `GeodesicCalculator` | 2.3e-3 m | 4.04, 4.03, 4.05, then 2.86 (F5's floor) |
| velocity step, order 2 | 2377 m | 0.62 → 0.97 (first order, as its docstring says) |
| first-order step | 28,500 m | 0.82 → 0.97 |

**V2. Conserved quantities.** `conserved` is right in each calculator (E = γ(c² + u·w) − c² worked without
cancelling; L = x×p; b = cL/E; J = E − ΩL). In runs: the momentum step's E drifts 5e-4 → 1.6e-7 over the range above
(falling 8× per halving), L 1.3e-4 → 9.7e-8; order 4 reaches 5e-13 and 4e-14. Proper time on a circular orbit at
20 r_s: τ/t = 0.961769203084 against √(1 − 3GM/rc²) = 0.961769203084 (order 4; the midpoint step 6e-8 off at 4000
steps) (`t12`).

**V3. `engine/exact.py`** (`t4_exact.py`, 40-digit mpmath quadrature written from the geodesic equations):
- `grDeflectionExact`: agrees to 1e-14–1e-16 from 3 to 1000 r_s (8e-11 at the Sun, F4), and with the series
  4m/b + (15π/4)(m/b)² + (128/3)(m/b)³.
- `grPrecessionExact`: 1e-13–1e-14 in strong fields; cubic's root sum 1/r_s checked.
- `grRayExact`: angle and time to 1–4e-16; the one-way weak-field time formula agrees to 1e-10 s.
- `shapiroDelay`: exact round trip less the formula = 1.960e-5 s against 2r_s/c = 1.971e-5 s, as its docstring says.
- `rayTime`, `fallTime`: 2e-16, 1e-16. `impactParameter`: by hand.
- `kerrISCO`, `kerrPhotonOrbit`: equal to the roots of R = R′ = R″ = 0 and R = R′ = 0 to 12 figures (spins 0, 0.5,
  0.9, both senses).
- `kerrDeflectionExact`: 1e-15–8e-15 (spins 0, 0.5, 0.9, both senses); F(u) and h(u) rederived.
- `kerrPrecessionExact`: 2e-14 to 2e-11 for the site's orbits; quartic's coefficients rederived (the constant term
  does cancel).

**V4. The two-body potential flow** (`t6_twocentre.py`, 300 random points each): u = −∇S; |u|² = Σ2GM/d to 7e-16;
curl u/|∇u| ≤ 6e-8; |(u·∇)u − g|/g ≤ 1.7e-11 (equal masses), 7e-10 (1000:1), 3e-7 (Sun–Earth; my difference's limit).
The saddle has g = 0 and S₀ = S₁; on the seam S₀ − S₁ is 8 in 1.3e16, |u| is equal on both sides to 7e-12 m/s, and
∇(S₀ − S₁) = −(u₀ − u₁) to 2e-7. The ray tables agree with it in direction to 1.4e-9 rad (Sun–Earth) and 2.8e-7 rad
(equal masses), with no crossed paths (`t13_tables.py`).

**V5. `PostNewtonian`** (`t8_eih.py`): metric checked term by term against Poisson and Will (g_tt, g_tj, g_jk, ψ with
the superpotential's ∂²/∂t², the 3+1 split). Run through `MetricCalculator`, a test particle's acceleration less
Newton's less the EIH formula (written separately) is 3–4e-6 of the 1PN part, where (v/c)² and U/c² are 1e-6: second
post-Newtonian size. Holds for bodies at rest, moving straight, and circling (accelerating).

**V6. `FreeFallPN`'s 3+1 form** (by hand): transforming the harmonic metric by t = T + φ/c² with
φ_T = U − |∇φ|²/2 gives γ = (1 + 2U/c²)δ − u₀u₀/c², γu = u₀(1 + (φ_T − 2U)/c²) + 4U_j/c²,
N² = 1 + [(u·γu − u₀²) + (φ_T² − 4Uφ_T − 2ψ + 2U²)/c²]/c²: carried.py:510-512 and `parts3` (lines 569-585) match,
and the `shift` term (U at the point's harmonic time) has the right sign and size. `a @ a` at line 579 stands for
a·γ⁻¹a, a higher-order difference.

**V7. Radiation** (`t11_peters.py`; formulas by reading): Burke–Thorne acceleration, the quadrupole luminosity, h₊
and h×, the 1PN relative acceleration and energy (`EIHBinary`) are the standard ones. `Binary` integrated with the
reaction gives da/dt = 1.0000003 of Peters (e = 0) and 0.999998 (e = 0.3, with de/dt equal to five figures); the
circular luminosity is Peters' to 4e-16. At the Hulse–Taylor pulsar's own 1.6e-12 an orbit a direct integration is
lost in rounding (I got 0.98–0.998 depending on the step), which is presumably why `studies/binary_inspiral.py`
averages the reaction's work over one orbit instead. Note for area 5: that average against the quadrupole formula is
close to an identity for the Burke–Thorne force, so "0.999991 of general relativity's" measures the quadrature and
the orbit's a and e, not a prediction of the flow.

**V8. `CarriedBodies.step`** (`t10_carried.py`): differences between successive halvings 10700, 2672, 668 m: order
2.00, 2.00, for equal masses and 100:1.

**V9. Appendix A against the code:** the quoted `moveMomentum` and `MetricCalculator.step` match; difference widths
(1e-5, second order; 1e-3, fourth order) match; the light example gives 1.741″ (bend/exact − 1 = +6.9e-5 at
fraction 0.01).

---

## Suggested improvements, ranked by value for effort

| # | File | Change | Effort | Value |
| --- | --- | --- | --- | --- |
| 1 | engine/metric.py:640-649 | In `crossSeam`, build `keepH` from `S.energy(...) - moving @ q` (no rest energy) and stop on the Newton step's size, `abs(dx) <= 1e-15*max(abs(x), length(along))`. Tested in `t12_fix_and_tau.py`. | 6 lines | Removes a 2 cm/s kick on slow bodies; makes slow-particle seam runs possible |
| 2 | engine/kerr.py:33-41; engine/flow.py:864; the Rotating Black Holes page | Say "first order". Or add `moveMomentum` for Kerr: H = c√(c² + |W|²) + u·p, W = p + (p·u)α/c, dx/dt = c(W + u(W·α)/c)/√(c² + W²) + u, dp/dt = −∂H/∂x by `Spacetime.force`'s difference (`t5_kerr.py` `make_H`). | 2 lines, or ~30 | The Kerr comparison's 2e-5 and 2e-4 become the model's, not the step's |
| 3 | tests/ (for the other reviewer) | Add three cheap regression checks from the scratch scripts: step order (t1, 4 runs), a slow particle's energy across a seam (t3b), `exact.py` against stored mpmath values (t4). | small | Each would have caught F1 or F2 |
| 4 | engine/flow.py:741-747; engine/geodesic.py:46-47 | Use the fourth-order, power-of-two-width difference of `Spacetime.force` (h = 2^round(log2(1e-3 d))) in `flowForce` and `rates`. 20 flow evaluations a step instead of 10; or keep it and state the 1e-10 floor. | ~10 lines | Removes the 5e-11 floor and 100× of the noise |
| 5 | engine/exact.py:222 | Guard `kerrPrecessionExact` for weak fields (raise or warn below GM/c²a ≈ 1e-4), and note the rounding limits of `grDeflectionExact` and `grPrecessionExact` in their docstrings (or integrate the difference from the flat result). | few lines | Stops a 33%-wrong "exact" value being used unawares |
| 6 | engine/flow.py:498, 338-343, 284; engine/run.py:68, 91-93, 31 | Pass `t`: `gravity(pos, t=0.0)` with `b.at(t)`; `nearest(p.pos, p.t)` in `Ending`; the counter's centre at `p.t`. | ~10 lines | Removes latent wrong answers with moving bodies |
| 7 | engine/flow.py:452-453, 465-471; metric.py:644-650 | `q, light = momentum(p)` in `crossSeam`; warn when either Newton loop doesn't converge or `slope` is near 0. | ~8 lines | Robustness near c and on grazing crossings |
| 8 | engine/metric.py:586-601 | Use `kahan` in the midpoint step as in `step4`. | 4 lines | Millimetres over 10⁵ steps at 1 AU |
| 9 | engine/split.py:68 | Replace the `SPLIT_POTENTIAL` environment variable with a constructor argument that `describe()` reports. | few lines | Reproducible logs |
| 10 | docs/appendix-a/simulator.md "Step size" | Say the square law is for fixed steps on orbits; for adaptive light runs fit the order from three steps. Say `NewtonianCalculator` is first order. Say lunar-precision runs need `MetricCalculator` even in flat space. | wording | Honest statement of the numerics |

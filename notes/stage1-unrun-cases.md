# Three cases that were argued but never run: what the runs found

December 2026. These are working notes, not a website page. They report the runs for the three items under "Tests that
have not been run" in `docs/conclusion/still-open.md`, and say which pages and scorecards each result would change.
The pages have not been edited.

## 1. A binary stepped through the flow

Study: `studies/binary_through_flow.py`. Run: `logs/modelChecks/binaryThroughFlow_2026-12-11_15-39-02/` (part 1 and the
stepped binary through the river spacetime) and `logs/modelChecks/binaryThroughFlow_2026-12-11_17-49-40/` (the stepped
binary through the carried flow).

**What was run.** At every step, each body's acceleration is read from the spacetime itself, not from equations: test
particles moving with the body are placed on rings round it, each particle's acceleration comes from the engine's
Hamiltonian (`engine/metric.py`), the ring averages are fitted against the ring's radius, and the part that does not
depend on the radius is kept. This is the rule of Moving With Its Own Space (Hadamard's finite part), done by a run.
The relativistic part is separated by Richardson extrapolation in $1/c^2$ from runs at $c$, $\sqrt2c$, $2c$ and
$1000c$, and Newton's part is added exactly. The pair is then stepped by fourth-order Runge–Kutta, and compared with
Einstein, Infeld and Hoffmann's (EIH) equations stepped the same way from the same start.

**One finding the algebra did not show.** In the model's own time the finite part cannot be read by a run. A ring at
one moment of the model's time has its points at different moments of general relativity's time, because the time
differs by $\phi/c^2$ and $\phi = -2\sqrt{2GMr}$ on the ring. So the body's own pull is felt from where the body was a
time $\propto\sqrt r$ earlier, and the ring averages carry terms that grow as $r^{-5/2}$ as the ring shrinks. They are
half powers and have no part independent of $r$, so the finite part is the same. But at rings small enough for the
fit, they are $10^4$ times the finite part, and the fit is off by a factor of about $10^4$ (part 1, the `model` rows).
So the study puts each ring at one moment of general relativity's time instead: each particle at its own model time
$T = t - \phi/c^2$, at the body's place at $t$ plus $r\mathbf n$, with its acceleration taken to $t$ through $\phi$.
Every step of that uses only the flow's own potential, but it means the run reads the finite part in GR's time. That
the model's own time gives the same finite part still rests on the argument (and on `binary_any_orbit.py`'s algebra).
Pages that say "the answer is the same whether it is worked out in the model's own time or in general relativity's
usual time" are right, but a run can confirm it only in GR's time.

A second numerical point: a ring 10⁵ m from a body that is 10¹⁰ m from the origin loses about 11 digits, and the
river's speed turns that into noise. The study moves each ring's body to the origin first.

**The spacetimes.** Three were tried, each with both bodies in it, so that each body's own flow is in its space:

| Spacetime | Each body's relativistic acceleration against EIH's, one instant (masses 1.2 and 0.8 solar, $GM/rc^2 = 5\times10^{-5}$) |
| --- | --- |
| `river`: GR's metric in the time of each body's own river carried at its velocity, exactly (`SlicedPN`) | off by 7 × 10⁻⁴ and 2 × 10⁻⁴ of it |
| `gr`: GR's metric in the time of the carried flow, with the tide (`FreeFallPN`) | off by 1.3 × 10⁻³ and 1.8 × 10⁻³ |
| `harmonic`: GR's harmonic metric, the check | off by 1 × 10⁻⁴ and 2 × 10⁻⁴ |
| `model`: the river's spacetime, rings at one moment of the model's time | off by 10⁴ times: unreadable |

The `gr` route needed one correction: the carried flow keeps Bernoulli's equation less a number that changes only
with time, $U_\text{other}(X) + V^2/2$, so its potential needs that number's integral added before `FreeFallPN`'s
metric is GR's in its time. Its remaining 10⁻³ is the carried flow's tide, worked to first order only.

**The stepped binary.** $GM/ac^2 = 5\times10^{-5}$, $e = 0.5$, three orbits from periastron, RK4 at 100 and 200 steps
an orbit, at mass ratios 1 and 0.25, through the `river` spacetime:

| Mass ratio, steps an orbit | Flow's orbit off EIH's, at most, as a share of the relativistic displacement | Periastron's turn per orbit: (flow − Newton)/(EIH − Newton) |
| --- | --- | --- |
| 1, 100 | 1.7 × 10⁻³ | 0.99994 |
| 1, 200 | 1.7 × 10⁻³ | 0.99994 |
| 0.25, 100 | 9.6 × 10⁻⁴ | 0.99992 |
| 0.25, 200 | 9.7 × 10⁻⁴ | 0.99991 |

The relativistic displacement is EIH's orbit less Newton's, 3.7 × 10⁶ m after three orbits. Halving the step leaves
both columns unchanged, so what is left is the finite part's precision, not the stepping. EIH's own turn is GR's formula
$6\pi GM/(a(1-e^2)c^2)$ to 0.998 at 200 steps; Newton's stepped orbit turns by 5 × 10⁻⁶ rad an orbit from the step,
and that is taken out. The turn is read by fitting Kepler's ellipse, $1/r = \alpha + \beta\cos\theta +
\gamma\sin\theta$, to the five steps round each closest approach, from the first closest approach after the start
(`binary_through_flow.py turns <folder>`, added to the run's summary after it ended). The centre of mass, by Newton's
masses, moves 1 m for equal masses and 4 km for mass ratio 0.25. EIH's moves 4.6 km in the second case too: at the
first order beyond Newton the centre of mass weighs each body's energy as well, so Newton's centre wobbles.

**What it shows, and what it doesn't.** A binary has now been moved step by step through a flow-built spacetime by the
averaging rule, and it follows EIH to about a part in a thousand of the relativistic effect, which is the precision
with which the finite part is read. Because the `river` and `gr` spacetimes are general relativity's metric written in
another time, this checks the rule, the averaging done by a run, and the stepping; it cannot by its construction
disagree with general relativity, which `still-open.md` already says of the model as a whole.

**Pages it would change.**
- `docs/part4/moving-with-its-own-space.md`: the section Off circles ("An eccentric binary followed with those
  accelerations…") and the scorecard's first row can say a binary was stepped through the flow, with its agreement.
  The sentence "The answer is the same whether it is worked out in the model's own time or in general relativity's
  usual time" needs the caveat above.
- `docs/part4/conclusion.md`: the scorecard's note ("worked out exactly for circular orbits…") and the paragraph above
  it.
- `docs/conclusion/step-by-step.md`, Not yet run: "No binary has been stepped through the flow itself" goes.
- `docs/conclusion/still-open.md`: the item "A binary stepped through the flow" goes, or becomes "stepped, in GR's
  time; in the model's own time it cannot be read".
- `docs/tools/models.md`: model 4.1's row names the new study.

## 2. A bound pair falling in a third body's field

Study: `studies/falling_pair.py`. Run: `logs/modelChecks/fallingPair_2026-12-11_15-38-47/`.

**Part 1, the rule for three bodies.** A sun and a pair of 0.01 solar masses each, 10⁷ m apart, 10¹⁰ m from the sun,
the pair falling and moving across. Each body's relativistic acceleration is read from rings in the river spacetime
with all three bodies in it, and compared with EIH's equations for N bodies (Poisson and Will's eq. 9.127):

| Body | River spacetime against EIH | GR's harmonic metric against EIH (the check) |
| --- | --- | --- |
| each of the pair | off by 1.1 × 10⁻⁴ and 3.1 × 10⁻⁴ of it | 1.3 × 10⁻⁴ and 1.5 × 10⁻⁴ |
| the sun | off by 8 × 10⁻⁷ m/s², where EIH's is 2 × 10⁻⁶ m/s² | 9 × 10⁻⁹ m/s² |

So the rule gives EIH's equations for three bodies as it does for two. The sun's own relativistic acceleration is too
small for the river rings to read well; it does not enter the test below.

**Part 2, the fall.** The pair stepped with EIH's equations for three bodies (the sun moving too), against a single
body of the pair's mass, 40 of the pair's orbits, RK4 at P/200 and P/400 extrapolated to zero step, at $c$ less at
$1000c$ to take out Newton's tides (as `carried_bodies.py` does):

| Equations | The pair falls faster by | Nordtvedt's $\eta$ |
| --- | --- | --- |
| EIH for three bodies | +2.3 × 10⁻¹¹ m/s² (steps: 2.86 and 2.34 × 10⁻¹¹) | −4.7 × 10⁻⁵ |
| Control: EIH less its terms in three bodies | −9.7 × 10⁻⁷ m/s² | +1.98 |

$\eta$ uses `carried_bodies.py`'s sign. Lunar laser ranging gives (4.4 ± 4.5) × 10⁻⁴, so $\eta = -5\times10^{-5}$ is
ten times inside the measurement's error. The control shows that the test can see an $\eta$ of order 1: the terms in
three bodies are what give the pair's binding energy its weight.

**What it shows, and what it doesn't.** The fall is run with the equations, not with rings at every step: the
Nordtvedt signal is 10⁻⁹ of the pair's internal pull, far below what the rings read (10⁻³ of the relativistic part).
What was run with rings is that the rule gives those equations for three bodies (part 1). Before, both steps were
argued.

**Pages it would change.**
- `docs/part4/moving-with-its-own-space.md`: the last sentence of Off circles ("The Nordtvedt effect needs a pair
  falling…, so it is still argued") and the scorecard row "Nordtvedt's $\eta$": 0 by general relativity's equations,
  argued, not run → ✅ −5 × 10⁻⁵.
- `docs/part4/conclusion.md`: the scorecard row "Nordtvedt's $\eta$" (last column: argued, not run → ✅ −5 × 10⁻⁵),
  the table's note ("Argued means…"), and the closing sentence "…and argued for a pair falling in a third body's
  field".
- `docs/conclusion/index.md`: the row "A pair falling (Nordtvedt's $\eta$)": argued to be 0, not run → ✅.
- `docs/conclusion/step-by-step.md`, Not yet run: the sentence on the Nordtvedt effect.
- `docs/conclusion/still-open.md`: the item "A pair falling in a third body's field" goes.
- `docs/part3/dynamic-models.md` and `docs/part4/bodies-moved-by-the-flow.md` list the test; check their wording.

## 3. Bodies off circles

Studies: the eccentric binary of item 1 (`binary_through_flow.py 2 --carried`), `studies/eccentric_light.py` and
`studies/eccentric_moon.py`.
Runs: `logs/modelChecks/binaryThroughFlow_2026-12-11_17-49-40/`, `logs/modelChecks/eccentricLight_2026-12-11_18-32-12/`
and `logs/modelChecks/eccentricMoon_2026-12-11_16-05-15/`.

**The flow used, and how it differs from the one asked for.** The corrections of steps 3.2 to 4.2 (space from
Einstein's constraint, the flow scaled by $(\phi_T - 2U)/c^2$, each body's potential carried at its velocity, and
GR's $\psi$) are built in `engine/carried.py`'s `FreeFallPN` on the carried flow, which works for bodies moving any
way. The carried flow's potential, with the Bernoulli number's integral added (item 1), keeps Bernoulli's equation with
$J = 0$ in each body's region. So near each body it is the J = 0 flow off circles. It is not `eccentric_flow.py`'s
flow, which is one potential across the seam, built from paths and sampled too coarsely (to 0.04 of the separation)
for its slope to give forces at the first order beyond Newton. The two differ only at the seam, away from the bodies.

**The eccentric binary.** The binary of item 1 ($e = 0.5$, equal masses), stepped through `FreeFallPN` (the `gr`
route) for one orbit at 100 and 200 steps an orbit. The full three orbits at two mass ratios would have taken about
five hours on the loaded machine, and the river run had already shown that halving the step changes nothing.

| Steps an orbit | Flow's orbit off EIH's, at most, as a share of the relativistic displacement | Periastron's turn: (flow − Newton)/(EIH − Newton) |
| --- | --- | --- |
| 100 | 4.1 × 10⁻⁴ | 0.99965 |
| 200 | 4.1 × 10⁻⁴ | 0.99967 |

So the corrected J = 0 flow near each body moves an eccentric binary as general relativity does, to 4 × 10⁻⁴ of the
relativistic part over the orbit and 3 × 10⁻⁴ in the periastron's turn. The remaining part is the carried flow's tide,
which is worked to first order only (the instant's 10⁻³ above).

**Light.** Study: `studies/eccentric_light.py`. This is `light_two_rays.py`'s test: the angle at one observer between
a ray passing Jupiter at $b$ and one passing at 100 Jupiter radii, against general relativity's. Here Jupiter is at
the periastron of an ellipse with $e = 0.5$ round a Sun held still, moving 1.22 times as fast as on its circle, as the
light goes by. The rays' ends are 0.3 AU either side of Jupiter. The steps are 0.002 and 0.001 of the distance to the
nearest body:

| Case | Off GR at 1 R_J (µas) | At 10 R_J (µas) |
| --- | --- | --- |
| Corrected, Jupiter on a circle (the check) | +0.26, −0.61 | −0.18, −0.62 |
| Corrected, $e = 0.5$ | +0.21, −0.64 | −0.24, −0.67 |
| The carried flow without its corrections, $e = 0.5$ (the control) | +45.4, +44.6 | +41.0, +40.6 |

The corrected flow keeps general relativity's light past a body on an eccentric orbit to under a microarcsecond, the
same as on the circle. At each step the eccentric and circular orbits agree to 0.05 µas, which is what the test asks.
The control misses by 45 µas, so the test can see the corrections. VLBI measures to about 10 µas.

The rays' ends had to be moved in from the pages' 0.6 AU. The carried flow's regions each keep their own time, and the
seam between Jupiter's region and the Sun's, where their tides are equal, is 0.5 AU from Jupiter. At 0.6 AU the rays
cross it, and the jump in time turns them by 200,000 µas. That is the carried flow's known fault, on One Time or Many,
and `logs/modelChecks/eccentricLight_2026-12-11_17-49-34/` reproduces it, for the circle as well. So this result holds
near the body, inside its region. Light that crosses a seam needs one potential across it, as the pages' one-potential
flow has for circles.

**A later correction (15 December 2026).** Stage 2 of `notes/moving-streams-design.md` found a fault in
`light_two_rays.py`'s measurement, which this study uses. It measured the model's near ray with the flow at the
observer when that ray arrived, here 3.1 to 3.7 seconds after the reference ray. General relativity's angle used one
observer, moving with the flow when the reference ray arrived. With the rays' ends at 0.3 AU the observer is in
Jupiter's region, whose flow moves with Jupiter, so every case above was 0.77 to 0.82 µas too low at 1 Jupiter radius
and 0.65 to 0.70 µas too low at 10. Both studies now measure the two rays with one observer. The study has not been
run again at 0.3 AU. Estimated from the change in the flow at the observer
(`notes/review/scratch/moving-streams/stage2-checks/observer_others.py`), the table becomes:

| Case | Off GR at 1 R_J (µas) | At 10 R_J (µas) |
| --- | --- | --- |
| Corrected, Jupiter on a circle (the check) | +1.03, +0.16 | +0.47, +0.03 |
| Corrected, $e = 0.5$ | +1.03, +0.18 | +0.46, +0.03 |
| The carried flow without its corrections, $e = 0.5$ (the control) | +46.2, +45.4 | +41.7, +41.3 |

So at the finer step the corrected flow is still under a microarcsecond off general relativity, and the eccentric
and circular orbits now agree to 0.02 µas at each step.

**The Moon.** Study: `studies/eccentric_moon.py`. The Sun and the Earth move on a given Kepler ellipse, and the Moon
is a test particle stepped by the engine through `FreeFallPN` with its lapse kept, and through GR's metric
(`PostNewtonian`). Model 3.3's correction round the Earth (`chi`, `ChiTable`) is built only along the turning flow, for
circles, so it is not used here: this is the corrected carried flow, not model 3.3 itself. `lapse_moon.py`'s fit (GR's
Moon with its de Sitter turn free) is written for circles too, so this study compares the two Moons directly, at the
same event: each of the flow's samples $(T, \mathbf x)$ against GR's Moon at $t = T + \phi/c^2$. Each is run at $c$
and at $1000c$ and the difference taken, which removes the carried flow's Newtonian error (its tide is worked to first
order).

One more thing the runs found. The flow's bodies are on their paths in the flow's time $T$, and at the Earth $t - T$
is the Bernoulli number's integral over $c^2$, which grows: $dt/dT = 1 + N/c^2$. Put on the same paths in $t$, GR's
Earth is on a different worldline, its phase drifts from the flow's by $1.5\times10^{-8}$ of its rate, the Sun's tide
on the Moon turns with it, and the two Moons part as the cube of the time (8 cm in half a day, even with the Earth on
a circle). With GR's bodies put on the flow's worldlines, they agree to 0.1 mm over the same half day for $e = 0$ and
$e = 0.3$. `lapse_moon.py` meets the same point through the Earth's radius in its fit (its `radius`).

Run: `logs/modelChecks/eccentricMoon_2026-12-11_16-05-15/`, 30 days, Runge–Kutta's rule at 240 s and 120 s:

| Earth's orbit | Flow's relativistic part off GR's, at most | GR's relativistic part itself, at most |
| --- | --- | --- |
| $e = 0$ | 0.20 m (0.20 m at the shorter step) | 1178 m |
| $e = 0.3$ | 11.7 m (11.7 m) | 2415 m |

Halving the step changes nothing. On the circle the flow's relativistic part is GR's to 2 × 10⁻⁴, which is the carried
flow's known floor (`engine/carried.py` notes it as 0.7 m in 90 days: its tide is worked to first order, and taking
the run at $1000c$ away removes that miss from Newton's part but not from the relativistic part). At $e = 0.3$ the
difference is 5 × 10⁻³ of GR's relativistic part, and grows: 0.02 m at 5 days, 0.3 m at 10, 2.6 m at 15, 5.5 m at 20
and 11.7 m at 30. That is 60 times the circle's, where the Sun's tide is only 3 times stronger at the Earth's closest.
To tell the carried flow's floor from a real difference, the case with $e = 0.3$ was run again with the Moon at half
the distance (1.92 × 10⁸ m, its speed scaled to keep its orbit's shape), 30 days at 240 s
(`logs/modelChecks/eccentricMoon_2026-12-11_18-29-20/`, run with `MOON_ECCS=0.3 MOON_DISTANCE=1.922e8`). The
difference falls from 11.7 m to 0.26 m, a factor of 45, while GR's relativistic part stays at 2456 m. A difference in
the corrections themselves would not fall that fast, because the relativistic part does not. What falls is the
carried flow's tide, worked to first order in the distance from the Earth. So the corrected flow keeps general
relativity's Moon off circles, to the carried flow's floor: 1 × 10⁻⁴ of the relativistic part with the Moon at half
its distance, and 5 × 10⁻³ at its real distance, where the floor is larger off circles than on them. A flow with the
tide to second order, or one potential across the seam, would be needed to bring the real Moon's floor down.

**Pages it would change.**
- `docs/conclusion/still-open.md`, Where the model stops: "Two bodies on circles. The corrected flow of model 3.3 is
  worked out for that case…" would say that the corrections have been run on eccentric orbits: the binary, light near
  the body, and the Moon, which agrees to the carried flow's floor (5 × 10⁻³ of the relativistic part at $e = 0.3$).
- `docs/part4/moving-with-its-own-space.md`, Off circles: "This flow is built at Newton's order, without Part 3's
  corrections" could add that the corrected flow has now been run off circles.
- `docs/part3/one-potential.md`, where it gives light past Jupiter: the same test off circles, within 1 µas, could be
  added, with the caveat that the rays stay inside Jupiter's region.
- `docs/rabbit-holes/one-time-or-many.md`: the 200,000 µas is reproduced by the corrected flow too, because the fault
  is the carried flow's time, not its corrections. One sentence could say so.
- `docs/tools/models.md`: the three new studies under the models they run.

## What sets the motion and the clocks in these runs

The model's chain runs from the potential to the flow, from the flow to the motion, and from both to the clocks:
- The potential $\phi$ comes from Bernoulli's equation.
- It gives the flow, $\mathbf u = \nabla\phi$.
- The flow moves bodies and light by Hamilton's equations, $H = Nc\sqrt{c^2 + |\mathbf p|^2} + \mathbf u\cdot\mathbf p$.
- Proper time runs at the rate that $H$ sets: through the speed relative to the flow, and through the lapse $N$.

How far each run keeps to it:

- **The rings, in `binary_through_flow.py` (both routes), `falling_pair.py` part 1 and `eccentric_moon.py`.**
  - The test particles and the Moon are moved by the engine's Hamiltonian (`MetricCalculator`), in a spacetime whose
    flow and time come from the flow's potential: each body's river, the tide, and the Bernoulli number's integral.
  - Their clocks advance by `Spacetime.rate`.
  - The corrections to $\gamma$, $\mathbf u$ and $N$ are general relativity's first post-Newtonian terms. They are
    written in the flow's time and not derived from the flow, as in model 3.3.
  - The lapse $N$ is not 1 at that order. The term that takes it into the flow (`chi`, `ChiTable`) is built only for
    circles. So off circles, part of the clocks' first post-Newtonian rate comes from GR's lapse, not from the flow
    alone.
- **The stepped binary in `binary_through_flow.py`.** The bodies are stepped with the accelerations the rings read,
  so they are moved by the flow in that sense.
- **The fall in `falling_pair.py` part 2.** It was stepped with EIH's equations, not through the flow. Only the rule
  that gives those equations was run through the flow, in part 1.
- **The light in `eccentric_light.py`.** The rays are moved by the same Hamiltonian, in the same spacetime.
- **The wave grid (`wave_field.py`).** It carries GR's wave equation in harmonic form, and the flow drops out of its
  trace-free part. The grid sets only the strength of the reaction. The reaction itself rides in the flow's potential,
  as in `wave_field_inspiral.py`.

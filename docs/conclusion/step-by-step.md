# The Model, Step by Step

!!! abstract "Key points"
    - The finished model has thirteen steps, each adding one thing and keeping everything before it.
    - With step 3.3 it is general relativity's whole first step beyond Newton, written in the time of clocks that fall with space.

The model was built up one feature at a time, from a Newtonian flow to the flow that is general relativity for bodies
moving each other, and then to the expanding universe. Parts 1 to 5 and Part 7 tell that story with every rule that
failed along the way. Here only the steps that stay are listed: each adds one thing and keeps everything before it. The models that were tried and not kept have
letters in place of numbers, such as 2.A, and are listed in [The Discarded Models](../rabbit-holes/discarded-models.md).

| No. | Model | Feature added | Where it comes from | New tests passed |
| --- | --- | --- | --- | --- |
| **1. One body** | | | | |
| 1.1 | Newtonian flow | space flows into a body at the escape speed, through flat space | Newton: the speed of a body falling from rest far away | Newton's gravity for one body |
| 1.2 | Relativistic flow | motion through the flow is special relativity; clocks are slowed only by their speed through space | special relativity, and the identity that general relativity's clock rate is special relativity's at the escape speed | the four classical tests, exactly: it is Schwarzschild in Gullstrand–Painlevé coordinates |
| 1.3 | Spinning body | a spinning body's space twists as it flows | Hamilton and Lisle's river model of a rotating hole | light and orbits as exact Kerr, in the equatorial plane |
| **2. Bodies at rest** | | | | |
| 2.1 | Potential flow | for several bodies, a flow with no swirl, its speed the escape speed from them all; seams crossed keeping energy and momentum along the seam | Newton's $g$: only a flow with no swirl falls at $g$ | Newton's gravity and clocks for several bodies at rest |
| 2.2 | Curved space | space stretched across the flow by $u^2/c^2$ | Einstein's Hamiltonian constraint, with clocks slowed only by their speed; also Part 1's flat space for one body, with seams that can't be seen | lunar ranging's Sun term, light past Jupiter, with the bodies at rest |
| 2.3 | The flow corrected | a correction of a few parts in 100,000 to the flow, built up along each flow line | clocks moving with space must keep the time, to the first order beyond Newton | a fast mass passing two bodies at rest |
| **3. Bodies on given paths** | | | | |
| 3.1 | Carried space | a moving body carries its space, not just the pattern of its flow | a steady motion is only a change of frame | Newton's gravity and clocks round a moving body |
| 3.2 | One potential | the bodies' flows solved together, keeping Bernoulli's equation with no constant | free fall in a field that changes with time; space at rest far away | light past the Sun and past a moving Jupiter |
| 3.3 | Corrections | the flow's first post-Newtonian corrections, including each body's potential carried at its velocity | general relativity's first post-Newtonian metric in this time; Einstein's momentum constraint and Raychaudhuri's equation | the Moon's orbit, de Sitter's turn included |
| **4. Bodies moving each other** | | | | |
| 4.1 | Moving with its own space | each body moves with the space round it, averaged over a small sphere | Hadamard's finite part, as in post-Newtonian theory | two bodies of any masses on any orbit, exactly general relativity's accelerations (worked out in the model's own time and in general relativity's) |
| 4.2 | Spinning bodies | spin for several bodies, through 3.3's moving potentials of each body's own rotating matter | general relativity's first post-Newtonian frame dragging | orbits with and against the spin, as exact Kerr's to the first order in the spin (equatorial) |
| **5. Waves** | | | | |
| 5.1 | Radiation reaction | the waves' reaction put into the flow, through Bernoulli's equation | the Burke–Thorne potential; space's own evolution equation | the Hulse–Taylor pulsar's orbital decay |
| 5.2 | The waves carried | space's trace-free part carried as a field by its wave equation, with the reaction read from it at the bodies | space's own evolution equation; the bodies' source to the first order beyond Newton | the quadrupole formula and Peters and Mathews' losses from the field; the pulsar's decay from the field; the waves' next order and tail, and an inspiral's timing to the first order beyond Newton |
| 5.3 | The near zone fed back | the carried field's part near the bodies added to the space they move in, and to the waves' source, at the second order beyond Newton | the flow's own second-order terms, taken as Wilson and Mathews', which a two-body solve confirms | a binary's energy and its orbit's turning at the second order; the energy its waves carry at that order |
| **7. The expanding universe** | | | | |
| 7.1 | Space with a density | space has a small density, with weight, that stays the same as space spreads | the model's space already keeps its density as its volume changes; the measured density of dark energy | Hubble's law and Friedmann's equation, a star in dark energy, the reddening of far light and the faintness of far supernovae |

With step 3.3 the model is general relativity's whole first post-Newtonian metric, written in the time of observers
falling freely with the flow. [Prior Work](../references/prior-work.md) compares each piece with the published
literature. [What Comes From Outside](from-outside.md) asks which of the sources in the fourth column could come from
the flow itself.

## 1. One body

For one body the flow is exact general relativity: Schwarzschild in 1.2, Kerr in 1.3.

**1.1 Newtonian flow** ([Newtonian](../part1/mechanics/newtonian.md)). Space flows straight into a body through flat
space at $u = \sqrt{2GM/r}$, the speed of something falling from rest far away. A particle moves at
$\mathbf v = \mathbf u + \mathbf w$, $\mathbf w$ its velocity through the space it is in. A flow straight in at that
speed speeds up at $(\mathbf u\cdot\nabla)\mathbf u = \nabla(u^2/2)$, which is Newton's $g$. Newton's apple falls 10 m
in 1.4272 s, against Newton's 1.4271 s, and orbits are Kepler's fixed ellipses.

**1.2 Relativistic flow** ([Special Relativistic](../part1/mechanics/special-relativistic.md),
[The Seven Dials](../part1/mechanics/four-clocks.md), [The Four Tests](../part1/tests/index.md)). Motion through the
flow is special relativity: velocities add relativistically, light moves at $c$ through space, and a clock is slowed
only by its speed through space. A clock held still moves through space at the escape speed, and special relativity's
rate there, $\sqrt{1 - 2GM/rc^2}$, is general relativity's. The four classical tests come out exactly: the
redshift, light's bending to 1.5 parts in 10⁸, Mercury's 43.01″ a century, and the Shapiro delay.

**1.3 Spinning body** ([Rotating Black Holes](../part1/rotating-black-holes.md)). Round a spinning body, space also
twists as it falls. Light and orbits match exact Kerr in the equatorial plane, to 1 part in 10⁵ for light and 1 in
10⁷ for orbits. The light's figure comes from starting the light a finite distance from the hole, and the orbits' is
the simulation's step error, which falls to a quarter each time the step is halved.

## 2. Bodies at rest

**2.1 Potential flow** ([The Hollow Sphere](../part2/hollow-sphere.md), [Potential Flow](../part2/potential-flow.md)).
For several bodies the flow is the slope of one potential, $\mathbf u = -\nabla S$ with $|\nabla S|^2 = \sum
2GM_i/d_i$: no swirl, and the paths of things falling from rest far away. Each body has a region, and something
crossing a seam between regions keeps its energy and the part of its momentum at right angles to the flow's jump,
which between two bodies of the same kind is its momentum along the seam. Only a flow with no swirl falls at
$g$; the flows added as vectors, or pointed along $g$, don't. Newton's gravity and the clocks hold, but with flat
space lunar ranging fails by 12 cm.

**2.2 Curved space** ([Curved Space](../part2/curved-space.md), [Deriving Curved
Space](../part2/deriving-curved-space.md)). Space is stretched across the flow by $u^2/c^2$:
$\gamma = \delta + (u^2\delta - \mathbf u\mathbf u)/c^2$. It is what general relativity gives for bodies at rest,
with time kept by clocks falling with space, and it is what Einstein's Hamiltonian constraint asks of a flow with no
swirl: with flat space that constraint fails by 13% typically and up to 82% between two bodies; with this space it
holds to within 9 parts in 10¹⁰. It also follows from inside the model. It is the only stretch set by the flow that
keeps one body's space flat, as in Part 1, and lets a seam go unseen
([What a Seam Means](../seams/meaning.md#the-stretch-that-a-seam-needs)). Lunar ranging and light past Jupiter, with the bodies at rest, then pass.

**2.3 The flow corrected** ([The Flow Corrected](../part2/corrected-flow.md)). The flow is $-\nabla W/(1 + 2\Phi/c^2)$
with $W = S + \chi/c^2$, where $\chi$ is built up along each flow line from its body:
$\mathbf u\cdot\nabla\chi = -(3\Phi^2 + \psi)$. It is what keeps clocks moving with space on time to the first order
beyond Newton, and a mass moving among several bodies needs it. A mass at 3,000 km/s passing two bodies of the Sun's mass then follows
general relativity's path to within the run's own error, where step 2.2 leaves it 9 km off. Step 3.3 has the same
correction for moving bodies.

## 3. Bodies on given paths

**3.1 Carried space** ([Carrying the Flow](../part3/carrying-the-flow.md)). A moving body carries its space:
$\mathbf u = \mathbf V + \mathbf u_\text{body}$. Taking only the flow's pattern along fails Newton's $g$ by
26–52 m/s².

**3.2 One potential** ([One Potential](../part3/one-potential.md)). With the bodies moving, the flow keeps
Bernoulli's equation, $u^2/2 - \partial S/\partial t = \Phi$, with no constant added: one potential over the
whole plane. The turning flow, which chose a constant so that the Earth's flow was its own, failed light past the Sun
by 9.6 milliarcseconds, and with space curved still failed the Moon and light past a moving Jupiter.

**3.3 Corrections** ([One Potential](../part3/one-potential.md)). The flow's first post-Newtonian corrections, from
general relativity in this time: the flow slowed slightly, a correction that keeps clocks slowed only by their speed,
and each body's potential carried at its velocity. Einstein's momentum constraint and Raychaudhuri's equation are
what fix them. The Moon then turns as general relativity's does to within 1%, $k = -0.009$, with 2.7 cm left over 90 days;
general relativity run the same way leaves 0.5 mm, and the difference shrinks as the simulation's table is refined.

## 4. Bodies moving each other

**4.1 Moving with its own space** ([Moving With Its Own Space](../part4/moving-with-its-own-space.md)). Each body
moves with the space round it, averaged over a small sphere: Hadamard's finite part. Moving each body in the others'
flow alone instead fails a binary of comparable masses three ways. With this rule a circular binary's orbit is
general relativity's exactly; without step 3.3's moving potentials it turns a third as fast at equal masses. On any orbit each body's acceleration is exactly that of general relativity's two-body equations, and it is the same whether it is worked out in the model's own time or in general relativity's.

**4.2 Spinning bodies** ([Spinning Bodies](../part4/spinning-bodies.md)). Spin for bodies that move each other
enters through step 3.3's moving potentials: each body's
own rotating matter, which far from it is a swirl in the flow, $2G\,\mathbf J\times\mathbf x/c^2r^3$. Run round one
spinning body with this swirl alone, no twist, clocks slowed only by their speed and flat space
(`studies/frame_dragging.py`), orbits going with the spin and against it differ by exact Kerr's amount, to the first order in the spin:

| Orbit | Spin | Part odd in the spin, per orbit (rad) | / exact Kerr's |
| --- | --- | --- | --- |
| 55–100 M | 0.1 | −4.974 × 10⁻³ | 1.0000 |
| 55–100 M | 0.5 | −2.488 × 10⁻² | 0.9997 |
| 233–400 M | 0.1 | −5.164 × 10⁻⁴ | 1.0000 |

With no spin the orbits precess as exact Schwarzschild's, to 10⁻⁶. Step 1.3's twist and the many-body model agree for
one body.

## 5. Waves

**5.1 Radiation reaction** ([Part 5](../part5/losing-energy-through-the-flow.md)). Far from the bodies, Einstein's evolution equation for space is a
wave equation, and the flow drops out of it: waves are space alone. The energy they carry off leaves through the
flow: the radiation-reaction potential, put into Bernoulli's equation, changes the flow slightly, and the bodies,
moving with their space, feel it. The Hulse–Taylor pulsar's orbital period then shrinks at 1.0000 ± 0.0001 of general
relativity's rate.

**5.2 The waves carried** ([Part 5](../part5/carrying-the-waves.md)). The wave equation is solved as a field,
with the bodies and the stress between them as its source, in place of the quadrupole formula. Far away it gives the
quadrupole formula, and half of the wave comes from the stress. At the bodies, the part of the field that does work on
them is Burke and Thorne's potential, so step 5.1's reaction now comes from the waves. With it, the pulsar's period
shrinks at 1.00002 of general relativity's rate. With the bodies' source to the first order beyond Newton, and the
wave crossing the flowing space round the binary, the field gives general relativity's flux to that order with its
tail. A binary drained at that flux speeds up at $-2.903x$ against general relativity's $-2.899x$. At the second
order beyond Newton, space from the flow alone lacks a part that the field's own stress makes, and a binary then moves
as in Wilson and Mathews' approximation, not general relativity. Near the bodies the carried field is that part.

**5.3 The near zone fed back** ([Part 5](../part5/the-second-order.md)). The carried field's part near the
bodies is added to the space they move in. Its pull, worked out from the field's source, is a known shape and three
numbers found by integrating over the field, and with it the flow's Hamiltonian becomes general relativity's at the
second order, term by term. A circle's energy and an eccentric orbit's turning then match general relativity's. The
flow's own second-order terms come from the same equations as the first order's. Solved for two bodies on a circle,
with the bodies shrunk to points, they give each body's clock as Wilson and Mathews' approximation does without the
carried field, and as general relativity does with it. The same part of the field, with the field's own energy and momentum, goes into
the waves' source at that order, and the energy the waves carry then comes out as general relativity's, piece by
piece ([Part 5](../part5/the-waves-at-the-second-order.md)). Left out of the waves' source, it costs about 9
orbits from 10 Hz.

## And Part 6

Hawking and Unruh radiation add nothing to the model. A hole's temperature is set by how steeply the flow speeds up
at its horizon, and [Part 6](../part6/index.md) follows that from the flow as it already is.

## 7. The expanding universe

**7.1 Space with a density** ([The Expanding Universe](../part7/index.md), [Round a Star](../part7/round-a-star.md),
[Light Across the Universe](../part7/light.md)). The rule of step 1.2 is kept as it is, and space is given a small
density, with weight, that stays the same as space spreads. Space of one density flows at $u = Hr$, with
$H^2 = 8\pi G\rho/3$: Hubble's law and Friedmann's equation. Because the density does not thin, the flow is steady,
and a steady flow outward pushes. Round a star the flow is $u^2 = 2GM/r + H^2r^2$, exact Schwarzschild and de
Sitter, turned round at a seam at the zero-gravity radius with no matter needed on it. With matter as well, light
sent through the flow is reddened by the growth of the universe to a part in a million, and far supernovae are as
faint as the Pantheon sample measures. The density is put in at its measured value.

## Not yet run

- **Bodies off circles.** For an eccentric binary the flow is built in time, and each body moves with its own space to
  about 10⁻⁸ of its speed. By step 4.1 the bodies move by general relativity's two-body equations. An eccentric binary followed with those equations turns by general relativity's amount, and the pair's centre stays put. No binary has been stepped through the flow itself, orbit after orbit. The Nordtvedt effect needs a pair falling in a third body's field, which has not been run, so its absence is argued.
- **Spin off the plane.** The engine is planar, so frame dragging's tilt of an orbit (LAGEOS, Gravity Probe B) isn't
  run; step 4.2's equatorial orbits match exact Kerr's to the first order in the spin.

!!! example "Going further"
    - [The Discarded Models](../rabbit-holes/discarded-models.md): the steps that were not kept.
    - [Models](../tools/models.md): the code for each step.
    - [Prior Work](../references/prior-work.md): each step against the published literature.

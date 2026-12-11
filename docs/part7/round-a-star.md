# Round a Star

!!! abstract "Key points"
    - Round a body, model 7.1's flow is $u^2 = 2GM/r + H^2r^2$, and it is exact general relativity. The pull turns into a push at the zero-gravity radius: 111 parsecs for the Sun alone, and 1.4 to 1.8 million parsecs for the Local Group of galaxies, close to the distance astronomers find.
    - Inside the Solar System the push is far too small to measure: 8 × 10⁻²³ of the Sun's pull at the Earth.
    - For space to fall in near the star and flow out far away, the flow turns round at a seam. Einstein's equations need no matter there, and the model's rule for crossing a seam gives the right path through it.
    - Light peels away from the universe's horizon at the rate $H$, as it peels away from a black hole's. That gives the horizon a temperature, 2 × 10⁻³⁰ kelvin.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [General Relativity](../explanatory-notes/general-relativity.md): Einstein's equations, and what counts as a source of gravity.
    - [Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md): whose clocks set the time, and what does not depend on the choice.

## The flow round a star

[The Expanding Universe](index.md) filled space with dark energy and nothing else. Now put a body of mass $M$ in
the middle. The mass inside a sphere is the body's mass and the mass of the space, and the rule gives

$$
u^2 = \frac{2GM}{r} + H^2 r^2
$$

The study checks that this flow, in flat space, satisfies Einstein's equations with dark energy exactly. It is the
known solution for a single body in a universe with dark energy, Schwarzschild and de Sitter's, in flowing form.

The pull on a thing at rest in space is the rate at which $\tfrac12u^2$ changes with distance, which is
$GM/r^2$ inward and $H^2r$ outward. Near the body it is Newton's. Far away it is dark energy's push. They cancel
at the **zero-gravity radius**,

$$
r_0 = \left(\frac{GM}{H^2}\right)^{1/3}
$$

which is also where the flow is slowest.

| Body | Zero-gravity radius | Slowest flow, at that radius |
| --- | --- | --- |
| The Sun | 111 parsecs | 10.8 m/s |
| The Milky Way (1.3 × 10¹² solar masses) | 1.2 million parsecs | 118 km/s |
| The Local Group of galaxies (2 to 4 × 10¹² solar masses) | 1.4 to 1.8 million parsecs | 136 to 171 km/s |

The Sun's figure means nothing in practice. The nearest star is 1.3 parsecs away, so long before 111 parsecs the
Sun's flow has given way to the galaxy's. The figure for the Local Group is one that astronomers use: nearby
galaxies beyond about that distance are seen moving away from us, and those inside it are not.
[Chernin and others](https://arxiv.org/abs/0902.3871), with a slightly larger density for dark energy, put it at
1.3 to 1.6 million parsecs.

## Nothing to measure nearby

Inside the Solar System dark energy does nothing that could be measured. Its push is 8 × 10⁻²³ of the Sun's pull at
the Earth and 2 × 10⁻¹⁸ at Neptune, and even at the distance of the nearest star it is only 1.6 × 10⁻⁶. Every test
in Parts 1 to 6 was run with space at rest far away, and at the sizes of those tests, from the Solar System to a
binary pulsar, dark energy's push is far below anything they could detect.

## Which way does it flow?

The flow $u^2 = 2GM/r + H^2r^2$ has a difficulty that the flow round a star alone does not have. Its speed is
never zero. It is least at the zero-gravity radius, 10.8 m/s for the Sun, and it grows in both directions from
there. A flow in flat space that never stops must go the same way everywhere.

| The flow is | Near the body | Far away |
| --- | --- | --- |
| inward everywhere | a black body, with space falling in | a universe that is falling together |
| outward everywhere | a white body, with space flowing out ([White Holes](../part1/white-holes.md)) | a universe that is flying apart |

Neither is a star in the universe we see, which needs space to fall in near the star and to flow out far away.
[Volovik](https://arxiv.org/abs/2209.02698) makes the same point.

## A seam round every star

Keep the speed and turn the flow round at the zero-gravity radius. The speed is the same on both sides and the
direction is opposite, so space leaves the sphere both ways. That is what happens at the seam between two bodies
([What a Seam Means](../seams/meaning.md)), where space is made. Every body in an expanding universe would then sit
inside a closed seam, a sphere at its zero-gravity radius where new space wells up and flows both inward and
outward.

The first question is whether Einstein's equations allow it. A sudden change across a surface usually needs
something on the surface to cause it, a thin shell of matter. The test is to look at the surface from each side and
compare two things: its own geometry, and the way it bends within spacetime. If both agree, no shell is needed. The
study makes that comparison by algebra, for a sphere of any radius, with the inward flow on one side and the
outward flow on the other. Both agree exactly. The reason is short, and the box gives it.

??? derivation "Why the seam needs no shell"
    Model 7.1's flow round a star has the speed $u$ given by $u^2 = 2GM/r + H^2r^2$. It is inward on one side of the
    seam and outward on the other. Flowing space, either way, has the interval

    $$
    ds^2 = -c^2\,dT^2 + \left(dr \pm u\,dT\right)^2 + r^2\,d\Omega^2
    $$

    with the plus sign for the inward flow and the minus sign for the outward one, and $T$ the flow's time, kept by
    clocks moving with space. Changing to the time $t$ of clocks held still, with $dT = dt \pm u\,dr/(c^2 - u^2)$, turns
    either one into

    $$
    ds^2 = -\left(1 - \frac{u^2}{c^2}\right)c^2\,dt^2 + \frac{dr^2}{1 - u^2/c^2} + r^2\,d\Omega^2
    $$

    This is the same on both sides, and it is general relativity's solution for a star in dark energy, the
    Schwarzschild–de Sitter spacetime. So the two flows are one spacetime, and the sphere of the seam is one surface in
    it. Its own geometry, and the way it bends, cannot differ from one side to the other. All that changes is which
    clocks are used, which is the jump in time at the seam. The change of time needs $u$ less than $c$, which holds at
    the zero-gravity radius and far beyond it.

So the seam costs nothing. The inward flow and the outward flow are two descriptions of the same empty spacetime,
and what changes at the seam is only whose clocks are used. It is the
[fold in time](../seams/meaning.md#a-fold-in-time) of the seam between two bodies, wrapped into a sphere.

The second question is whether the model's rule for crossing a seam gives the right path. The study throws a body
outward through the seam, with a set energy, and reads the body's own clock when it arrives. The case is a strong
one, a black hole with dark energy made far stronger than the real thing, so that the flow at the seam is 0.64 of
the speed of light each way. The body travels from 2 to 8 Schwarzschild radii, and its clock is worked out four
ways.

| | The body's own time for the trip, in units of the Schwarzschild radius over $c$ |
| --- | --- |
| Exact general relativity | 9.52267 |
| The model, with the flow seamed | 9.52267 |
| The model, with the flow inward everywhere | 9.52267 |
| The model, with the flow outward everywhere | 9.52267 |

The four agree to better than a part in ten million, and the body's energy is the same after the seam as before it.
The body cannot tell which flow was used, because they are the same spacetime.

The algebra holds for a sphere of any radius, so the seam could be put anywhere. The zero-gravity radius is the
natural place, because the flow is slowest there and the jump is smallest: 21.5 m/s across the Sun's seam, and
235 km/s across the Milky Way's. In the Interlude a seam was where two bodies' flows met. Here a seam is needed
round a single body, as soon as the universe is expanding.

## Two horizons at once

The flow reaches the speed of light twice: close in, at the black hole's horizon, and far out, at the universe's.
For any real body the two are too far apart to draw together. The Sun's would be 3 kilometres and 17.5 billion
light years. So this run makes dark energy far stronger than it is. The hole has 4 million solar masses, and dark
energy alone would put the universe's horizon ten Schwarzschild radii away. In units of the Schwarzschild radius,
the hole's horizon is at 1.01, the seam at 3.68 and the universe's horizon at 9.46.

The picture shows distance across and time upward, as the light cone pictures in
[Black Holes](../part1/black-holes.md) do, with the hole at the right. The thin lines are the paths of space. Each
small cone shows where light sent from that point can go. Press play.

<iframe src="../../viewer/index.html?player&run=../runs/darkEnergyRuns/darkEnergyRuns_seam.full.json" width="100%" height="560" loading="lazy" title="A hole in dark energy: the flow with a seam"></iframe>

*The seamed flow. Two fallers start just inside and just outside the seam and move with the space, one into the hole and one away past the universe's horizon. Light sent outward from near the hole (orange) and light sent inward from far out (purple) both cross the seam.*

Inside the seam every cone leans towards the hole, and inside the hole's horizon it leans so far that even outward
light falls in. Outside the seam every cone leans away, and beyond the universe's horizon even inward light is
carried off. At the seam the cones switch from leaning in at 0.64 of the speed of light to leaning out at the same
speed, and the paths of light bend sharply there. The bend is in the picture and not in the light. It is the fold
in time: the two sides draw the same light against different clocks.

Each path was followed by the model's simulator, and each arrives within two parts in ten million of the time that
the flow's own equation gives.

## The far horizon's glow

[Part 6](../part6/index.md) found that light sent outward from just outside a black hole's horizon peels away from
it slowly at first, its distance from the horizon multiplying at a steady rate. The rate is the slope of the flow's
speed at the horizon, and that steady stretching is what gives a horizon a temperature.

The universe's horizon is made the same way, so the same study was run on it. With dark energy alone the flow is
$u = Hr$, whose slope is $H$ everywhere. Light sent inward from just inside the horizon was followed by the model's
simulator, from a millionth of the horizon's radius inside it to a thousandth. Its distance from the horizon
multiplies at the rate $H$, to 4 parts in 100 million.

That rate gives a temperature of 2.2 × 10⁻³⁰ kelvin, far too small to measure. It is the temperature Gibbons and
Hawking found for a universe of dark energy in 1977, $kT = \hbar H/2\pi$, and
[Parikh](https://arxiv.org/abs/hep-th/0204107) derives it in the flowing form used here. As in Part 6, the
radiation itself is quantum mechanics, which the model does not include. The model gives the rate, and the step
from the rate to a temperature is Gibbons and Hawking's.

With the hole in the middle there are two horizons and two rates. In the strong case drawn above, light peels off
the hole's horizon at 0.4797 and off the universe's at 0.0890, in units of $c$ over the Schwarzschild radius. Each
is the flow's slope at that horizon, to better than a part in ten thousand. Which clock a temperature
should be measured against, when there is no place far away where space is at rest, is a real question in the
subject, and [Other Flows in Dark Energy](../rabbit-holes/dark-energy-space.md) takes it further.

!!! example "Going further"
    - [Other Flows in Dark Energy](../rabbit-holes/dark-energy-space.md): a second exact flow round a star in dark energy, with space at rest at the zero-gravity radius, and a star in a universe that holds matter as well.
    - [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md): orbits near the zero-gravity radius, the galaxies round our own, and two galaxies together.
    - [Volovik, Painlevé–Gullstrand coordinates for Schwarzschild–de Sitter spacetime](https://arxiv.org/abs/2209.02698): the flow round a body with dark energy, and its change of direction.

*The code: studies/space_as_substance.py, part C, for the flow round a star and its check against Einstein's
equations. studies/dark_energy_checks.py, parts 1 and 6, for the seam and the horizons' rates.
studies/dark_energy_runs.py, part 1, for the player; its runs use the model's second-order momentum step, with each
step a thousandth of the distance over the speed of light, and agree with the runs at half that step.*

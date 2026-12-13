# A White Hole's Horizon

!!! open-passage "Open passage"
    Part 6 found a black hole's temperature from how fast the flow speeds up across its horizon. A white hole's flow speeds up just as steeply, so the same measure gives it the same temperature. But at a white hole's horizon light piles up instead of peeling away, and what is known about the quantum side finds a runaway there, not a glow. The flow model has no quantum fields, so the passage is left open where they begin.

!!! abstract "Key points"
    - Light sent towards a white hole piles up on its horizon from both sides, at the same rate as light peels off a black hole's horizon.
    - Waves that pile up are squeezed to ever shorter wavelengths. This is the mirror of the stretching behind Hawking radiation, and it is why white holes are thought to be unstable.
    - A clock held still near a white hole needs the same push as near a black hole, and sees the same temperature. For a hole in balance with its surroundings, the two cannot be told apart.
    - A spinning white hole is Hamilton and Lisle's river flowing out, with its twist turning the other way.
    - Inside every spinning black hole there is a horizon that gathers light in the same way as a white hole's.

[White Holes](../part1/white-holes.md) met the time reverse of a black hole: space flowing *out* of a hole at the
escape speed, $u = c\sqrt{r_s/r}$, at the speed of light at the horizon and faster inside it.
[Part 6](../part6/index.md) found that a black hole's temperature is set by one feature of its flow, how fast it
speeds up as it crosses the horizon, $|du/dr| = c/(2r_s)$. Put into Unruh's formula, that gives Hawking's
temperature.

The white hole's outflow changes across its horizon at exactly the same rate. It is the same flow, with its arrows
reversed. So Unruh's formula gives a white hole Hawking's temperature too. The question is whether that number means
anything. Part 6 explained *why* the speeding-up sets a temperature, by what it does to light sent out from near the
horizon. So the place to look is what a white hole's horizon does to light.

## Light piles up on the horizon

At a black hole, light sent outward moves out through space at $c$ while space falls in at $u$. Just outside the
horizon the light gains on the hole very slowly, and its distance from the horizon grows by a factor of $e$ every
$2r_s/c$: it peels away.

At a white hole the space flows out, so the light to watch is the light sent *in*. It moves in through space at $c$,
while space carries it out at $u$, so it closes on the hole at $c - u$. Far out that is nearly $c$. At the horizon it
is zero. Just outside, it is in proportion to the light's distance from the horizon:

$$
\frac{d}{dt}(r - r_s) = u - c \approx -\left|\frac{du}{dr}\right|_{r_s}(r - r_s)
$$

So the light's distance from the horizon *shrinks* by a factor of $e$ every $2r_s/c$, the same rate at which light
peels off a black hole's horizon, run the other way. Light sent in from outside creeps towards the horizon for ever
and never reaches it. Inside the horizon, space flows out faster than light, so light sent in is carried *out*, and it
closes on the horizon from below in the same way.

![Light sent in near a white hole's horizon, against the white hole's time: space flowing out (faint lines); light sent in from outside curving in towards the horizon and then rising almost vertically beside it; light sent in from inside carried out towards the horizon and rising beside it from the other side](images/gathering.svg)

*Light sent in near a white hole's horizon, drawn from exact general relativity. From outside it creeps in towards
the horizon. From inside it is carried out towards it. Both gather at the horizon. This is the mirror image of
Part 6's picture of light peeling off a black hole.*

The simulation sends light straight in towards a white hole of one solar mass, from three places outside the horizon
and three inside it, and follows each ray until it is a billionth of a Schwarzschild radius from the horizon:

<iframe src="../../viewer/index.html?player&run=../runs/whiteHorizon/whiteHorizon.full.json" width="100%" height="440" loading="lazy" title="Light gathering at a white hole's horizon"></iframe>

*Each ray's distance from the horizon (on a log scale, in Schwarzschild radii) against time (in $r_s/c$). Blue: sent
in from 3, 2 and 1.5 $r_s$, outside. Orange: sent in from 0.9, 0.6 and 0.3 $r_s$, inside, and carried out. Near the
horizon every line is straight and falls at the same slope: the distance shrinks tenfold every 4.6 $r_s/c$.*
[Open full screen](../../viewer/index.html?run=../runs/whiteHorizon/whiteHorizon.full.json){ target=_blank }

| Light sent in from | Its distance from the horizon shrinks at | Against the expected |
| --- | --- | --- |
| 3, 2 and 1.5 $r_s$, outside | 0.49999 $c/r_s$ | 0.5 |
| 0.9, 0.6 and 0.3 $r_s$, inside | 0.50001 $c/r_s$ | 0.5 |

*(Measured while each ray is within a thousandth of $r_s$ of the horizon. Halving the step changes nothing in these
figures. The last digit is the slight curve in the rays' approach over that range, outside one way and inside the
other.)*

The rays sent in from outside reach each distance when exact general relativity says they should, to within
$1.7\times10^{-7}\,r_s/c$, all the way down to a millionth of a Schwarzschild radius from the horizon.

So the white hole's horizon does the opposite of the black hole's. A black hole's horizon spreads light out from
itself. A white hole's horizon gathers light onto itself, from both sides.

## Squeezed without limit

On Part 6's page, the light that peels away is stretched: any wave sent out from near the horizon has its wavelength
grow exponentially, and that stretching is the heart of Hawking's calculation. At a white hole the opposite happens.

Send two flashes of light in towards a white hole, one a hundredth of $r_s/c$ after the other, and watch the gap
between them in the flowing space. That gap is the wavelength that observers carried out with the space would
measure:

| Time ($r_s/c$) | The gap between the flashes ($r_s$) | Shorter than at $t = 1$ by | Shorter than $5\,r_s/c$ before by |
| --- | --- | --- | --- |
| 1 | $3.8\times10^{-3}$ | 1 | |
| 5 | $1.8\times10^{-3}$ | 2.1 | 2.1 |
| 10 | $2.6\times10^{-4}$ | 15 | 6.9 |
| 15 | $2.3\times10^{-5}$ | 167 | 11.3 |
| 20 | $1.9\times10^{-6}$ | 2,018 | 12.1 |
| 25 | $1.5\times10^{-7}$ | 24,570 | 12.18 |
| 30 | $1.3\times10^{-8}$ | 299,400 | 12.19 |

*(At first the flashes are still far from the horizon, and the gap shrinks more slowly. Once they are close to it,
each $5\,r_s/c$ shortens it by $e^{2.5} = 12.18$.)*

Any wave falling towards a white hole is squeezed in the same way, to ever shorter wavelengths and ever higher
energies, without limit. The stretching that makes a black hole glow becomes, at a white hole, a squeezing that
never stops.

## What is known about this

The flow picture agrees with what general relativity and quantum theory have found about white holes.

- **The white hole cannot last.** In 1974 Douglas Eardley showed that matter falling towards a white hole piles up
  at its horizon, and that the white hole turns into a black hole. The piling-up is the gathering shown above.
  Twenty years later Claude Barrabès, Patrick Brady and Eric Poisson found that what kills the white hole is the
  gravity of the matter that piles up, rather than the squeezing by itself. The light in the simulation has no
  gravity of its own, so it shows the piling-up and not what follows.
- **Its quantum fields run away.** Also in 1974, Yakov Zel'dovich, Igor Novikov and Alexei Starobinsky found that the
  energy of quantum fields grows without limit at a white hole's horizon. In 1980 Robert Wald and Sriram Ramaswamy
  found that a white hole whose horizon comes to an end sends out an infinite flux of particles. So the answer to
  "what would a white hole's radiation be?" is not a gentle glow at Hawking's temperature. It is a divergence, the
  quantum form of the squeezing above.
- **In the laboratory, a white hole's horizon is tame.** Water flowing against waves in a tank can stop them, which
  makes a white hole's horizon for the waves. Experiments in Vancouver in 2011 and in Poitiers in 2016 found the
  stopped waves turned into pairs of waves at a rate set by the flow's gradient, as Unruh's formula says. In water
  the squeezing stops, because short waves travel at a different speed from long ones, and a short enough wave
  escapes the horizon. Light has no such limit, and that is the difference between the tame horizon in the tank and
  the runaway at a white hole.

## The clock held still

[Part 6](../part6/index.md#the-view-from-a-clock-held-still) had a second route to the temperature: a clock held still
just outside the horizon. It has to push hard to stay put, so it sees empty space as warm, and seen from far away its
glow comes to Hawking's temperature. What sets the push is the acceleration of space, $g = u\,du/dr$. Reverse the
flow and both $u$ and $du/dr$ change sign, so $g$ does not change. A clock held still near a white hole needs exactly
the same push, and sees the same temperature.

So the number does mean something for a white hole, in one situation. Put a hole in a box full of radiation at its
own temperature, so that it takes in as much as it gives out. Stephen Hawking argued in 1976 that a hole in that
balance looks the same whichever way time runs, so that a black hole and a white hole cannot then be told apart. What
a white hole cannot do is what a black hole does in empty space, glowing steadily outwards.

Part 6's account of where the energy comes from shows why. A pair from the vacuum is separated at the horizon, and
the partner with negative energy can exist only where space flows faster than light. A black hole's inside keeps it.
A white hole's inside is the region that everything leaves. Its partner is carried out onto the horizon, and gathers
there with everything else.

## A spinning white hole

[Rotating Black Holes](../part1/rotating-black-holes.md) described a spinning hole as Hamilton and Lisle's river:
space flowing straight in, with a twist that turns whatever it carries. Run backwards in time, the river flows out,
and the way a motion round the hole tilts the river's flow is reversed. The twist itself is a rotation, and reversing
time does not change a rotation. That reverses the hole's spin, so it gives a white hole spinning the other way. To
get one spinning the same way, the picture must also be mirrored, which puts the tilt back as it was and turns the
twist the other way. So a white hole with the same spin should be the river flowing out, with its twist reversed.

The simulation tries every way of running the river backwards on a hole of 4 million solar masses spinning at 0.9 of
the most it can, and compares light passing it with exact Kerr, the same comparison as on Rotating Black Holes. The
bend from far away to far away does not depend on how clocks are set, and outside its horizon a white hole has a
black hole's geometry, so exact Kerr's bend is the right answer for both:

| The river | Light's bend against exact Kerr's, the largest difference |
| --- | --- |
| The black hole's river, flowing in (as on Rotating Black Holes) | $2\times10^{-5}$ |
| Run backwards and mirrored: the twist reversed | $9\times10^{-6}$, and $5\times10^{-6}$ at half the step |
| Run backwards and mirrored, but the twist kept | 30% |
| Run backwards, not mirrored: the twist kept | 28%, but $9\times10^{-6}$ against a hole spinning the other way |
| Run backwards, not mirrored, and the twist reversed | 1.2% |
| Run backwards and mirrored, with no twist | 13% |

Both predictions hold. Run backwards and mirrored, with the twist turning the other way, the river matches exact
Kerr as closely as the black hole's river does, and its small difference shrinks when the step is halved, as the
river model's own step does. Run backwards alone, it matches exact Kerr for a hole spinning the other way just as
closely. The other ways are wrong by between one and thirty per cent.

*(Distances here are in units of $GM/c^2$, written $M$. Light starts and ends 10,000 $M$ from the hole, using the river model's own step, which is the
only one with a twist. The simulator's momentum step follows the geometry's paths directly, with no twist to choose,
and on the mirrored outflow it matches exact Kerr to $1.4\times10^{-6}$, which does not change at half the step: that
is the error from starting the light only 10,000 $M$ out.)*

Light sent straight in towards the spinning white hole comes to hover at $1.43589\,M$, which is Kerr's outer
horizon, and is still there after 400 $M/c$. It does not stop at $2M$, where the river reaches the speed of light in
the equator: that is the edge of the ergosphere. The ergosphere, the frame dragging and every path past the hole are the same as a spinning black
hole's, because they belong to the geometry outside, which a white hole shares.

## A white horizon inside a spinning black hole

A spinning black hole has a second horizon, inside the first. The simulation sends light outward inside a black hole
spinning at 0.9, from between the two horizons and from inside the inner one, along the paths that general relativity
singles out as outgoing. The light gathers at the inner horizon from both sides, as light gathers at a white hole's
horizon. It comes to rest at $0.564110\,M$, where exact Kerr puts that horizon.

How fast it gathers is set by the inner horizon's own rate, its *surface gravity*, which for this hole is
$0.38635\,c/M$:

| Light sent out from | Its distance from the inner horizon shrinks at | At half the step | At a quarter |
| --- | --- | --- | --- |
| 1.0 $M$, between the horizons | 0.38487 $c/M$ | 0.38486 | 0.38486 |
| 0.4 $M$, inside the inner horizon | 0.38782 $c/M$ | 0.38783 | 0.38783 |
| the two, averaged | 0.38635 $c/M$ | 0.38635 | 0.38635 |

*(The rate is measured while the light is between $10^{-4}$ and $10^{-2}\,M$ from the inner horizon. Over that range
the approach curves slightly, one way from each side, so each side is 0.4% out in opposite directions, and their
average matches the surface gravity.)*

So inside every spinning black hole there is a horizon of the white hole's kind. Known physics finds the same
runaway there. In 1968 Roger Penrose pointed out that light falling into a hole with an inner horizon is squeezed
without limit as it reaches that horizon, and in 1973 he and Michael Simpson worked this through for a charged hole.
In 1990 Eric Poisson and Werner Israel showed that what falls in piles up there and its energy grows without limit.
They called it *mass inflation*.

Unlike at a white hole, the river does not slow back below the speed of light at the inner horizon. In the equator its
speed goes on rising all the way in. The gathering there comes from the twist and the shearing of space that the
river carries, not from its speed alone.

## Why it is a rabbit hole

The flow model shows the classical setting of Hawking radiation, the flow and what it does to light, and the step
to the radiation itself is quantum mechanics. For a white hole the classical setting is clear: the horizon gathers
light and squeezes it without limit, at the same rate that a black hole's horizon stretches it. What the quantum
fields then do is outside the model, which is why the passage is left open. Nothing in the main text needs it.

*The code: studies/white_horizon.py (light at the white hole's horizon against exact general relativity, the
squeezing, the spinning white hole against exact Kerr, and the inner horizon); the diagram:
scripts/draw_diagrams.py.*

!!! example "Going further"
    - [References: white holes and inner horizons](../references/references.md#white-holes-and-inner-horizons): the papers on the white hole's instability, its quantum fields, the water-tank experiments, and the inner horizon's instability and mass inflation.

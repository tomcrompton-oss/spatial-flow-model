# One Potential

!!! abstract "Key points"
    - Model 3.2 keeps one potential for all the bodies, with no constant chosen for any one of them.
    - With space curved and the flow's small corrections (model 3.3), the Moon's orbit turns as general relativity says, to within 1%.
    - Light past the Sun and past a moving Jupiter also agree with general relativity.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Orders of Approximation](../explanatory-notes/orders.md): what "to the first order beyond Newton" means.
    - [Units, Angles and Small Numbers](../explanatory-notes/units.md): seconds of arc, light-seconds and "parts in 10⁸".

[Carrying the Flow](carrying-the-flow.md) ended with two models that were not kept. The turning flow, model 3.B,
passes Newton's gravity round the moving Earth and lunar laser ranging's Sun term. With space curved, model 3.C, it
also passes light grazing the Sun. Every one of those tests looked at light, or at something held still near the
Earth. This page starts with the two tests that rule both models out, and then builds the model that is kept. The
first test follows something that moves through the flow for months.

## The test: the Moon's slow turn

A spinning gyroscope carried round the Sun doesn't keep pointing the same way. General relativity says it turns,
slowly, by an amount that depends on its speed through the Sun's field: de Sitter's precession. The Earth and Moon
together are such a gyroscope, and the Moon's orbit is its spin. Going round the Sun once a year, the Moon's orbit
turns by 19.2 milliarcseconds (mas) a year more than Newton says. Lunar laser ranging, timing laser pulses to the Moon
and back for fifty years, measures that to better than 1% ([Williams, Turyshev and Boggs, 2004](../references/references.md#measurements)).

![The Sun with the Earth's orbit round it, and the Earth at four places a quarter of a year apart. At each, the Moon's orbit is drawn as an ellipse with its long axis marked, against a fixed direction; the axis has turned a little further at each place: de Sitter's precession, hugely exaggerated](images/desitter.svg)

*The Moon's orbit at four places a quarter of a year apart. Its long axis has turned a little further at each: de Sitter's precession, hugely exaggerated.*

The simulation runs the Moon round the Earth for 90 days, with the Earth going round the Sun, through each model's
flow. The comparison then takes three steps.

1. The simulation finds the general-relativity Moon that lies closest to the model's. That Moon may start anywhere, and its orbit's turn may be any share of de Sitter's.
2. $k$ is the share of de Sitter's turn that the model's Moon is missing. $k = 0$ means the model's Moon turns as general relativity's does. $k = 1$ means it has none of de Sitter's turn.
3. Whatever still doesn't match is what is "left after the fit", in metres.

One more step picks out relativity's part. Each model is run twice, with the speed of light as it is and with it a thousand times larger. With light that fast, relativity all but vanishes. So the difference between the two runs is relativity's part alone, and any error in the model's Newtonian part cancels. That difference is added to Newton's Moon before the fit. General relativity run the same way gives $k = -0.001$ and 0.5 mm left: that is the floor of the method.

| The Moon over 90 days | $k$ (0 = general relativity) | Left after the fit |
| --- | --- | --- |
| General relativity (the check) | −0.001 | 0.0005 m |
| 3.B The turning flow | +0.47 | 0.28 m |
| 3.C The turning flow, space curved | +0.48 | 0.28 m |

The turning flow's Moon turns about half as much as it should, and curving space doesn't change that. Lunar laser
ranging would see it at once.

## A second test: light past a moving Jupiter

On 8 September 2002, Jupiter passed 3.7 arcminutes from a distant quasar, about 14 of its own radii. Radio telescopes across the
Earth timed the quasar's signal and measured how far Jupiter bent it, including the small part that comes from
Jupiter's motion, about 50 microarcseconds (µas), with positions good to about 10 ([Fomalont and Kopeikin, 2003](../references/references.md#measurements)).

![A quasar far away on the left and radio telescopes on the right. Two rays travel between them: one passing close to Jupiter, which moves across at 13 km/s, bent towards it; and a reference ray passing 100 Jupiter radii out. The telescopes measure the angle between the two rays where they arrive](images/jupiterrays.svg)

*Two rays from a quasar reach the same telescopes, one passing close to the moving Jupiter and one passing 100 Jupiter radii out. The telescopes measure the angle between them.*

The simulation sends two rays from far away past Jupiter, on its orbit round the Sun, to one observer: one close to
Jupiter and one 100 Jupiter radii out. Each ray starts 0.6 AU before Jupiter and ends 0.6 AU beyond it. It compares the angle between them with general relativity's.

| Light passing Jupiter at | Jupiter held still, space curved (2.2) | Jupiter moving, the turning flow, space curved (3.C) |
| --- | --- | --- |
| 1 Jupiter radius | 0.1 µas off | 9.1 µas off |
| 10 Jupiter radii | 0.1 µas off | 23.4 µas off |

With Jupiter held still, Part 2's flow passes. With Jupiter moving, the turning flow is off by twice the radio
telescopes' precision at 10 Jupiter radii, and is only just inside it at 1 Jupiter radius.

Rays of 0.6 AU are as long as the simulation can take. With rays of 2 AU, general relativity itself, written in the
model's time and run through the same simulation, comes out 13 microarcseconds from general relativity at 1 Jupiter radius. So
longer rays would test the simulation, not the model.

## Why: the constant

Both tests point back to the constant the turning flow chose. [Carrying the Flow](carrying-the-flow.md#two-bodies-going-round-each-other) gave the rule for the flow's speed,

$$
\frac{u^2}{2} - \frac{\partial S}{\partial t} = \Phi + J
$$

which is Bernoulli's equation for a flow with no swirl. With the bodies still, the first term is zero and this is Part
2's rule, with $J = 0$. The turning flow chose $J$ below zero, so that the Earth's flow is its own, and that constant
reshapes the whole flow: the Sun's flow stops two thirds of the way to the Earth, and the Earth's region reaches out to
meet it. Curved space hid that from light past the Sun, which sees only the flow's speed. The Moon, and light past a
moving Jupiter, still see it.

## The model: one potential

![Two panels, the Sun and the Earth. Left, the turning flow with its constant: space flows in towards the Sun only out to a dashed circle two thirds of the way to the Earth, where the Sun's flow stops, and the Earth's region of flow reaches out to meet it. Right, one potential with no constant: space flows in towards the Sun from everywhere, and the Earth's region is only its own small neighbourhood](images/onepotential.svg)

*Left, the turning flow with its constant: the Sun's flow stops two thirds of the way to the Earth. Right, one potential with no constant: space flows in towards the Sun from everywhere.*

The fix is to go back to Parts 1 and 2: $J = 0$. The flow, steady in the frame turning with the bodies, is then one
potential over the whole plane. No flow stops, and the Sun's paths reach everywhere. Space is curved across the flow,
as in Part 2.

That isn't a guess either. [Deriving Curved Space](../part2/deriving-curved-space.md) took general relativity for
bodies at rest and measured its time by clocks falling with space, and found the flow model: clocks slowed only by
their speed through space, a potential flow keeping $u^2/2 = \Phi$, and space stretched across it. The same steps
work with the bodies going round each other. They give Bernoulli's equation above with $J = 0$, the same clocks and
the same curved space, plus small corrections to the flow, of the first order beyond Newton, from the bodies' motion.
A run of light past Jupiter with those corrections in changes the result by 0.8 microarcseconds at 1 Jupiter radius and by 0.02 microarcseconds at 10 Jupiter radii, and those two figures are the same at half the step. That is far inside the 10 microarcseconds the test needs, so the light tests on this page are run without the corrections. For the Moon's orbit over months, they are kept.

So the tests below use two versions of the model. The light tests use the flow without the small corrections. The
Moon test uses the flow with them. With them, the model is general relativity's own description of the same bodies,
to the first order beyond Newton, with its time changed to the time kept by clocks falling with space. The Moon test
therefore checks that this change of time was made correctly, and that the simulation runs it correctly. It could not
have shown the model to differ from general relativity.

The corrections are small, but the Moon needs them. Without them, the same Moon test leaves the model's Moon 98 km
from general relativity's after the fit. With them it leaves 2.7 cm.

## The flow's corrections

There are three corrections. Each comes from general relativity's description of moving bodies, to the first order
beyond Newton, written in the time kept by clocks falling with space. None is fitted to a test.

| Correction | What it is | What fixes it |
| --- | --- | --- |
| The flow slowed slightly | Close to the bodies, the flow is a little slower than the escape speed: $u^2 = 2\Phi(1 - \Phi/c^2)$. Part 2 already had this for bodies at rest. | Clocks falling with space must keep the time. |
| A correction that keeps clocks slowed only by their speed | The flow needs one more small change, so that a clock is still slowed only by its speed through space. Part 2 has it for bodies at rest, as [model 2.3](../part2/corrected-flow.md). | The same rule about clocks, now with the bodies moving. In Einstein's equations it is Raychaudhuri's equation. |
| Each body's potential carried at its velocity | A moving body's potential moves with it. That adds a small flow along the body's velocity $\mathbf V$, of size $4GMV/rc^2$ at a distance $r$ from it. | Einstein's momentum constraint. |

The second correction is not only for moving bodies. For bodies at rest it is model 2.3
([The Flow Corrected](../part2/corrected-flow.md)), where it removes Part 2's one failure, a fast mass passing two
bodies. It is also needed wherever the flow does not run along the pull, as when a seam is closed round one body,
and with it the seam can be put anywhere ([Where a Seam Can Be](../seams/where.md#with-the-flow-corrected)).

Together they take the Moon test from 98 km to 2.7 cm. The third matters to the Moon on its own: with the first two kept and the third left out, the Moon keeps only a fifth of its de Sitter turn ($k = +0.81$), and 0.62 m is left after the fit. Later pages call the third one "the moving potentials".
Part 4 depends on it: without it, a binary of two equal masses turns a third as fast as it should.

## The tests it passes

| Test | Measured to | 3.C The turning flow, space curved | One potential |
| --- | --- | --- | --- |
| Light grazing the Sun, at 2 solar radii | 0.01 mas | ✅ 0.0012 mas over | ✅ 0.0000 mas |
| Light past moving Jupiter, at 1 Jupiter radius | about 10 µas | ✅ 9.1 µas off | ✅ 0.4 µas off |
| Light past moving Jupiter, at 10 Jupiter radii | about 10 µas | ❌ 23.4 µas off | ✅ 0.1 µas off |
| The Moon's de Sitter turn, $k$ | under 0.01 (the method resolves about 0.001) | ❌ +0.48 | ✅ −0.009 |
| The Moon over 90 days, left after the fit | the method's floor, 0.0005 m | 0.28 m | 0.027 m |

One potential passes everything the turning flow passed, and the two tests it failed. The Moon turns as general
relativity's does to within lunar laser ranging's 1%: $k = -0.009$, against the turning flow's half. That is a pass,
though only just. General relativity itself, run the same way, gives $k = -0.001$, and leaves 0.5 mm after the fit
where one potential leaves 2.7 cm.

That difference comes from the simulation, not from the model. One of the flow's small corrections is read from a
table worked out beforehand, and the table's coarseness leaves a little of the correction out. With a table twice as
fine, run at the 120 second step alone, one potential gives $k = -0.0005$ and leaves 0.8 cm. So over the months the
simulation covers, the model's Moon is general relativity's as closely as the table allows.

The difference shows plainly if general relativity's Moon, with its full de Sitter turn, is fitted to each model's
Moon, its start free, and the distance between them is followed day by day:

<iframe src="../../viewer/index.html?player&run=../runs/lapseMoonResiduals/lapseMoon_residuals.full.json" width="100%" height="480" loading="lazy" title="The Moon in each model against general relativity's"></iframe>

*How far each model's Moon is from general relativity's, with its de Sitter turn, over 90 days. The turning flow, flat
or with space curved (orange), is up to 1.8 m off: no start can make up for the turn it lacks. One potential (blue)
stays within 9 cm. General relativity itself, run the same way (grey, dotted), stays within 3 mm.*
[Open full screen](../../viewer/index.html?run=../runs/lapseMoonResiduals/lapseMoon_residuals.full.json){ target=_blank }

## Where it stops

Every test so far gave the bodies their paths: the Earth on its circle round the Sun, Jupiter on its orbit. Only the
Moon, a test body, moved by the flow. [Part 4](../part4/bodies-moved-by-the-flow.md) lets the bodies themselves move by each other's flow.

*The code: studies/lapse_moon.py (the Moon's orbit, fitted as studies/de_sitter.py does; run with order=4, the
Runge–Kutta rule, at 120 and 60 second steps; the plot from its residuals command), studies/light_two_rays.py
(light past Jupiter; run as light_two_rays.py 0.6 0.0005, the ray length in AU and the step), studies/lapse_moving.py (light past the Sun); the flows: engine/turning.py, and
engine/carried.py's FreeFallTurning (general relativity in the one potential's time; the Moon without the
corrections is the study's model "turning J = 0, Einstein's space") and ChiTable (the table; the
finer one was run from notes/review/scratch/moon27/lapse_kept.py).*

!!! example "Going further"
    - [Flows With Curl](../rabbit-holes/flows-with-curl.md): the other way out of the problem of one constant.
    - [One Time or Many](../rabbit-holes/one-time-or-many.md): light past Jupiter with the two sides' times kept apart, and with one time carried across between them.
    - [References: measurements](../references/references.md#measurements): lunar laser ranging, Cassini and the Jupiter experiment.

# 4.A Bodies in Each Other's Flow

!!! wrong-turn "Wrong turn"
    Each body is moved by the other bodies' flow, with its own left out. That works where one body is light, but an equal-mass binary's orbit turns 17% too fast.

*A model that was not kept. It is introduced in [Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).*

## The idea

Part 3 moved a light body, the Moon, with the space it is in. A body with a field of its own sits at the centre of
its own flow, where that flow is infinitely fast, so the same rule gives it no answer. The simplest way round that is
to leave each body's own flow out. Each body then moves as a light body would, in the flow that the *other* bodies
make.

![Two panels of the same pair of bodies. Left, A moves in B's flow: B's flow is drawn solid, A's own flow dashed and left out. Right, B moves in A's flow, its own flow left out](../part4/images/othersflow.svg)

*Left, A moves in B's flow, with A's own flow left out. Right, B moves in A's flow, with its own left out.*

## The flow it uses

One potential, model 3.2, cannot have one body's part taken out of it. It is one flow for the whole plane, and no
part of it belongs to one body more than another. So this model goes back to a flow built from each body's own: the
*carried flow*. Each body has a region, where its own pull is stronger than the others' tides. In that region space
flows in to the body as in Part 1, carried along at the body's velocity, with the other bodies' tides added.

The others add only their tides, not their whole flows, so this is not the sum of flows that Part 2 rejected as model
2.A. And it is not the turning flow, model 3.B, which is one potential flow for both bodies.

For two bodies, each moves in the other's flow, carried with it. Seen from the other body, that is the one-body flow
of Part 1.

## Why it was worth trying

It is the natural first rule. It avoids the infinite speed at a body's own centre without any new mathematics. And
when one body is very light the model is exactly Part 1's, which is exact general relativity.

## Why it fails

It fails three tests, and all three get worse as the two masses become alike.

### A binary's orbit turning

General relativity's orbit of two bodies doesn't close: its closest point, the periastron, moves round a little each
orbit. To the first order beyond Newton the rate is the same for any two masses with the same total:
$6\pi\,(GMn)^{2/3}/(c^2(1-e^2))$ radians each orbit ([Robertson, 1938](../references/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against)), with $M$ the total mass, $n$ the orbit's angular frequency and
$e$ its eccentricity. Binary pulsars measure it precisely. In the double pulsar, whose two masses are nearly equal,
it agrees with general relativity together with the pulsar's other timing effects ([Kramer and others, 2021](../references/references.md#measurements)).

The simulation runs the binary of [Bodies Moved by the Flow](../part4/bodies-moved-by-the-flow.md) for 12 orbits, at
2000 and 4000 steps an orbit, taken to zero step:

| Mass ratio | The orbit's turning / general relativity's |
| --- | --- |
| 1 (equal masses) | 1.166 |
| 0.1 | 1.055 |
| 0.01 | 1.007 |

With one body light the model is general relativity, as it has to be. As the masses become alike the orbit turns too
fast, 17% too fast at equal masses.

<iframe src="../../viewer/index.html?player&run=../runs/carriedBodies/binary_periastron.full.json" width="100%" height="460" loading="lazy" title="An equal-mass binary's periastron turning, the model against general relativity"></iframe>

*How far the equal-mass binary's closest point has turned, orbit by orbit, in seconds of arc: each body in the
other's flow (orange) against general relativity (grey, dashed).*
[Open full screen](../../viewer/index.html?run=../runs/carriedBodies/binary_periastron.full.json){ target=_blank }

### The pair's centre

In general relativity, as in Newton's mechanics, a pair of bodies doesn't push itself along: its momentum is kept,
and its centre stays put. In this model each body's pull comes from the other's flow alone, and the two pulls'
relativistic parts don't balance:

| Mass ratio | The centre of the pair |
| --- | --- |
| 1 | stays put (by symmetry) |
| 0.1 | accelerates at 0.17 m/s² |
| 0.01 | accelerates at 0.07 m/s² |

At mass ratio 0.1 the pair's centre moves 2,000 km in 13 orbits, about 80 minutes. A binary pulsar whose centre
accelerated like that would change its observed period, which the pulsars rule out ([Will, 2014](../references/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against)).

<iframe src="../../viewer/index.html?player&run=../runs/carriedBodies/binary_centre.full.json" width="100%" height="460" loading="lazy" title="A binary's centre of mass drifting off"></iframe>

*The centre of a binary of mass ratio 0.1, over 13 orbits. In general relativity it stays at the origin.*
[Open full screen](../../viewer/index.html?run=../runs/carriedBodies/binary_centre.full.json){ target=_blank }

### A pair falling

A bound pair has less energy than its two parts apart, so in general relativity it has less mass, and the pull on it
is less by the same amount: a pair falls towards the Sun exactly as a single body of its mass does. A difference is
measured by Nordtvedt's $\eta$: 0 in general relativity, and (4.4 ± 4.5) × 10⁻⁴ from lunar laser ranging ([Williams, Turyshev and Boggs, 2004](../references/references.md#measurements)), which watches
the Earth and Moon fall together towards the Sun.

The simulation lets a pair of 0.01 solar masses each, 10,000 km apart, fall from rest towards the Sun, against a single
body of their mass. It gives Nordtvedt's $\eta$ = −0.76, thousands of times what lunar laser ranging allows.

### The Moon

The carried flow has a cost of its own, before any body's flow is left out. It has no single potential, and the Moon,
moving in it round the Earth for 90 days, turns only about half as much as general relativity's: $k = +0.45$, about
the same as the turning flow's. That figure comes from running the Moon study of Part 3 with this flow.

## The reason: each field needs the other

General relativity's equations for two bodies moving each other, to the first order beyond Newton (Einstein, Infeld
and Hoffmann's), have terms in the product of the two masses. In them, one body's own field changes how the other's
acts on it. They vanish when one body is light, which is why a light body passes, and they are largest at equal
masses.

Moving each body in the others' flow alone leaves them out by design: nothing lets a body's own field act on the
other's. All three tests show it, growing with how alike the masses are.

## What replaced it

[Moving With Its Own Space](../part4/moving-with-its-own-space.md), model 4.1. It keeps each body's own flow, and
moves the body with the space round it, averaged over a small sphere.

[The same model with space curved](bodies-in-each-others-flow-curved.md), model 4.B, was tried first and is worse.
[Each Body Separately](each-body-separately.md) is a close relation that was never in the main text, and it fails the
same way.

*The code: studies/carried_bodies.py (the binary, the pair falling and the plots), studies/lapse_moon.py (the Moon in
this flow, model 'carried, flat'); the bodies: engine/carried.py's CarriedBodies.*

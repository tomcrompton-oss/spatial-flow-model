# Carrying the Flow

!!! abstract "Key points"
    - A moving body carries its space with it, not just the pattern of its flow (model 3.1).
    - Building Part 2's flow in a frame that turns with two bodies (models 3.B and 3.C) fails, because one constant cannot suit both bodies.

Part 2 built its flow for bodies held still. The first question with the bodies moving is the simplest: what happens
to a body's flow when the body moves?

## The test: a ball beside the moving Earth

The obvious answer, model 3.A, is that the flow's pattern goes with the body: wherever the Earth is now, space falls straight in
towards it, as round the Earth at rest. The pattern is *taken along*, but the space itself doesn't move with the Earth.

That fails at once. Let a ball go at rest beside the Earth, 100 km up, and follow it as the Earth moves at its
orbital speed, 29.8 km/s. Seen from the Earth, the ball should fall straight down, as it does round an Earth at rest:
motion at a steady speed changes nothing that can be measured nearby. Instead the balls drift sideways, by up to 575 km
in two and a half minutes, and Newton's $g$ beside the Earth is out by 26–52 m/s², several times $g$ itself.
[Carried Pattern](../rabbit-holes/carried-pattern.md) has the full account.

## The model: the space moves with the body

![Two panels, each seen from the Earth, which moves up the page at V. Left, the flow's pattern taken along: the space streams down past the Earth, bent in towards it, and a ball let go at rest beside the Earth is thrown forward and over the top. Right, the space carried: from the Earth, space falls straight in from every side, and the ball falls straight down](images/carrying.svg)

*Seen from the moving Earth. Left, with the flow's pattern taken along, a ball let go beside the Earth is thrown forward and over the top. Right, with the space carried, the ball falls straight down.*

The fix, model 3.1, is that a body carries its space with it, not just the pattern. The space round the Earth moves at the
Earth's velocity, $\mathbf V$, plus its fall towards the Earth:

$$
\mathbf u = \mathbf V + \mathbf u_\text{Earth}
$$

Seen from the Earth, that is exactly the flow round an Earth at rest, as it has to be: moving at a steady speed is
only a change of frame.

<iframe src="../../viewer/index.html?player&run=../runs/movingBodies/multiBody_moving.full.json" width="100%" height="600" loading="lazy" title="Balls let go beside the moving Earth"></iframe>

*Balls let go at rest one Earth radius above the moving Earth, from eight places round it, seen from the Earth, until
they land. Orange: the flow's pattern taken along; the balls are thrown off, some forward over the top, some away
altogether. Blue (dashed): the space carried with the Earth; every ball falls straight down and lands after 35
minutes. The background is the space as the Earth sees it (in full screen, the Background menu has both).*
[Open full screen](../../viewer/index.html?run=../runs/movingBodies/multiBody_moving.full.json){ target=_blank }

| Test, the Earth moving at 29.8 km/s | 3.A Carried pattern | 3.1 Carried space |
| --- | --- | --- |
| A ball let go 100 km up | drifts up to 575 km sideways | falls 100.6 km straight down in 145 s, from every side |
| Newton's $g$ beside the Earth | out by 26–52 m/s² | to 2 × 10⁻⁸ m/s² |
| Clocks at rest on the Earth, one pulsing to another | out by 3.7 parts in 10⁹ | to 2 parts in 10¹⁵ |

## Two bodies going round each other

With the Sun as well, each body has to carry its own flow. Two models were tried here and not kept. Each has a page
of its own in [the Rabbit Holes](../rabbit-holes/discarded-models.md), and this is the short account.

**Model 3.B: the turning flow.** The Earth goes round the Sun on a circle, so there is one frame where the pair are
both still: a frame turning with them, once a year. In that frame the flow doesn't change with time, and the
potential flow of Part 2 can be built in it. Each body's region of space then goes round with it. It is worth trying
because it reuses all of Part 2 and carries each body's space, as this page has just found it must.

There is one thing to choose. With the bodies moving, the flow at each place changes with time, and the rule for the
flow's speed takes that in. In Parts 1 and 2 the rule was $u^2/2 = \Phi$, with $\Phi$ the potential from all the
bodies. With $S$ the flow's potential, as in Part 2 (the flow is minus its slope, $\mathbf u = -\nabla S$), it
becomes

$$
\frac{u^2}{2} - \frac{\partial S}{\partial t} = \Phi + J
$$

which is Bernoulli's equation for a flow with no swirl. The term $\partial S/\partial t$ is how fast the flow's
potential is changing at a fixed place. $J$ is one number, the same everywhere. With the bodies still, that term is
zero, and $J = 0$ gives Part 2's rule. The turning flow takes $J$ a little below zero, because that is what makes the
Earth's flow just its own, as if the Sun weren't there.

Bernoulli's equation says that each piece of space, followed as it moves, speeds up at the pull of gravity, as in
Part 1. The box shows why.

??? derivation "Where Bernoulli's equation comes from"
    Follow one piece of space. Its velocity changes for two reasons: the flow at a fixed place changes with time, and
    the piece moves to a place where the flow is different. Together,

    $$
    \frac{D\mathbf u}{Dt} = \frac{\partial \mathbf u}{\partial t} + (\mathbf u\cdot\nabla)\,\mathbf u
    $$

    Ask that this is the pull of gravity, $\nabla\Phi$, the same rule as in [Newtonian](../part1/mechanics/newtonian.md).
    For a flow with no swirl, $(\mathbf u\cdot\nabla)\,\mathbf u = \nabla\left(u^2/2\right)$, and with
    $\mathbf u = -\nabla S$ the first term is $-\nabla\left(\partial S/\partial t\right)$. So

    $$
    \nabla\left(\frac{u^2}{2} - \frac{\partial S}{\partial t} - \Phi\right) = 0
    $$

    Something whose slope is zero everywhere has the same value everywhere. Call that value $J$, which gives
    Bernoulli's equation above. The working allows $J$ to change with time, but it is the same at every place.

It passes two tests. Space at the moving Earth's surface falls at Newton's $g$. And it passes lunar laser ranging's
Sun term without curving space, where Part 2's flow with the bodies held still was out by 12 cm.

It fails the next one. The Cassini spacecraft measured how radio signals passing close to the Sun are bent, and
confirmed general relativity to about 0.01 milliarcseconds (mas) for light grazing the Sun at 2 solar radii
([Bertotti, Iess and Tortora, 2003](../references/references.md#measurements)). The turning flow bends that light
9.6 milliarcseconds too little: a thousand times what Cassini allows. The constant that suits the Earth is wrong for
the Sun. It makes the Sun's space fall a little slower than its escape speed, everywhere.
[Turning Flow](../rabbit-holes/turning-flow.md) has the full account.

**Model 3.C: the turning flow, curved.** Part 2 met the same kind of trouble and fixed it by stretching space across
the flow, so the same was tried here. It does fix light past the Sun, to a tenth of Cassini's limit, because light in
curved space sees only the flow's speed and not its direction.

But it only hides the constant from light. The Moon, which moves through the flow for months, still sees it: its
orbit turns half as much as it should. Light past a moving Jupiter is out by twice what radio telescopes can measure.
[Turning Flow, Curved](../rabbit-holes/turning-flow-curved.md) has the full account, and the next page describes both
tests.

| Test | 3.B Turning flow | 3.C Turning flow, curved | Measured to |
| --- | --- | --- | --- |
| Newton's $g$ at the moving Earth's surface | ✅ to 9 × 10⁻⁵ m/s² | not run | |
| Lunar laser ranging's Sun term | ✅ 1.8 × 10⁻⁸ m | not run | (2.8 ± 4.1) mm |
| Light grazing the Sun at 2 solar radii | ❌ 9.59 mas short | ✅ 0.0012 mas over | 0.01 mas |
| The Moon's de Sitter turn, $k$ (0 is general relativity's) | ❌ +0.47 | ❌ +0.48 | under 0.01 |
| Light past a moving Jupiter, at 10 Jupiter radii | ❌ 23.2 µas off | ❌ 23.4 µas off | about 10 µas |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

## Where it stops

A body carries its space: that much is kept, as model 3.1. But a flow built in a turning frame, with a constant
chosen for one body, is not the way to carry two. It also works only for two bodies on circles. The trouble is the
constant $J$, and [One Potential](one-potential.md) removes it.

*The code: studies/moving_bodies.py (the ball and the clocks beside the moving Earth), studies/turning_eikonal.py (the
turning flow); the flow: engine/turning.py.*

!!! example "Going further"
    - [3.A Carried Pattern](../rabbit-holes/carried-pattern.md): the first model, in full.
    - [3.B Turning Flow](../rabbit-holes/turning-flow.md): the turning flow and light past the Sun.
    - [3.C Turning Flow, Curved](../rabbit-holes/turning-flow-curved.md): the same with space curved.

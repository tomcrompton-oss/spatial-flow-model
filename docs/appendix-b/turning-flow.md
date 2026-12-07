# 3.B Turning Flow

!!! wrong-turn "Wrong turn"
    Part 2's flow, built in the frame that turns with two bodies on circles. It carries each body's space with the body and passes Newton's tests, but light grazing the Sun is bent 9.6 milliarcseconds too little.

*A model that was not kept. It is introduced in [Carrying the Flow](../part3/carrying-the-flow.md).*

## The idea

Part 2's potential flow, model 2.1, is built for bodies at rest. The Earth and the Sun are not at rest. But the Earth
goes round the Sun on a circle, so there is one frame in which both are still: a frame that turns with them, once a
year. In that frame the flow does not change with time, and Part 2's flow can be built there. This is the turning
flow. Each body's region of space goes round with it.

## Why it was worth trying

It reuses everything Part 2 worked out, and it carries each body's space with the body, as model 3.1 requires. It is
one flow with no swirl, so anything moving in it keeps the quantities its symmetries say it should.

There is one thing to choose. In the turning frame the paths that the flow follows all share one constant, the energy
they have in that frame. It is called $J$, Jacobi's constant, after the mathematician who found it for the same
paths. The turning flow chooses $J$ so that the Earth's own flow is just the Earth's own, as if the Sun were not
there. The rule for the flow's speed becomes

$$
\frac{u^2}{2} - \frac{\partial S}{\partial t} = \Phi + J
$$

with $J$ a little below zero.

## What it gets right

| Test | Expected | The turning flow |
| --- | --- | --- |
| Newton's $g$ at the moving Earth's surface | Newton's | to 9 × 10⁻⁵ m/s², the accuracy of the flow's tables |
| Lunar laser ranging: the term following the Moon's angle from the Sun | (2.8 ± 4.1) mm | 1.8 × 10⁻⁸ m |

The second line is worth noticing. Part 2's potential flow, with the bodies held still, failed lunar laser ranging by
12 cm, because the Sun's potential got into the speed of the Earth's flow. The turning flow passes it without curving
space, because the Earth's flow is now the Earth's own.

## Why it fails: light grazing the Sun

The Cassini spacecraft, on its way to Saturn, measured how much radio signals passing close to the Sun were delayed
and bent. It confirmed general relativity to 2 parts in 10⁵ ([Bertotti, Iess and Tortora, 2003](../appendix-c/references.md#measurements)). For light grazing the Sun at 2 solar radii, that is a
bending good to about 0.01 milliarcseconds (mas).

![A radio signal from a spacecraft passes 2 solar radii from the Sun's centre on its way to the Earth. Undeflected it would go straight on; general relativity bends it towards the Sun by 870 milliarcseconds; the turning flow bends it 9.6 milliarcseconds less. The bends are exaggerated](../part3/images/grazing.svg)

*A radio signal passing 2 solar radii from the Sun's centre. General relativity bends it by 870 milliarcseconds, and the turning flow by 9.6 milliarcseconds less. The bends are exaggerated.*

The simulation sends light past the Sun in the turning flow, with the Earth going round, and compares its bending
with general relativity's:

| Light passing the Sun at | General relativity | The turning flow | Short by |
| --- | --- | --- | --- |
| 2 solar radii | 870.22 mas | 860.63 mas | 9.59 mas |
| 10 solar radii | 174.04 mas | 164.45 mas | 9.59 mas |
| 50 solar radii | 34.36 mas | 25.11 mas | 9.25 mas |

At 2 solar radii it is 1% short: a thousand times what Cassini allows.

## The reason: the constant chosen for the Earth

The turning flow's paths share one constant, chosen so that the Earth's flow is its own. But the Sun's flow follows
paths with the same constant. Round the Sun they leave it moving straight out, so their energy is that constant, not zero, and
space round the Sun falls a little slower than its escape speed: $u^2 = 2GM/r + 2J$, with $J$ below zero. The Sun's space is slowed, and light passing through it is bent less, by nearly the same amount at every distance.

![A graph of the speed of space squared against distance from the Sun. A dashed curve shows the escape speed squared, 2GM/r; a solid curve, the turning flow's, lies below it by the same amount, 2J, everywhere, and reaches zero at two thirds of an astronomical unit, where the Sun's flow stops](../part3/images/squeeze.svg)

*The speed of space squared against distance from the Sun. The turning flow's (solid) lies below the escape speed's (dashed) by the same amount everywhere, and reaches zero two thirds of the way to the Earth.*

The constant also limits how far the Sun's flow reaches. A path leaving the Sun with that energy can't get further
than two thirds of an astronomical unit. The flow's own paths show it, traced out from each body in the frame turning
with them:

<iframe src="../../viewer/index.html?player&run=../runs/turningEikonal/turning_paths.full.json" width="100%" height="520" loading="lazy" title="The turning flow's paths out of the Sun and the Earth"></iframe>

*The turning flow's paths traced out from each body, in the frame turning with them: from the Sun (blue), turning
back two thirds of the way to the Earth; from the Earth (orange), reaching well past the region the Earth's gravity
rules. The arrows are the flow in that frame.*
[Open full screen](../../viewer/index.html?run=../runs/turningEikonal/turning_paths.full.json){ target=_blank }

## Its other failures

Two more tests, described on [One Potential](../part3/one-potential.md), go against it:

| Test | The turning flow | Measured |
| --- | --- | --- |
| The Moon's de Sitter turn, $k$ (0 is general relativity's) | +0.47, with 0.28 m left after the fit | under 0.01 |
| Light past a moving Jupiter, at 10 Jupiter radii | 23.2 µas off | to about 10 µas |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

It also works only for two bodies on circles. With a third body, or an eccentric orbit, there is no frame in which
everything is still, and the flow cannot be built this way at all.

## What replaced it

First [the turning flow with space curved](turning-flow-curved.md), model 3.C, which fixes light past the Sun and
nothing else. Then [One Potential](../part3/one-potential.md), model 3.2, which sets the constant $J$ to zero for the
whole plane.

*The code: studies/turning_eikonal.py (the flow, its paths and Newton's g), studies/lapse_moving.py (light past the
Sun), studies/lapse_moon.py (the Moon, model 'turning, flat'); the flow: engine/turning.py,
`SpecialFlowCalculator(bodies, 2, combine='turning')`.*

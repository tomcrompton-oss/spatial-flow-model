# Curved Space

!!! abstract "Key points"
    - The potential flow in flat space fails lunar laser ranging by 12 cm.
    - Model 2.2 stretches space across the flow by $u^2/c^2$. It then passes lunar laser ranging and light past Jupiter.
    - For bodies at rest this is general relativity to the first order beyond Newton.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Orders of Approximation](../explanatory-notes/orders.md): what "to the first order beyond Newton" means.

The [potential flow](potential-flow.md) passes every test at Newton's level, and keeps clocks at general relativity's
rates. This page starts with the first test it fails, and the change that fixes it: space that is no longer flat.

## The test: lunar laser ranging

Lunar laser ranging measures the distance to the Moon to millimetres ([Murphy and others, 2012](../references/references.md#measurements)), by timing laser pulses to reflectors left on its
surface. In general relativity, the Sun's relativistic effect on the measured range to the Moon comes only through its
tide, and is about 25 micrometres. Any effect that follows the Moon's angle from the Sun as it goes round each month is tightly measured: it
is (2.8 ± 4.1) mm ([Williams, Turyshev and Boggs, 2004](../references/references.md#measurements)).

![Lunar laser ranging: laser pulses from the Earth to the Moon and back, the Moon at angle D from the direction of the Sun, 1 AU away. A dashed seam between the Earth's region of the flow and the Sun's crosses the Moon's orbit about 60 degrees either side of the Sun's direction; on the Sun's side of it, in flat flowing space, the range comes out shorter](images/lunarranging.svg)

*Laser pulses from the Earth to the Moon and back, with the Moon at angle D from the Sun's direction. The dashed seam between the Earth's region and the Sun's crosses the Moon's orbit.*

The simulation runs the same measurement in the potential flow: radar from the Earth's surface to a mirror at the
Moon's distance and back, with the Sun held 1 AU away, at each angle of the Moon from the Sun, against the same with
the Earth alone.

<iframe src="../../viewer/index.html?player&run=../runs/multiBodyPN/multiBody_lunar.full.json" width="100%" height="440" loading="lazy" title="The extra lunar range by the Moon's angle from the Sun"></iframe>

*The extra lunar range (m) the Sun's potential makes in the potential flow, by the Moon's angle from the Sun.*
[Open full screen](../../viewer/index.html?run=../runs/multiBodyPN/multiBody_lunar.full.json){ target=_blank }

Most of the extra 3.6 m is constant, and would disappear into the Earth's measured mass. But part of it follows the
Moon's angle from the Sun: an 11 cm term, shorter when the Moon is on the Sun's side. General relativity's own term is 1 cm the other
way, so the potential flow is 12 cm out, which is 29 times lunar laser ranging's uncertainty. The graph shows more than that term. On the Sun's side, the extra range falls as the Moon moves away from the Sun's direction, from 3.74 m to 3.33 m at 50°. It then jumps back to 3.73 m between 60° and 70°, where the Moon crosses the seam. Lunar laser ranging tests the part of this that goes as the cosine of the angle, and that part is the 11 cm.

The cause is the Sun's potential. It goes into the speed of space round the Earth as well as the Earth's own: at the
Earth's surface space falls at 43.6 km/s, not 11.2. In general relativity a uniform potential like the Sun's changes
nothing that can be measured nearby. In flat flowing space it stretches distances round the Earth by about 1 part in
10⁸, and by a different amount depending on which way the flow points, which changes as the Moon goes round.

## Space stretched across the flow

The fix keeps everything that works. Clocks are still slowed only by their speed through space, so Part 1's
mechanism is untouched; space still flows as the potential flow. What changes is that space is no longer flat.
Across the flow it is stretched, by $u^2/c^2$; along the flow, lengths are as before:

$$
\gamma = \delta + \frac{u^2\,\delta - \mathbf u\,\mathbf u}{c^2}
$$

Here $\gamma$ is the metric of space: the rule that turns small steps into lengths. $\delta$ is flat space's rule,
Pythagoras', the same in every direction. The last term, $\mathbf u\,\mathbf u$, picks out the direction of the flow,
and takes the stretch away again along it.

The $u^2/c^2$ is the stretch in the squares of lengths, which is what a metric holds. A length across the flow is
longer by half of that, $u^2/2c^2$.

![Small circles of space round two bodies at rest, each stretched across the potential flow and not along it, more strongly where the flow is faster, close to the bodies. A key enlarges one: the dashed circle of flat space, and the ellipse it becomes, stretched across the flow by u squared over c squared and unchanged along it; the stretch is much exaggerated](images/stretched.svg)

*Small circles of space round two bodies, each stretched across the flow and not along it, more where the flow is faster. The stretch is much exaggerated.*

Compared with across the flow, space along it is shorter by $u^2/c^2$ in the squares of lengths, and so by
$u^2/2c^2$ in lengths. That is the same amount as special relativity's length contraction for something moving at
the flow's speed, to this order. Moving space is contracted along its
motion, compared with across it.

This isn't a guess. Take general relativity's description of bodies at rest, and measure time by clocks falling from
rest far away, as the flow model does ([Deriving Curved Space](deriving-curved-space.md) shows the steps). To the first order beyond Newton (first post-Newtonian order), what comes out
is exactly this: clocks slowed only by their speed through space, space flowing as the potential flow (very slightly
slower, by a quarter of $u^2/c^2$), and space stretched across the flow by $u^2/c^2$. The flow's speed says how much,
its direction which way, and nothing else goes in. (A mass moving among several bodies needs one further
small correction to the flow, which [The Flow Corrected](corrected-flow.md) adds.)

It also follows from inside the model, without general relativity's description of several bodies.
[What a Seam Means](../seams/meaning.md#the-stretch-that-a-seam-needs) shows that it is the only stretch set by the
flow that keeps one body's space flat, as Part 1 needs, and lets the seam between two bodies' regions go unseen.

"The first order beyond Newton" has a size. Newton's gravity is what general relativity gives when everything moves slowly and gravity is weak. The corrections to it come in steps, each smaller than the last by about $v^2/c^2$. For the Earth going round the Sun, that is 1 part in 10⁸. The first order beyond Newton is the first of those steps.

For a single body, this curved space is flat space in other coordinates. Part 1 is unchanged: every result there
still stands. With two bodies it isn't flat, and the stretch is where the bodies' effects on each other go.

Light shows why it works. For light, the stretch across the flow and the flow itself combine so that space looks the
same in every direction: only the flow's speed counts, not which way it points. The Sun's potential then changes the
speed of light round the Earth evenly, in every direction, which changes no distance that can be measured nearby.

## A second check: Einstein's constraint

Einstein's equations include a condition that space and its flow must meet at every moment, whatever happens next.
It is called the Hamiltonian constraint. It ties the curvature of space to how the flow converges. Outside the bodies
the two must cancel.

The simulation measures how far each space is from meeting it, at points round two bodies at rest:

| Space | How far the constraint is from being met |
| --- | --- |
| Flat | 13% typically, and up to 82% between the two bodies |
| Stretched across the flow by $u^2/c^2$ | 2 parts in 10¹⁰ typically, and at most 9 parts in 10¹⁰ |

So the stretch is more than general relativity with its clocks reset. It is also what this condition demands of the
potential flow. The code is `studies/constraints.py`.

## Lunar laser ranging again

The same radar to the Moon's distance, in flat flowing space, in the potential flow with space stretched across it,
and in general relativity:

<iframe src="../../viewer/index.html?player&run=../runs/lapseTwoBodies/lapseTwoBodies_lunar.full.json" width="100%" height="440" loading="lazy" title="Lunar range: flat space, curved space and general relativity"></iframe>

*The extra lunar range (m) by the Moon's angle from the Sun: flat space (red), space stretched across the flow
(blue), and general relativity (grey, dashed), which lies exactly on the blue.*
[Open full screen](../../viewer/index.html?run=../runs/lapseTwoBodies/lapseTwoBodies_lunar.full.json){ target=_blank }

| Model | The term following the Moon's angle | Its difference from general relativity |
| --- | --- | --- |
| Potential flow, flat space | −0.1111 m | −0.1207 m |
| Potential flow, space stretched across it | +0.0096 m | 0.0000 m |
| General relativity, to the first order beyond Newton | +0.0096 m | |
| Measured | | (2.8 ± 4.1) mm |

*(General relativity's own +9.6 mm comes from the mirror being held at a fixed distance in these coordinates; what the
measurement tests is each model's difference from it.)* With space stretched across the flow, the range is general
relativity's.

## Light past Jupiter

A second test fails in flat space for the same reason. Radio telescopes measure the positions of distant sources
near Jupiter to better than 10 microarcseconds (µas) ([Fomalont and Kopeikin, 2003](../references/references.md#measurements)). In general relativity, light passing Jupiter, with the Sun 5.2 AU
away, bends by the Sun's bending plus Jupiter's: the two simply add, to first order. In flat flowing space they
don't.

![Light from a distant source passing close to Jupiter, bent slightly towards it, and light from a reference source far from Jupiter, both reaching radio telescopes on the Earth, which measure the angle between them; the Sun is 5.2 AU away. In general relativity the bending with the Sun and Jupiter together is each one's bending added; in flat flowing space it is 300 to 400 microarcseconds more](images/jupiterlight.svg)

*Radio telescopes measure the angle between light that passes close to Jupiter and light from a reference source far from it.*

Each model's bending with both bodies, less its bending with each alone:

| Model | Light passing 1 Jupiter radius out | 10 radii | 100 radii |
| --- | --- | --- | --- |
| Potential flow, flat space | +408 µas | +397 µas | +312 µas |
| Potential flow, space stretched across it | +0.35 µas | −0.01 µas | −0.02 µas |
| General relativity, to the first order beyond Newton | +0.33 µas | −0.02 µas | −0.01 µas |
| Measured | | positions to under 10 µas | |

*(The figures under 1 microarcsecond are good to about 0.04 microarcseconds: that is the most any of them moves when the simulation's step is halved.)*

In flat space the mismatch is 40 times what radio telescopes would see. With space stretched across the flow, it
matches general relativity to a fraction of a microarcsecond.

## The potential flow's tests again

Curving space should not spoil what the potential flow already had right. Its three tests from
[Potential Flow](potential-flow.md) are run again here with model 2.2.

| Test | Model 2.2 |
| --- | --- |
| How fast space falls at the Earth's surface, with the Sun held 1 AU away | within 2 × 10⁻⁷ m/s² of Newton's $g$ |
| A clock on the equator and a clock in GPS orbit, over a day | each clock's rate is within 7 parts in 10¹⁸ of general relativity's, and the time it keeps swings by less than a millionth of a nanosecond |
| Six orbits round two black holes 1 AU apart, each crossing the seam twice an orbit | each orbit's precession is within 0.0004° an orbit of Newton's |

The 2 × 10⁻⁷ m/s² is 2 parts in 10⁸ of $g$. That is the size of the first correction beyond Newton, so a difference
from Newton of that size is expected. The comparison with general relativity is made with a ball let go at rest at
the Earth's surface. In model 2.2 it falls within 1 × 10⁻⁷ m/s² of what general relativity gives to the first order
beyond Newton, and that last 1 part in 10⁸ of $g$ is the piece that model 2.2 leaves out and
[The Flow Corrected](corrected-flow.md) describes.

The orbits' 0.0004° is the simulation's step. At twice the step it is four times as large, and the potential flow in
flat space, run through the same engine, is out by the same amount.

## Back to the hollow sphere

The [Hollow Sphere](hollow-sphere.md) left a small complication: the faller's clock across the inside read 5.4% more
than general relativity says, whichever way space flowed. That came from flat flowing space too. Observers held still
in space flowing past them measure distances along the flow stretched, by $1/\sqrt{1 - u^2/c^2}$, so the inside of the
shell measures longer than its true diameter.

Curved space removes the first-order part of it, and it takes both of model 2.2's changes to do so. With space
stretched across the flow, the shell's size is set by its circumference, $2\pi R$, measured across the flow. In the
flow's own coordinates its radius is then a little less than $R$, $\rho = 9.51\,r_s$ for $R = 10\,r_s$. Along the
flow, lengths are unchanged, so the faller, moving with the space inside, crosses $2\rho$. The escape speed there is
$0.324c$. Model 2.2's flow is slower than the escape speed by a quarter of $u^2/c^2$, which at this shell is 2.6%, so
its space inside flows at $0.316c$.

| Space | The faller's clock across the inside (s) | Against general relativity |
| --- | --- | --- |
| Flat (model 2.1) | 0.000623031 | 5.41% longer |
| Stretched across the flow, with the flow left at the escape speed | 0.000578031 | 2.20% shorter |
| Stretched across the flow, with the flow slowed (model 2.2) | 0.000593849 | 0.47% longer |
| General relativity | 0.000591059 | |

Flat space was 5.4% out, which is the first order beyond Newton. The stretch alone takes too much away, and leaves
the faller's clock 2.2% short. The slowing of the flow is also of the first order, and with both changes in, what is
left is 0.47%, which is second order. The curved space here is general relativity's to the first order beyond
Newton, and the inside of this shell, where space flows at about a third of the speed of light, is strong enough for
the next order to show. Shaping space inside the shell exactly as general relativity has it, shorter along the flow
by $1 - r_s/R$, takes even that away: the simulation's faller then crosses in 0.000591059 s, general relativity's
figure to 7 parts in 10⁸.

## Where it stops

With the bodies held still, the potential flow with space stretched across it passes every test so far: Newton's
gravity, the clocks, lunar laser ranging and light past Jupiter, all as general relativity has them to the first
order beyond Newton. Nothing in it is special to two bodies: [Multiple Bodies](multiple-bodies.md) takes it to three.
Every test so far has held the bodies still, though. Real bodies move, and the next tests need them to.

*The code: studies/lapse_two_bodies.py (lunar ranging and light past Jupiter, flat and curved, against general
relativity's first post-Newtonian metric), studies/multi_body_pn.py (the first graph of the lunar range),
studies/constraints.py (Einstein's constraint), studies/part2_scorecard.py (the potential flow's tests again, and the
hollow sphere with the flow slowed), studies/hollow_sphere_curved.py (the hollow sphere's other rows); the
curved-space engine: engine/metric.py.*

!!! example "Going further"
    - [References: measurements](../references/references.md#measurements): lunar laser ranging and light past Jupiter.
    - [How Much Gravity Can Go in the Clocks?](../rabbit-holes/clocks.md): the other ways general relativity can be divided.

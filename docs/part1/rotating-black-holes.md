# Rotating Black Holes

!!! note "Reader's note"
    This page is taken from Andrew Hamilton and Jason Lisle's paper
    [*The river model of black holes*](https://arxiv.org/abs/gr-qc/0411060), American Journal of Physics 76, 519
    (2008). The summary below keeps to its main ideas; the paper has the mathematics.

!!! abstract "Key points"
    - Round a spinning black hole space twists as it falls in. This is Hamilton and Lisle's river model.
    - Light and orbits in the hole's equator match exact general relativity (Kerr) to 1 part in 10⁵ and 1 part in 10⁷.

## The river model

Hamilton and Lisle describe a black hole as space flowing, like a river, through a flat
background. For a hole that doesn't spin, the river flows straight in at the Newtonian escape speed,
$\sqrt{2GM/r}$. It reaches the speed of light at the horizon and goes faster inside it. Anything in the river moves
through it by the rules of special relativity, never faster than light relative to the space it is in. They picture
light as fish swimming hard against the current: outside the horizon they can make headway, but inside it the river
beats every fish and carries it in. This is the picture of
[Black Holes](black-holes.md), and it is general relativity's Schwarzschild geometry, written in
Gullstrand–Painlevé coordinates.

A fish doesn't feel the river's speed, only how it changes from place to place: one carried along with the river sees
no change at all. As a fish swims, the differences in the river's velocity between where it is and where it goes give it
a series of small relativistic boosts, and those boosts are its motion under gravity.

This is the same description of flowing space that we have produced.

## A spinning hole

The surprising part is a spinning hole, described by general relativity's Kerr geometry. It had been thought that a
spinning hole could have no river picture at all, because its space can't be sliced flat the way a non-spinning hole's
can. You might expect its river to
swirl, spiralling in like water down a plughole. It doesn't. Written in coordinates found by Chris Doran in 2000, the
Kerr river still flows straight in, with no swirl at all. What it has instead is a **twist**.

![A spinning hole seen from above its equator: the river's arrows point straight in, with no swirl; small green arcs show its twist, turning whatever it carries round with the spin, more strongly close in; a dashed circle marks the horizon, and a fainter dashed circle outside it the ergosphere](images/twister.svg)

*The river round a spinning hole, looking down on its equator. The arrows point straight in, and the green arcs show the twist, which turns whatever the river carries.*

At each point the river has not only a velocity but a rotation. A fish carried in it is boosted by changes in the
river's velocity, as before, and also turned by changes in its twist. Velocity and twist together make six numbers
at each point, three for the boost and three for the rotation, and that one field describes everything about the
spinning hole. Unlike the non-spinning case, space at one moment is no longer flat: it is sheared. But the river's effect on a fish still comes only from how its velocity and twist differ from place to place.
The authors suggest this is a special property of black holes that don't change with time.

Two surfaces mark a spinning hole:

- **The horizon**, where the river falls in at the speed of light, as before. It is smaller than a non-spinning
  hole's of the same mass.
- **The ergosphere**, outside the horizon. Inside it nothing can hold still as seen from far away: everything is
  dragged round with the spin, though it can still escape.

## The flow model's version

The simulations here use Hamilton and Lisle's river in the hole's equatorial plane (the code is `engine/kerr.py`).
Something moving through the river is boosted by the change in its velocity and turned by the change in its twist,
exactly as the paper describes. For a hole of 4 million solar masses spinning at 0.9 of the most it can, it matches
exact Kerr (distances in $r_s = 2GM/c^2$, the Schwarzschild radius of a hole of the same mass):

| Test | Going round with the spin | Against the spin | No spin |
| --- | --- | --- | --- |
| Light passing at 6 $r_s$: bend | 23.4° | 30.5° | 26.4° |
| An orbit from 20 $r_s$: its closest point moves on, each orbit | 37° | 74° | about 50° |
| The model against exact Kerr | 1 part in 10⁵ (light), 1 in 10⁷ (orbits) | the same | |

Neither figure in the last row is a difference between the model and Kerr. The light starts and ends 5,000 $r_s$
from the hole, while exact Kerr's bend is for light that comes from, and goes back to, very far away. Started further
out, the light agrees more closely. The orbits' figure is the simulation's step error, which falls to a quarter each
time the step is halved.

Leave the twist out and the results are wrong: light bends a few per cent too much or too little, and the orbit
against the spin falls into the hole.

### Orbits

Three orbits, starting at the same place and speed: going round with the spin (blue), against it (red), and round a
hole with no spin (grey). The markers are each orbit's closest and furthest points.

<iframe src="../../viewer/index.html?player&state=z7VVNj9MwEP0r0XB1s7bz4SS3PXBAArGCY1VVbuK0pl47sp2Uqpv_jpJ-EMQuLIJFleDkmbE9b_zGfj5ABwVB0Emxc1DMD2BbPRhzCMObwb7ZCmvvuN9MrKWxK-ldWLdKhZ-c0YDgB5OLBYLGitpBcQC3MbuPJVfcQlFz5QQ6hhqpofC2PfnvuN0K66ahO2Hl1L9tzNHtEVjhWuVHgBF-uZN-M-RcUkzTGSEzypY0mmE6o1lYum5Y2UknV0pccnrL5XrjL3V5rtdC-zGp_hqFQrdKISiNMvbsOL8fMkHF3UZU0CMQunKXTWNRrzth9yPd4-qx2sYMbMMryllWpYDAGSUrQPCKrHjNOCDwlmsnvRyY7BE4oUQ5ekOXGuOWnwGN435kem1N25zL2siqEvr92BEo5sP-Iz98zaV2_nGKovwaKRJRnMfZlCJRcYLxS1GkzePsJOQa2UloQmIxZaeMSrpif5qd_igWUMxnlJEoymic04iElCVZgiijlGQxJpimIUkwQ7M0zUicsoSQOA0xzQhK05xEOU5TSqOQYRYtEKx4uR2AdQUF-I0IrOyEDUwd8MA1Umup18HGqOGEXt6LN9oL23EFBQCC2ihldhcqxwOKIdMzxQBBJetaWKFLcboE_6YSnuv4L4VPS-E1cHTFWngN9Px9MaQswUmIY0pIHCV5EiOCE0zSkLIoiVKSETRjeciyOCcxZRTjhCWIsDRkGOOUZTnFmEbZy0khrypRFcFRk4KH4DmNDR6C4CFohJW3ej0CfquTB9hKfdFZBwj4r4juatL89l5DAVMoJ7yXeu2--2n7QZ2fBn7Oe34p7J-8k9-AXfQLBLz0shNQYASK78df4QBrKA7DTT59JYPtd9L5U1jw-6NVGu1NO-7pEdTK7N5KLdxl8my2x0Hqmit1a63ZuWnkw6nAvu-_AA" width="100%" height="520" loading="lazy" title="Orbits round a spinning black hole"></iframe>

*Left: the orbits. The drawing of the hole turns the way the hole spins, though not at its real speed. The grey arrows
are the river, flowing straight in. The green arcs show the river's twist at work. Each arc curls the way the river
turns something that moves straight in through it, and a longer arc means that it is turned faster. Zoom in on the
hole to see its horizon (dotted circle) and ergosphere (dashed). In full screen, tick "colour map" to see how much
twist the river has at each place. Right: the direction of each orbit's closest point against time, in the orbit's own
colour, with one point for each time round. The rise from one point to the next is how far the closest point moves on
in one orbit: about 37° with the spin and 52° with no spin. Against the spin the line falls by about 74° an orbit,
because that orbit goes round the other way. Where a line has a gap, the closest point came just as one time round
ended and the next began, and the viewer marks no point for it.*
[Open full screen](../../viewer/index.html?state=z7VVNj9MwEP0r0XB1s7bz4SS3PXBAArGCY1VVbuK0pl47sp2Uqpv_jpJ-EMQuLIJFleDkmbE9b_zGfj5ABwVB0Emxc1DMD2BbPRhzCMObwb7ZCmvvuN9MrKWxK-ldWLdKhZ-c0YDgB5OLBYLGitpBcQC3MbuPJVfcQlFz5QQ6hhqpofC2PfnvuN0K66ahO2Hl1L9tzNHtEVjhWuVHgBF-uZN-M-RcUkzTGSEzypY0mmE6o1lYum5Y2UknV0pccnrL5XrjL3V5rtdC-zGp_hqFQrdKISiNMvbsOL8fMkHF3UZU0CMQunKXTWNRrzth9yPd4-qx2sYMbMMryllWpYDAGSUrQPCKrHjNOCDwlmsnvRyY7BE4oUQ5ekOXGuOWnwGN435kem1N25zL2siqEvr92BEo5sP-Iz98zaV2_nGKovwaKRJRnMfZlCJRcYLxS1GkzePsJOQa2UloQmIxZaeMSrpif5qd_igWUMxnlJEoymic04iElCVZgiijlGQxJpimIUkwQ7M0zUicsoSQOA0xzQhK05xEOU5TSqOQYRYtEKx4uR2AdQUF-I0IrOyEDUwd8MA1Umup18HGqOGEXt6LN9oL23EFBQCC2ihldhcqxwOKIdMzxQBBJetaWKFLcboE_6YSnuv4L4VPS-E1cHTFWngN9Px9MaQswUmIY0pIHCV5EiOCE0zSkLIoiVKSETRjeciyOCcxZRTjhCWIsDRkGOOUZTnFmEbZy0khrypRFcFRk4KH4DmNDR6C4CFohJW3ej0CfquTB9hKfdFZBwj4r4juatL89l5DAVMoJ7yXeu2--2n7QZ2fBn7Oe34p7J-8k9-AXfQLBLz0shNQYASK78df4QBrKA7DTT59JYPtd9L5U1jw-6NVGu1NO-7pEdTK7N5KLdxl8my2x0Hqmit1a63ZuWnkw6nAvu-_AA){ target=_blank }

Going round with the spin, the orbit's closest point moves on by less than round a hole with no spin; against it, by
more. The spinning hole drags the orbit round with it.

### Light

Light passing the hole at 6 and 15 $r_s$, on the side going round with the spin (blue) and against it (red), with
the same rays past a hole with no spin (grey, dashed).

<iframe src="../../viewer/index.html?player&run=../runs/kerrPaths/kerrPaths_light.full.json" width="100%" height="520" loading="lazy" title="Light passing a spinning black hole"></iframe>

*Light going round with the spin bends less than past a non-spinning hole; light going against it bends more.*
[Open full screen](../../viewer/index.html?run=../runs/kerrPaths/kerrPaths_light.full.json){ target=_blank }

The twist is built for one hole at rest. When several bodies move each other, spin comes in another way, as a swirl in
the flow from the body's own rotating matter, and gives the same frame dragging: see
[Spinning Bodies](../part4/spinning-bodies.md) in Part 4.

*The code: studies/kerr_paths.py (the players), studies/kerr_comparison.py (the comparison with exact Kerr) and
studies/kerr_momentum_step.py (how the step error falls as the step is halved).*

!!! example "Going further"
    - [References: rotating holes](../references/references.md#rotating-holes): Hamilton and Lisle's paper and Kerr's solution.

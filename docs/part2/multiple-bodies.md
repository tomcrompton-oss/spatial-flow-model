# Multiple Bodies

!!! abstract "Key points"
    - The potential flow and curved space are built by the same rule for any number of bodies.
    - For three or more bodies the simulation builds the flow numerically.
    - Orbits round three bodies match Newton's gravity, with space flat and with space curved.

Nothing in the potential flow, or in curved space, is special to two bodies. The flow's speed comes from all the
bodies' potentials added together, and it has no swirl:

$$
\mathbf u = -\nabla S, \qquad |\nabla S|^2 = \sum_k \frac{2GM_k}{d_k}
$$

and space is stretched across it by $u^2/c^2$, whatever the number of bodies. Each body has a region of its own,
filled by the flow that runs into it, and the regions meet at seams.

For two bodies the flow can be worked out exactly. For more, the simulation builds it numerically: it follows the
paths running out of each body, and where two bodies' paths both reach a point, gives the point to the body whose
$S$ there is smaller.

!!! note "Reader's note"
    The potential flow's equation has names in other parts of physics, and these are good further reading. None of it
    is needed to follow this page.

    - [The eikonal equation](https://en.wikipedia.org/wiki/Eikonal_equation): the same equation describes wavefronts
      in optics, with the flow's paths as the light rays.
    - [The Hamilton–Jacobi equation](https://en.wikipedia.org/wiki/Hamilton%E2%80%93Jacobi_equation): with zero
      energy, it describes the paths of things that fall from rest far away, which is what the flow follows.
    - [Potential flow](https://en.wikipedia.org/wiki/Potential_flow): the fluid-dynamics name for a flow with no
      swirl.
    - [Euler's three-body problem](https://en.wikipedia.org/wiki/Euler%27s_three-body_problem): motion round two fixed
      centres, which is why the two-body flow can be worked out exactly.

## Three bodies

Take three black holes of one solar mass each, held at the corners of a triangle 1 AU across:

![The potential flow round three equal bodies at the corners of a triangle: the flow comes in from far away and falls into each body; three dashed seams run out from the centre, between each pair of bodies, and meet at the centre; between the bodies, the flow leaves the seams on both sides and runs to each body](images/threebodies.svg)

*The potential flow round three equal bodies. Space falls into each, and three dashed seams run out from the centre, one between each pair.*

The three seams run out between each pair of bodies and meet at the centre, where the three pulls cancel and $g$ is
zero. Between the bodies, as with two, space flows out of the seams on both sides, towards each body.

## Paths among three bodies

The simulation runs five paths round and through the three, in the potential flow and under Newton's gravity from the
same starts:

<iframe src="../../viewer/index.html?player&run=../runs/threeBodies/threeBodies.full.json" width="100%" height="520" loading="lazy" title="Paths among three bodies in the potential flow"></iframe>

*The potential flow (solid) and Newton's gravity (dashed), over the flow and its seams: circles round all three at
2 AU (blue) and 4 AU (orange), an ellipse (green), a path through the middle (amber), and a fall from rest (violet).*
[Open full screen](../../viewer/index.html?run=../runs/threeBodies/threeBodies.full.json){ target=_blank }

| Path | Seams crossed | Potential flow | Newton's gravity |
| --- | --- | --- | --- |
| A circle 2 AU from the centre, ten times round | 3 an orbit | closest approach moves on 32.8775° an orbit | 32.8781° |
| A circle 4 AU from the centre, nine times round | 3 an orbit | 7.3013° an orbit | 7.3024° |
| An ellipse, 1.4 to 3.3 AU, eight times round | 3 an orbit | 33.6168° an orbit | 33.6161° |
| From 5 AU out at 40 km/s, through the middle | 2 | after 1.2 years, 7.5 AU out and 0.00005 AU from Newton's path | |
| From rest 3 AU out, beside a seam | several | separates from Newton's path after passing close to a hole | |

*(The three bodies' pull isn't that of one body at the centre, so even Newton's orbits precess.)* The orbits and the
path through the middle match Newton's gravity, the orbits crossing the seams three times each time round. The fall
passes close to one of the holes (Newton's path comes within 76,000 km of it, about 26,000 Schwarzschild radii): close enough that relativity's own corrections, which the flow
model has and Newton's gravity doesn't, start to matter. After that, the two paths separate, as paths among three
bodies do. (Newton's own path is the same at half the step, to 5 × 10⁻⁸ AU, so the difference is not the step.)

A separate run tests that explanation. General relativity's own equations to the first order beyond Newton, run from the same
start, end 0.77 AU from Newton's path and 0.14 AU from the flow model's. So most of the separation from Newton is
relativity's. The flow model's own end point moves by 0.08 AU when its step is halved, so part of the 0.14 AU is the
step. The rest is expected, because the flow on this page has flat space and is not yet general relativity at this
order.

## Curved space with three

The curved space is built from the flow alone, so it carries over unchanged: stretched across the flow by $u^2/c^2$,
round three bodies as round two.

The three orbits and the path through the middle are run again with space curved, which is model 2.2, and with space
flat through the same engine.

| Path | Newton's gravity | Space flat (model 2.1) | Space curved (model 2.2) |
| --- | --- | --- | --- |
| The circle 2 AU from the centre | closest approach moves on 32.87814° an orbit | 32.87810° | 32.87809° |
| The circle 4 AU from the centre | 7.30240° an orbit | 7.30259° | 7.30259° |
| The ellipse | 33.61607° an orbit | 33.61606° | 33.61605° |
| The path through the middle, at its end | | 6,100 km from Newton's path | 5,800 km from Newton's path |

Curving space changes no orbit by more than 0.00001° an orbit, and every orbit is within 0.0002° an orbit of
Newton's. That is as closely as this test can tell. At twice the step the orbits are within 0.0003° of Newton's, and
the circle at 4 AU does not come steadily closer as the step is halved.

The path through the middle does come steadily closer. Its distance from Newton's path at the end falls four times
each time the step is halved, from 91,000 km to 24,000 km to 6,000 km, after a journey of more than 12 AU. So that
distance is the step's error. The flat figures differ slightly from the table further up, because this engine takes
its steps differently from the run behind that table.

The tests that needed curved space, lunar laser ranging and light past Jupiter, were each run with two bodies: the
Sun and the Earth for the first, and the Sun and Jupiter for the second. The rest of the solar system would add only
small corrections to either. Model 2.3 of [The Flow Corrected](corrected-flow.md) is built for two bodies, and has
not been taken to three.

*The code: studies/three_bodies.py (the paths among three bodies), studies/part2_scorecard.py (the same paths with
space curved); the flow for any number of bodies: engine/eikonal.py.*

!!! example "Going further"
    - [Models](../appendix-a/models.md): how the flow is built in code for two bodies and for more.
    - [Results](../appendix-a/results.md): the three-body runs.

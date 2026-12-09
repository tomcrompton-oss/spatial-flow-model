# Three Bodies

*One of the pages of [Two Flows at Once](superposition.md), which says what the streams and waves are.*

!!! abstract "Key points"
    - With three bodies there are three streams at every place, and their waves are as good as with two.
    - The fold behind a body is no longer a line. It opens into a narrow tube, with four paths of the stream through each place inside it and two outside.
    - The streams are no longer exactly equal where the pulls cancel. That equality is a fact about two bodies.
    - This is a first look: one triangle, with one set of masses.

The other pages have two bodies. Nothing in the wave equation limits it to two, since the potentials of any number
of bodies add, so the same construction was tried with three. The bodies are at rest at the corners of a triangle:
one of a solar mass, one of half a solar mass a distance $D$ from it, and one of a quarter of a solar mass, 0.8 $D$
to one side of the line through the other two. There are then three streams at every place, one bound for each
body.

## The waves are as good as with two

Each stream moves at the escape speed everywhere, to better than one part in a million, and the leftover term in
the wave equation is no larger than it is with two bodies.

| Place | $q$ times the square of the distance to the nearest body, for the streams of the heaviest, middle and lightest body | Longest wavelength that keeps every stream's error under 1% (km) |
| --- | --- | --- |
| The middle of the triangle | −0.101, −0.034, +0.030 | 212,000 |
| 0.05 $D$ from the heaviest body | −0.192, +0.069, +0.087 | 14,300 |
| 0.05 $D$ from the middle body | +0.097, −0.198, +0.063 | 14,100 |
| 0.05 $D$ from the lightest body | +0.056, +0.091, −0.199 | 14,100 |
| 0.4 $D$ out of the bodies' plane, above the middle of the triangle | −0.110, −0.035, +0.023 | 254,000 |
| 3 $D$ from the middle of the triangle | +0.215, +0.242, −0.089 | 631,000 |

*(The same to two digits, and most to three, at two step sizes and two spacings of the differences.)*

Close to each body its own stream is nearly that of a body alone, for which the figure is −0.1875. So three waves
can be added as readily as two, wherever the wavelength is short beside the distance to a body.

## The tail opens into a tube

With two bodies a stream is folded along a line behind the other body, and the rays' brightness is infinite on
that line. The line is special because everything is the same all the way round it. A third body breaks that
sameness, and the fold is then no longer a line. Behind the middle body, the heaviest body's stream is folded on
the surface of a narrow tube, which lies to the third body's side of where the line was.

| Distance behind the middle body (km) | The tube's two edges in the bodies' plane, measured from where the line was (km) | Its width there (km) |
| --- | --- | --- |
| 20,000 | 440 and 760 | 320 |
| 100,000 | 2,660 and 8,040 | 5,370 |
| 200,000 | 6,460 and 27,170 | 20,700 |
| 400,000 | 16,060 and 104,470 | 88,400 |

*(The same to four digits at two step sizes. With the third body taken away, the same code puts the fold on the
line to within a kilometre at every distance.)*

![Three bodies at the corners of a triangle: the heaviest at the left, the middle body to its right, and the lightest above and between them. A dashed straight line runs on from the middle body, away from the heaviest. Two red curves start at the middle body and spread apart on the upper side of the dashed line, the lower one nearly straight and the upper one bending up towards the side the lightest body is on. The space between the curves is labelled as having four paths, and the space outside as having two](images/tailtube.svg)

*The tube's two edges in the bodies' plane, to scale. With two bodies the fold is the dashed line.*

Outside the tube there are two paths of the stream through each place, one that passed each side of the body, as
with two bodies. Inside the tube there are four. At 100,000 km behind the body:

| Distance from where the line was (km) | Paths of the stream through the place |
| --- | --- |
| 0, on the old line | 2, both in the bodies' plane |
| 2,000 | 2, both in the bodies' plane |
| 4,000, inside the tube | 4: two in the bodies' plane, and a matching pair above and below it |
| 10,000 | 2, both in the bodies' plane |

*(Found by sending out 161 by 161 paths in a cone round the line and refining the nearest misses. Paths that wind
round a body before they arrive would be further sheets. They are very faint, and they were not looked for.)*

The place where the line was is now an ordinary place, where the stream's density is finite. The infinite
brightness has moved to the tube's surface. Lensing has the same thing: a point mass focuses light onto a line,
and a second pull across the line opens it into a tube whose section is a star with four points (Chang and
Refsdal, 1984). The wave that stays finite on a line does not apply to a tube. Wave theory has standard waves for
a fold and for a cusp, and they have not been tried here.

## The streams' strengths

For two bodies, letting each body take in space in proportion to its mass makes the two streams exactly equal
where the two pulls cancel. With three bodies there are two places in the bodies' plane where the pull is zero,
and the rule is no longer exact at either.

| Where the pull is zero | The two nearer bodies' streams, one divided by the other |
| --- | --- |
| Two bodies, of one and of a half solar mass, for comparison | 1.000002 |
| Three bodies, between the heaviest and the middle body | 1.0029 |
| Three bodies, between the heaviest and the lightest body | 0.9186 |

*(The same to five digits at two step sizes.)*

So the equality is a fact about two bodies. The third body spoils it by 0.3% in one place and by 8% in the other,
and the fringes between a pair of streams are then not quite fully dark anywhere on the simulation's seam.

## What has not been done

One triangle with one set of masses was tried. The wave at a tail that has opened into a tube, a stream folded by
one body and then by another, and the fringes between three waves have not been worked out.

*The code: studies/three_waves.py, which follows each path with its neighbours by a fourth-order Runge–Kutta step
of 0.01 and 0.005 of the distance to the nearest body divided by the speed.*

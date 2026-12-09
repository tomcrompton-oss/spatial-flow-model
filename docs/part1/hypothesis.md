# Hypothesis

!!! abstract "Key points"
    - Newton describes gravity as a force, and general relativity describes it as the curving of space and time.
    - In general relativity, a clock held still near a body runs slow by exactly the amount that special relativity gives a clock moving at the escape speed.
    - The hypothesis takes that literally: space falls into a body at the escape speed, and a clock is slowed only by its speed through the space it is in.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Newton's Gravity](../explanatory-notes/newtonian-gravity.md): the pull, the potential and the escape speed, and how they differ.
    - [Special Relativity](../explanatory-notes/special-relativity.md): why a moving clock runs slow.
    - [General Relativity](../explanatory-notes/general-relativity.md): gravity as curved space and time, and what it predicts.

## Two views of gravity

**Newton's view** is that gravity is a force. Every mass pulls on every other mass, across empty space, with a
strength that falls off as the square of the distance between them. Space is a fixed stage on which this happens, and
time passes at the same rate for everyone. This view explains the fall of an apple and the orbits of the planets, and
it is still what engineers use to send a spacecraft to Jupiter.

It is not quite right, though. Mercury's orbit turns a little faster than Newton's law allows. Light passing the Sun
is bent twice as much as a Newtonian calculation gives. And Newton's view says nothing at all about clocks.

**Einstein's view**, general relativity, has no force of gravity. A mass curves space and time around it, and a
falling body is simply moving as straight as it can through that curved spacetime. General relativity gets Mercury
and the bending of light right. It also says that a clock near a mass runs slower than a clock far away, which has
been measured many times, and which satellite navigation has to allow for every day.

General relativity is the accepted theory, and this site uses it as the standard to test against. But curved
spacetime is hard to picture. The hypothesis on this page comes from looking for a picture that is easier to hold in
the mind.

## A coincidence between two clocks

Relativity slows clocks in two different ways.

The first is in special relativity, which has no gravity in it. A clock moving at a speed $v$ runs slow. While a time
$t$ passes for a clock at rest, the moving clock records a shorter time $\tau$:

$$
\frac{d\tau}{dt} = \sqrt{1 - \frac{v^2}{c^2}}
$$

The second is in general relativity. A clock held still at a distance $r$ from the centre of a body of mass $M$ runs
slow compared with a clock far away. Outside a body that is round and does not spin, the rate is

$$
\frac{d\tau}{dt} = \sqrt{1 - \frac{2GM}{rc^2}}
$$

Now recall the *escape speed* from Newton's gravity. It is the speed that something at a distance $r$ needs in order
to get away from the body altogether. It is also the speed that something has at $r$ if it started at rest far away
and fell straight in:

$$
v_e = \sqrt{\frac{2GM}{r}}
$$

Put that speed into the first formula, and the second formula comes out:

$$
\sqrt{1 - \frac{v_e^2}{c^2}} = \sqrt{1 - \frac{2GM}{rc^2}}
$$

This is exact. It is not an approximation that holds only for weak gravity. A clock held still in a gravitational
field runs slow by exactly the amount that special relativity gives a clock moving at the escape speed, which is also
the speed of something falling past it from far away.

## The model: space falling into a body

The hypothesis is that this is not a coincidence.

Suppose space is not a fixed stage. Suppose it moves, and that it falls into a body from every side, at the escape
speed for each distance. Then something that has fallen from rest far away is not moving through space at all. It is
being carried along by its space.

<iframe src="../../viewer/index.html?player&state=z3VFBbsIwEPwK2ksvjgmhtGoeUAmVQ1WOCCHX2RC3xo5sJxGN8vdukpZCJT6AT6MZ72pmtoUa0hmDWmHjId204CrTgw1wPu3x1JdCYi60_kM7H6xBnlda8w9vDTC4rm23DEqHOW1twRe2WcuiEe7Ly0LpDFIa8sgG5VWEYoV7NJf0s7bNJaFQZy94PJEOSy2OK2tLSIOrTsy6RKRdsICup3ylQ2-jGwNTzOh-Ho-Px-wcXxMozLuQn3tnq94lrFGjDJhNxu13foKmVs6aA5pAvQR1wKUJ6Gqh6TsxudVDHkMNUZyfedL-VbhL4uQhmiVR_LibxVGSRPMnLn1NKzKV5-jQSOxPte3YzZ5tHFya3uKbMns_frzpa5IpIYOqEdKYAdWBbjiCOm-hHbxkv71laLwK1GzCF13XfQM" width="100%" height="480" loading="lazy" title="A stone falling to the Earth, with space falling in beside it"></iframe>

*A stone dropped from far away, seen as it passes the Moon's distance and falls to the Earth. On the left is the
classical Newtonian picture, in which the stone falls through space that stands still. On the right the rings are
space itself, falling in, and the stone is carried along with them. Press play to watch.*
[Open full screen](../../viewer/index.html?state=z3VFBbsIwEPwK2ksvjgmhtGoeUAmVQ1WOCCHX2RC3xo5sJxGN8vdukpZCJT6AT6MZ72pmtoUa0hmDWmHjId204CrTgw1wPu3x1JdCYi60_kM7H6xBnlda8w9vDTC4rm23DEqHOW1twRe2WcuiEe7Ly0LpDFIa8sgG5VWEYoV7NJf0s7bNJaFQZy94PJEOSy2OK2tLSIOrTsy6RKRdsICup3ylQ2-jGwNTzOh-Ho-Px-wcXxMozLuQn3tnq94lrFGjDJhNxu13foKmVs6aA5pAvQR1wKUJ6Gqh6TsxudVDHkMNUZyfedL-VbhL4uQhmiVR_LibxVGSRPMnLn1NKzKV5-jQSOxPte3YzZ5tHFya3uKbMns_frzpa5IpIYOqEdKYAdWBbjiCOm-hHbxkv71laLwK1GzCF13XfQM){ target=_blank }

This is just another way of looking at the Newtonian view of gravity.

In general relativity, clocks record time differently depending on where they are in a gravitational potential. Take
two clocks: one stationary and far away, the second on the surface of the Earth. If we take the view that space falls
to the Earth, then the clock held still on the ground is not really still. Space is streaming down past it, so the
clock is moving up through its space at the escape speed, like a swimmer who has to swim against the tide just to
stay in one place. Special relativity slows a moving clock, and for this speed it slows the clock by exactly the
amount that general relativity requires.

![Two pictures of a clock on the ground and a clock at rest far away. In both, the clock on the ground shows an earlier hour. On the left, general relativity: nothing moves, and the clock on the ground is lower in the gravitational potential, so it runs slow. On the right, spatial flow: space is at rest far away and falls in lower down, past the clock on the ground, so that clock is moving up through its space at the escape speed, and it runs slow by the same amount.](images/groundclock.svg)

*Two pictures of the same slow clock. In general relativity's usual picture, the clock on the ground runs slow because
it sits deep in the Earth's gravity. In the flow picture, it runs slow because it is moving through the space that
falls past it.*

That gives the two ideas this view of gravity rests on:

1. Space flows towards a body, at a speed equal to the escape speed.
2. The slowing of clocks that general relativity puts down to gravity is the slowing that special relativity gives a
   clock for moving through that flowing space.

This is a way of describing general relativity, not a replacement for it. General relativity is used throughout the
site to test the model, and to make sure that it stays on track.

!!! example "Going further"
    This approach is not new. Space flowing in at the escape speed through flat space, with clocks slowed only by
    their speed through it, is the standard solution for a single body (the Schwarzschild solution) written in
    Gullstrand–Painlevé coordinates (1921–22). Hamilton and Lisle's
    ["river model of black holes"](https://arxiv.org/abs/gr-qc/0411060) (2008) develops the picture, including a
    spinning hole (see [Rotating Black Holes](rotating-black-holes.md)).

    - [Gullstrand–Painlevé Coordinates](../explanatory-notes/gullstrand-painleve.md): an explanatory note on these coordinates, and how they turn curved spacetime into flat space that flows.
    - [References: space as a flowing river](../references/references.md#the-model-space-as-a-flowing-river): where the picture has appeared before.

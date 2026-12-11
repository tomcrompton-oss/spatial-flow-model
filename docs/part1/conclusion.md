# Conclusion

!!! abstract "Key points"
    - Round a single body, space falling in at the escape speed is exact general relativity. It passes all four classical tests and describes black holes.
    - The picture is general relativity in coordinates that Gullstrand and Painlevé found, reached here from Newton and special relativity.
    - It is not yet a full account of gravity, because everything so far has one body.

## Where we started

Part 1 began with a simple observation. A clock held still at some point in a gravitational field runs slow, by
general relativity's time dilation. A clock moving at the escape speed for that point runs slow by special relativity's
time dilation, and by exactly the same amount. That could be a coincidence. The [Hypothesis](hypothesis.md) took it
literally: space itself flows inward at the escape speed, so a clock holding still is really moving through its space
at that speed, and its clock runs slow for the ordinary special relativistic reason.

## What we built

From that one idea, and the rules of [Newton and special relativity](mechanics/index.md) applied to things moving
through flowing space, we built a model, and a simulation of particles and light moving step by step through it. We
then put it through [the four classical tests](tests/index.md) of general relativity:

- [the gravitational redshift](tests/redshift.md), which it gives exactly;
- [the bending of light](tests/bending.md), the full deflection, not the half that Newton's gravity gives;
- [the precession of Mercury](tests/precession.md), its 43″ a century;
- [the Shapiro time delay](tests/shapiro.md).

Had the model come first, it would have predicted every one of these results. In each case it agrees with exact
general relativity to the accuracy of the simulation, and not only with the approximations that were used at the time.

It goes further. Close to a [black hole](black-holes.md), where general relativity is hardest to picture, the model
gives the same answers: the falling observer's clock, the distant observer's view of the fall, the probe's clock on
each leg. With a twist added to the flow, it matches a [rotating black hole](rotating-black-holes.md) too, in the tests we ran, and run
backwards it gives [white holes](white-holes.md). For a single, non-rotating body, the model doesn't approximate general relativity.
It *is* general relativity.

## The scorecard

The table lists each test, with what Newton's gravity gives on it and what the flow model gives. For Newton's gravity, light is
treated as a particle that sets out at $c$, as on [The Bending of Light](tests/bending.md).

| Test | Measured, or general relativity | Newton's gravity | The flow model |
| --- | --- | --- | --- |
| [Gravitational redshift](tests/redshift.md) | general relativity, exactly | ❌ none: every clock keeps the same time | ✅ agrees to 12 figures |
| [Light bent by the Sun](tests/bending.md) | 1.75″ at the Sun's edge | ❌ 0.87″, which is half | ✅ agrees with exact general relativity to better than 1 part in 10⁷ |
| [Mercury's perihelion](tests/precession.md) | 43″ a century | ❌ none: the orbit is a fixed ellipse | ✅ 43.01″, within 0.01% |
| [Radar delayed past the Sun](tests/shapiro.md) | general relativity, exactly | ❌ no delay: the light speeds up near the Sun and arrives early | ✅ agrees to 5 parts in 10⁸ |
| [Signals from a traveller falling into a black hole](black-holes.md) | general relativity, exactly | ❌ no horizon: with enough thrust the traveller can always climb back out | ✅ agree to the hundredth of a second shown |
| [Light and orbits round a spinning black hole](rotating-black-holes.md) | exact Kerr | ❌ no effect: a round body's spin does not change its gravity | ✅ light to 2 parts in 10⁵, orbits to 2 in 10⁴ |

*(Of the entries for Newton's gravity, only the bending of light was run in the simulation. The others follow from
Newton's theory itself, which has one time for every clock, a fixed ellipse for an orbit round a single body, and no
limit on speed.)*

Newton's gravity fails every row, and the flow model passes every row. The flow model starts from Newton's escape
speed, so the difference between the two columns is what flowing space and special relativity add.

## What we found

The reason is that we have rediscovered Gullstrand–Painlevé coordinates. In the early 1920s Allvar Gullstrand and Paul
Painlevé each noticed that Schwarzschild's solution of Einstein's equations can be written as flat space with space flowing
inward at the escape speed. Hamilton and Lisle's river model, on the [rotating black holes](rotating-black-holes.md)
page, is the same picture.

The two are the same spacetime, and not only alike. Changing whose clocks keep the time turns the one into the
other exactly, as the box shows.

??? derivation "Why flowing space is Schwarzschild's spacetime"
    Space flowing inward at $u = \sqrt{2GM/r}$, with special relativity holding in the space round each point, has
    the interval

    $$
    ds^2 = -c^2\,dT^2 + \left(dr + u\,dT\right)^2 + r^2\,d\Omega^2
    $$

    where $T$ is the flow's time, kept by clocks falling with space, $d\Omega$ is a step in direction, and $dr + u\,dT$ is a
    step outward measured against the falling space. Multiplying out,

    $$
    ds^2 = -\left(c^2 - u^2\right)dT^2 + 2u\,dr\,dT + dr^2 + r^2\,d\Omega^2
    $$

    The middle term mixes space and time. To remove it, change to the time $t$ of clocks held still, with

    $$
    dT = dt + \frac{u\,dr}{c^2 - u^2}
    $$

    Putting this in, the mixed terms cancel and

    $$
    ds^2 = -\left(c^2 - u^2\right)dt^2 + \frac{c^2\,dr^2}{c^2 - u^2} + r^2\,d\Omega^2
    $$

    With $u^2 = 2GM/r$ this is

    $$
    ds^2 = -\left(1 - \frac{2GM}{rc^2}\right)c^2\,dt^2 + \frac{dr^2}{1 - 2GM/rc^2} + r^2\,d\Omega^2
    $$

    which is Schwarzschild's solution of Einstein's equations. Adding up the change of time from far away gives the
    difference between the two clocks that [The Shapiro Time Delay](tests/shapiro.md) uses.

But we have come at it from the other side. Gullstrand–Painlevé coordinates start from general relativity, with its
curved spacetime and field equations, and pick out one special way of writing its solution for a single body. We
started from Newton and special relativity, with one physical idea added, and arrived at the same place. The flowing
space that general relativity allows as a choice of coordinates is, here, the starting point.

## The elephant in the room

So do we have a complete alternative view of general relativity, one that needs nothing more than Newton, special
relativity and flowing space?

Not yet. There is an elephant in the room that we have ignored so far. Everything in Part 1 has been about a single
body: one sun, one black hole, with space flowing straight into it. What happens when we introduce a second massive
body? Each body's flow on its own is simple. How the two combine is not, and that is where
[Part 2](../part2/two-body-problem.md) begins.

!!! example "Going further"
    - [Prior Work](../references/prior-work.md): how Part 1 compares with what is published.
    - [How Much Gravity Can Go in the Clocks?](../rabbit-holes/clocks.md): other ways of writing the same one-body result.

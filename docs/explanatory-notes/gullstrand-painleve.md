# Gullstrand–Painlevé Coordinates

!!! abstract "Key points"
    - Gullstrand–Painlevé coordinates are one way of labelling the space and time round a single round body that does not spin. They describe the same spacetime as Schwarzschild's solution.
    - Their time is the time kept by clocks that fall in from rest far away. With that time, space at each moment is flat.
    - In these coordinates gravity looks like flat space flowing into the body at the escape speed. This is the picture that Part 1 of this site starts from.
    - Nothing goes wrong with them at a black hole's horizon.

## The same spacetime, labelled differently

General relativity describes gravity round a body as a curved spacetime. To work with it, every event has to be
given labels saying where and when it is, and those labels are called coordinates. The choice of labels is free, in
the way that the grid on a map is free ([Clocks and Coordinates](clocks-and-coordinates.md)).

Karl Schwarzschild found the spacetime round a single round body in 1916, a few months after Einstein completed
general relativity. He labelled it with the time of clocks held still round the body. In his labels nothing moves,
space is curved, and clocks nearer the body run slow. This is the usual textbook description.

Paul Painlevé in 1921, and Allvar Gullstrand in 1922, each found what looked like a different solution. It was later
shown to be Schwarzschild's spacetime with a different choice of time. The two descriptions agree on every
measurement, and differ only in their labels.

## What the choice is

The time in Gullstrand–Painlevé coordinates is the time kept by clocks that are dropped from rest very far away and
fall freely towards the body. This site calls it the *flow's time*, and writes it $T$. Two things follow from that
choice.

- **Space at one moment is flat.** Take all the events that have the same $T$. The distances between them are the
  ordinary distances of flat space, with no curvature at all.
- **The curvature has gone into motion.** The falling clocks are the ones that keep the time, so they are the ones
  that count as being at rest. A clock held still above the body is then moving, outward past the falling clocks, at
  the escape speed.

Described this way, the body sits in flat space, and space flows into it from every side at the escape speed,

$$
u = \sqrt{\frac{2GM}{r}}
$$

carrying the falling clocks with it.

## The formula, for those who want it

General relativity writes a spacetime as a formula for the interval $ds$ between two nearby events. In
Gullstrand–Painlevé coordinates, for two events a time $dT$ apart and a distance $dr$ apart along a line through the
body, it is

$$
ds^2 = -c^2\,dT^2 + \left(dr + u\,dT\right)^2
$$

Three things can be read from it.

- **A clock falling with the flow** moves inward by $u\,dT$ in a time $dT$, so the bracket is zero. Its own time is
  then exactly $dT$: it keeps the flow's time.
- **A clock held still** has $dr = 0$. Its own time is $\sqrt{1 - u^2/c^2}\;dT$, which is special relativity's
  slowing for a clock moving at $u$. With the escape speed for $u$, this is general relativity's slowing of a clock
  near a body.
- **Light** has $ds = 0$, so the bracket is $\pm c\,dT$. Light moves at $c$ relative to the flowing space, and so at
  $c - u$ outward and $c + u$ inward as counted in these coordinates.

## The two times compared

At any one place, the flow's time and Schwarzschild's time tick at the same rate. Between two places they are offset
by an amount that depends only on the two distances from the body. So the two descriptions agree on how long anything
takes at one place, and disagree only about which events in different places happen at the same time
([Clocks and Coordinates](clocks-and-coordinates.md)).

The difference matters most at a black hole. Schwarzschild's labels run out at the horizon, where a clock can no
longer be held still, and in them a falling body seems never to arrive. The falling clocks pass through the horizon
without trouble, so Gullstrand–Painlevé coordinates carry on through it, all the way to the centre.

## Where the site uses this

- **Part 1 reaches these coordinates from the other side.** The [Hypothesis](../part1/hypothesis.md) starts from
  Newton's escape speed and special relativity, with space flowing in, and arrives at the same description.
  [Part 1's Conclusion](../part1/conclusion.md) says what that does and does not show.
- **Every model on the site keeps the flow's time.** A comparison with a formula written in Schwarzschild's time has
  to allow for the offset between the two, as [The Shapiro Time Delay](../part1/tests/shapiro.md) does.
- **[Black Holes](../part1/black-holes.md) draws the same fall in both times**, and shows why the horizon is
  ordinary in the flow's time.
- **[White Holes](../part1/white-holes.md) uses the mirror image**, the time of clocks carried outward, in which
  space flows out.
- **A spinning body needs more.** Chris Doran found coordinates of the same kind for a spinning hole in 2000, and
  [Rotating Black Holes](../part1/rotating-black-holes.md) uses them.
- **For more than one body, general relativity has no exact solution to write this way.** Parts 2 to 4 ask how far
  the picture of flowing space can be carried there. General relativity's own results for several bodies are
  written in other labels, [harmonic coordinates](harmonic-coordinates.md).

The original papers are listed in
[References: space as a flowing river](../references/references.md#the-model-space-as-a-flowing-river).

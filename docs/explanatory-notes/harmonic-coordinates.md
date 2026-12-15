# Harmonic Coordinates

!!! abstract "Key points"
    - Harmonic coordinates are another way of labelling the events of a spacetime. General relativity's results for several moving bodies are usually written in them, and the site quotes general relativity's first order beyond Newton in them.
    - They are chosen by a rule, not by a family of clocks. Each of the four labels, time and the three of position, must obey the wave equation, the equation that light and gravitational waves obey.
    - In these labels Einstein's equation becomes a wave equation. The pulls of separate bodies add, a moving body's field is its field at rest seen from a moving frame, and a change in a body's pull spreads out at the speed of light.
    - For one body at rest, harmonic time is the time of the clocks held still, and space at each moment is curved. Gullstrand–Painlevé coordinates describe the same spacetime as flat space flowing in.
    - Near a body no clock keeps harmonic time, and no measurement depends on the choice.

## Labels chosen by a rule

To describe a spacetime, every event in it has to be given labels saying where and when it is, and the choice of
labels is free ([Clocks and Coordinates](clocks-and-coordinates.md)). Gullstrand–Painlevé coordinates choose them
with a family of clocks: their time is what clocks falling from rest far away read
([Gullstrand–Painlevé Coordinates](gullstrand-painleve.md)). Harmonic coordinates choose them with an equation
instead.

The equation is the wave equation. It describes a ripple spreading out at a fixed speed, and sound, light and
gravitational waves all obey it. In a curved spacetime it takes a form that depends on the curvature. The rule is
that each of the four labels, treated as a quantity with a value at every event, obeys the wave equation of the
spacetime it labels.

When nothing changes with time, the wave equation becomes a simpler one, Laplace's equation. Its solutions are called
harmonic functions, which is where the name comes from.

## What the rule asks for

A harmonic function has a simple property. Its value at any point is the average of its values on a small sphere
round that point, so it has no bumps or dips of its own. The temperature in a block of metal that has settled, with
no heater inside it, is like this: no spot is warmer or cooler than the average of the spots round it.

In flat space the ordinary labels $x$, $y$ and $z$ pass this test, because they are straight. Distance from a centre
fails it. Round any point, the distance from the centre averages a little more than its value at the point, because
the points to either side are all a little further out. So harmonic labels are always of the square-grid kind, never
of the distance-and-angle kind, and distance from a body is worked out from them.

In flat spacetime the labels of special relativity pass the test, and so do the labels of any observer moving
steadily. In curved spacetime no labels can be straight everywhere. Harmonic labels are the nearest thing: each one
is as even as the curvature allows. Far from all bodies, where spacetime is flat, they become the labels of special
relativity.

## What they do to Einstein's equation

Einstein's equation says nothing about how the labels are chosen, and in labels chosen any old way it is a tangle.
Choosing harmonic labels untangles it. What is left is a wave equation for how far spacetime differs from flat. Its
source is the matter's energy and momentum, and at higher orders the energy of the field itself joins in. Readers who
know electromagnetism will recognise the step. It is the same as choosing the Lorenz gauge, which turns Maxwell's
equations into wave equations for the potentials.

Three things follow, and together they are why general relativity's calculations for several moving bodies are done
in these labels.

- **The pulls of separate bodies add.** The solutions of a wave equation add, so to the first approximation the
  potential of several bodies is the sum of each body's own. The first corrections to this simple adding come at the
  first order beyond Newton.
- **A moving body's field is its field at rest, seen from a moving frame.** Special relativity's change of frame
  turns harmonic labels into harmonic labels. So the field of a body moving steadily is its field at rest, changed
  to the moving frame as special relativity says.
- **A change in a body's pull spreads out at the speed of light.** That is what a wave equation does. The pull felt
  at a place comes from where the body was one light-travel time earlier. For slow bodies the delay shows up as one
  small extra term.

There is a price. Harmonic labels are fixed by an equation, not by anyone's clocks and rulers. Near a body every clock
runs slow against harmonic time, and a ruler held still measures a little more than the labels say. No prediction
depends on this, since no prediction depends on the labels. But near a body, the labels themselves cannot be read
from any instrument.

## One body at rest

For a single round body at rest, harmonic coordinates are easy to describe, and so are the ways they differ from
Gullstrand–Painlevé coordinates.

- **The time is the static time.** It is the time $t$ of the family of clocks held still
  ([Clocks and Coordinates](clocks-and-coordinates.md)), the usual textbook time. Its moments are the level lines in
  the left-hand panel of the figure there.
- **The radius is a little smaller.** Schwarzschild's description and Gullstrand–Painlevé's both use the radius $r$
  at which a circle round the body has a circumference of $2\pi r$. The harmonic radius is $r - GM/c^2$. That is
  1.5 km less for the Sun, and 4.4 mm less for the Earth. A black hole's horizon, at $r = 2GM/c^2$, is at a harmonic
  radius of $GM/c^2$.
- **Space at each moment is curved.** To the first order beyond Newton, a ruler held still measures more than the
  labels say, by a fraction $\Phi/c^2$ of its length, the same in every direction. In the flow's moments, space is
  flat.

The clocks are the same clocks in either description, and they run at the same rates. Only the way a rate is written
changes. In Gullstrand–Painlevé coordinates, a clock held still at radius $r$ runs slow by exactly the factor
$\sqrt{1 - 2GM/rc^2}$. Written with the harmonic radius, the same factor picks up a small term at the next order.
General relativity writes that term as $-2U^2$, and it is in the table of terms in
[What Comes From Outside](../conclusion/from-outside.md#term-by-term). For one body it comes only from the change of
radius.

## The formula, for those who want it

For one body at rest, to the first order beyond Newton, take two nearby events a time $dt$ apart and a distance $dx$
apart in the labels, in any direction. In harmonic coordinates the interval between them is

$$
ds^2 = -\left(1 - \frac{2\Phi}{c^2} + \frac{2\Phi^2}{c^4}\right)c^2\,dt^2 + \left(1 + \frac{2\Phi}{c^2}\right)dx^2
$$

Here $\Phi$ is $GM$ divided by the harmonic radius. The clocks' part is kept to one order further than the part for
space, because it counts for more: it is multiplied by $c^2$, and the part for space only by the square of a speed.
Three things can be read from it.

- **A clock held still** has $dx = 0$. Its own time is the square root of the first bracket, times $dt$.
  This is the same rate as in Gullstrand–Painlevé coordinates, written with the harmonic radius.
- **A ruler held still** measures the square root of the second bracket, which is $1 + \Phi/c^2$ to this order,
  times the distance in the labels, whichever way it points.
- **Light** has $ds = 0$. Counted in these labels, its speed is $c\,(1 - 2\Phi/c^2)$, the same in every direction.
  Near a body, light is slowed as if by glass. The slowing gives the Shapiro delay, and the change in the slowing
  across a beam bends it. In Gullstrand–Painlevé coordinates the same light moves at $c - u$ outward and $c + u$
  inward.

For several moving bodies, general relativity's interval in these labels has the same shape. Its potential is the sum
of the bodies' potentials, its clocks' part is corrected for the bodies' motion and binding, and a small extra term
joins time and space when the bodies move. [What Comes From Outside](../conclusion/from-outside.md#term-by-term) takes
the terms one at a time.

## Beside Gullstrand–Painlevé coordinates

| | Gullstrand–Painlevé | Harmonic |
| --- | --- | --- |
| How the labels are chosen | By clocks falling from rest far away | By an equation that each label obeys |
| Time near a body | What the falling clocks read | No clock's reading: every clock there runs slow against it |
| Space at one moment | Flat | Curved |
| Where gravity shows | In the flow of space | In the clocks' rates and the curved space |
| Light near a body | Moves at $c$ through the flowing space | Slowed, as if by glass |
| At a black hole's horizon | Nothing goes wrong | The time runs out, as Schwarzschild's does |
| Several bodies | The flows do not add, though the squares of their speeds do | The pulls add, to the first approximation |
| A moving body | A change of frame does not give it: seen from a moving frame, the flow's moments are no longer flat | Its field at rest, seen from a moving frame |

Neither description is the correct one ([General Relativity](general-relativity.md)). They put the same gravity in
different places. Gullstrand–Painlevé coordinates put all of it into the motion of space, and harmonic coordinates
put it into the clocks' rates and the shape of space. The first is easier to picture for one body, and it is where
the site starts. The second is easier to calculate with for several moving bodies, which is why general relativity's
results for them are written in it.

## Where the idea comes from

The rule is often called the de Donder condition, after Théophile de Donder, who used it in the early 1920s. Vladimir
Fock built his account of the motion of bodies on harmonic coordinates. He argued that, for bodies alone in otherwise
empty space, the rule fixes the labels as closely as special relativity fixes its frames, up to a change of frame and
a shift of origin, and so that they are general relativity's natural labels.

In 1952 Yvonne Choquet-Bruhat, then Fourès-Bruhat, used them to prove that Einstein's equation, given the state of
spacetime at one moment, has a solution for at least a while afterwards. Frans Pretorius used a generalised form of
them in 2005 for the first computer simulation of two black holes plunging together, merging and settling down.
Astronomers' standard frame for the solar system, the Barycentric Celestial Reference System, is defined in harmonic
coordinates, so its time scale, Barycentric Coordinate Time, is a harmonic time.

## Where the site uses this

- **General relativity's first order beyond Newton, for several moving bodies, is written in these labels.** Parts 2
  to 4 check their models against it.
- **[What Comes From Outside](../conclusion/from-outside.md#term-by-term) takes its terms one at a time**, and says
  where each comes from in the model.
- **[The Waves and Harmonic Time](../rabbit-holes/waves-harmonic-time.md)**, one of the pages of Two Flows at Once,
  finds that the waves there are drawn on harmonic time, and that the rate at which a stream's density grows measures
  how far its flow's own time is from harmonic.
- **Every model on the site keeps the flow's time.** A comparison with a formula written in harmonic labels has to
  allow for the difference: in the time, as with Schwarzschild's ([Clocks and Coordinates](clocks-and-coordinates.md)),
  and round one body in the radius too, by $GM/c^2$.

The papers are listed in [References: harmonic coordinates](../references/references.md#harmonic-coordinates).

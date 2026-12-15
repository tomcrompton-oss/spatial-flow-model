# Where Relativity Changes Clocks

!!! lookout "Lookout"
    Not a path, but a place to see the seams from. Crossing a seam, or changing from one body's stream to the other's, changes only the clocks that label each moment. This page sets that change beside four places where physics makes the same one. In none of them does anything that is measured depend on where the change is made.

!!! abstract "Key points"
    - Something crossing a seam keeps its place, its moment, and its energy and momentum. Only the clocks used to label them change.
    - A moving observer's clocks are set differently from place to place. Changing stream makes the same change of setting, without the change of position that goes with it.
    - Astronomers keep one time for the solar system and one for the Earth. The conversion between them has a difference in rate and an offset that depends on place. The jump between two moving regions has the same two parts.
    - Round a single body, the flow's time and the static time differ by an amount that depends on the distance. Converting between them is the crossing rule for bodies at rest.
    - Where no single description works everywhere, physics uses two and changes from one to the other where they meet. A magnetic monopole and a spacetime called Taub–NUT are the standard cases, and a seam is one more.

## What changes at a seam

Each region of the flow keeps a time of its own. [Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md)
explains how one event can carry different time labels, and why no measurement can choose between them. A region's
time is $T = t + \tau$. Here $t$ is general relativity's time, and $\tau$ is how far the region's clocks are set ahead
of it. For a black body at rest, $\tau$ is $S/c^2$, where $S$ is the flow's potential. Once the bodies move, $\tau$
also has a part that comes from the body's motion.

Something that crosses a seam keeps its place, its moment in general relativity's time, and its energy and momentum
as general relativity describes them. Only the way they are written changes, from one region's time to the other's
([A White Body Beside a Black Body](../seams/white-and-black.md#in-motion)). In the new region's time, its moment
moves by the jump in the clocks, $\Delta\tau$. Its momentum changes by its energy times the slope of that jump. Its
energy changes by its energy times the rate at which the jump changes with time:

$$
T_\text{after} = T_\text{before} + \Delta\tau, \qquad
\mathbf p_\text{after} = \mathbf p_\text{before} + E\,\nabla\Delta\tau, \qquad
E_\text{after} = E_\text{before}\Big(1 - \frac{\partial\,\Delta\tau}{\partial t}\Big)
$$

In the picture of [Two Flows at Once](superposition.md), where both bodies' streams are kept everywhere, the same rule
lets something change from one stream to the other at any place.

Nothing in the rule comes from the flow. It is what resetting clocks, by a different amount at each place, does to
the energy and momentum of anything moving. That is why the same rule turns up elsewhere.

## A moving observer's clocks

Two observers moving past each other disagree about which distant events happen at the same time
([Special Relativity](../explanatory-notes/special-relativity.md#at-the-same-time-depends-on-who-is-asking)). Each
sets clocks by light signals, and each finds the other's clocks set wrongly. Seen by one observer, the other's clocks
are set further and further behind towards the front, by $Vx/c^2$ at a distance $x$ ahead, where $V$ is the speed
between them. This is the relativity of simultaneity.

Changing to a moving observer's description does two things, then. It moves every position along with the observer,
and it resets the clocks, by a different amount at each place. The two have different effects on a thing's energy and
momentum. Moving the positions changes the energy, and that is the Doppler shift. Resetting the clocks changes the
momentum, by the thing's energy times $V/c^2$.

Changing stream does only the second. Both streams are drawn on the same positions, and the difference between their
velocities is carried by their flows, not by moving the positions. When the two bodies' velocities differ by
$\Delta\mathbf V$, the jump between the streams' times has a part $-\Delta\mathbf V\cdot\mathbf x/c^2$. That is the
relativity of simultaneity between the two bodies. Its slope is $-\Delta\mathbf V/c^2$, so changing stream changes a
thing's momentum by its energy times $-\Delta\mathbf V/c^2$, just as special relativity does. The energy written in
the new time is left as it was, unless the jump also changes with time.

## The solar system's time and the Earth's

Astronomers use two times that the International Astronomical Union defines
([Soffel and others, 2003](../references/references.md#changing-clocks-and-potentials)). One is the time of the solar
system as a whole, centred on its centre of mass, called Barycentric Coordinate Time. The other is the time of a frame
that moves with the Earth, called Geocentric Coordinate Time. The time kept by the Earth's atomic clocks is tied to it
at a fixed rate. The timing of pulsars, lunar laser ranging and the tracking of spacecraft all convert between the
two.

To the first order beyond Newton, the conversion has two parts.

- **A difference in rate.** The Earth's time runs slow against the solar system's, because of the Earth's speed and
  because of the pull of the other bodies where the Earth is. The rates differ by $(\tfrac12v_E^2 + U)/c^2$, where
  $v_E$ is the Earth's speed and $U$ is the potential of the Sun, the Moon and the planets at the Earth. That comes
  to about half a second a year.
- **An offset that depends on place.** At a place $\mathbf x$, the two times differ by
  $\mathbf v_E\cdot(\mathbf x - \mathbf x_E)/c^2$, where $\mathbf x_E$ is the Earth's position. This is the relativity
  of simultaneity between the solar system and the moving Earth.

A moving body's region in the carried flow has a time with the same two parts. Its clocks run at a rate set by its
body's speed and by the other bodies' pull, and they are offset from place to place through its body's velocity. In
the crossing rule, the part that changes with time changes the energy, and the part that changes from place to place
changes the momentum.

Damour, Soffel and Xu worked out the general scheme for a system of bodies
([Damour, Soffel and Xu, 1991](../references/references.md#changing-clocks-and-potentials)). Each body is given a
frame and a time of its own, suited to its own neighbourhood, and each is tied to the system's time by a conversion of
this kind. The carried flow's regions are close to this. Each body's region keeps a time of its own, and the crossing
rule converts between them at the seam.

## The flow's time round one body

For a single body at rest, the flow's time and the static time differ by $S/c^2$, and $S$ depends only on the
distance from the body
([Gullstrand–Painlevé Coordinates](../explanatory-notes/gullstrand-painleve.md#the-two-times-compared)). Painlevé and
Gullstrand wrote down the flow's time in 1921 and 1922, and it was later shown to be Schwarzschild's spacetime with a
different choice of time.

Converting a moving thing from the static time to the flow's is the crossing rule with $\Delta\tau = S/c^2$. The jump
does not change with time, so the energy is kept. Its slope points straight out from the body, so only the momentum
along the radius changes, and the momentum round the body is kept. That is the rule at a seam between bodies at rest,
where the jump is the same all along the seam. There the slope points straight across the seam, so the energy is
kept, and so is the momentum along the seam.

## Two descriptions joined where they meet

Sometimes no single description works everywhere. The standard example is a magnetic monopole, a magnetic charge on
its own, which Dirac studied in 1931 ([Dirac, 1931](../references/references.md#changing-clocks-and-potentials)). Its
field can be described by a potential, but no single potential is smooth all the way round it. Any one potential has
a line running out from the charge, called the Dirac string, along which it misbehaves. Nothing can detect the
string. It belongs to the description, not to the field.

Wu and Yang removed the string in 1975 by using two potentials
([Wu and Yang, 1975](../references/references.md#changing-clocks-and-potentials)). One describes the northern half
of the space round the charge, and the other the southern half. Where they overlap, they differ by what physicists
call a gauge transformation. A charged particle, described by a wave, has the phase of its wave shifted when it
changes from one potential to the other. Its motion does not change at all.

The model's two pictures match these two descriptions. The seam picture is like the single potential. It gives every
place one flow, and the flow jumps at the seam, which nothing can detect ([What a Seam Means](../seams/meaning.md)).
The wave picture is like Wu and Yang's two potentials ([Waves or Seams?](waves-or-seams.md)). Both bodies' streams
are kept everywhere, a thing's momentum is read against one stream's wave or the other's, and changing stream shifts
the phase it is read against. A seam is then only the place where one chooses to change.

General relativity has a case of its own. The Taub–NUT spacetime, a relative of Schwarzschild's found in 1963, has a
line running out from its centre along which its description misbehaves, much like a Dirac string. Misner removed it
the same year with two times, one for each half of the space, which differ by an amount that depends on the angle
round the axis ([Misner, 1963](../references/references.md#changing-clocks-and-potentials)). That is a seam in all
but name. But Misner's change has a price that a seam does not. Going once round the axis changes the difference
between his two times, so his time has to repeat itself, and Taub–NUT then has paths that come back to their own
past. A closed path that crosses a seam always crosses it back, so the two jumps cancel and nothing has to repeat.

## Why a jump in the flow does no harm

General relativity is often written as a series of moments of space, one after another
([Arnowitt, Deser and Misner, 1962](../references/references.md#several-bodies-and-bodies-moving)). Two things say
how each moment follows the last. The lapse says how far the clocks tick between moments. The shift says how the map
of space slides from one moment to the next. The model's flow is the shift with its sign changed.

Resetting the clocks by $\tau$ changes the flow by $c^2$ times the slope of $\tau$. So two streams' flows differ by
$c^2$ times the slope of the difference between their times, and at a seam the flow jumps by $c^2$ times the slope of
the jump in the clocks. A jump in the flow is a jump in the shift. In numerical relativity the lapse and the shift are
chosen freely as a simulation runs, to suit the calculation, and nothing that is measured depends on the choice.

Numerical relativists have also found that clocks falling freely are a poor choice for a long run. The falling clocks
are drawn together, and after a while their paths cross ([Prior Work](../references/prior-work.md)). The same thing
limits each stream, which can be used only where its clocks do not cross.

Geometry has a name for this arrangement. A surface that no single map covers, such as the whole Earth, is described
by an atlas. That is a set of maps that overlap, with a rule for converting from one map to another where they do.
Each stream is a map of spacetime of this kind, good wherever its falling clocks do not cross. Changing stream is the
conversion between two maps, and a seam is where a reader turns from one page of the atlas to the next.

## What is particular to the model

So the change made at a seam is not a new kind of thing. Relativity makes it wherever it changes from one set of
clocks to another. What is particular to the model is which clocks it uses. Each region's time, and each stream's, is
kept by clocks falling freely with one body's space, far from the body as well as near it. Changing stream means
changing which of these families of clocks is read.

!!! example "Going further"
    - [Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md): how one event can carry different time labels, and what does not depend on the choice.
    - [Where This Has Been Seen Before](waves-seen-before.md): earlier uses of two streams kept at once, as waves.
    - [Prior Work](../references/prior-work.md): where the model's pieces have been seen before, among them clocks falling freely in numerical relativity.

*The rule for crossing a seam is engine/metric.py's crossClock. It is run in studies/eccentric_light.py and
studies/white_black_moving.py, which [One Time or Many](one-time-or-many.md) and
[A White Body Beside a Black Body](../seams/white-and-black.md#in-motion) report. The comparisons on this page come
from the papers listed under [Changing clocks and potentials](../references/references.md#changing-clocks-and-potentials),
and no study on this site runs them.*

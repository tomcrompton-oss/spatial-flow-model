# Clocks and Coordinates

!!! abstract "Key points"
    - A clock measures the time along its own path, and everyone agrees on what it reads.
    - Saying *when* a distant event happens needs a whole family of clocks and a rule for setting them. That is a choice, and different choices are equally good.
    - The site uses two families round a body: clocks held still, and clocks falling with space. The second gives the flow's time.
    - Changing the family changes which distant events count as "at the same time". It changes no measurement.
    - Much of what looks strange in the model, such as seams, belongs to the choice of clocks and not to the world.

## What a clock tells you

A clock tells you how much time has passed *for that clock*, along the path it took. This is its *proper time*
([Special Relativity](special-relativity.md)). If two clocks start together, travel different ways and meet again,
they may disagree, and each is right about its own journey.

What a clock does not tell you is what time it is somewhere else. For that you need a clock at the other place, and
some agreed way of saying that the two clocks are set alike.

## Labelling events

An *event* is something that happens at one place at one moment: a flash, a collision, a clock striking twelve. To
describe a region of space and time, every event in it is given labels saying where and when it is. These labels are
called *coordinates*.

On a map of a town, the grid squares are labels of this kind. The town does not come with a grid. Someone chose
where to draw the lines, and a different grid would describe the same streets. Two things follow.

- **Facts about the town do not depend on the grid.** Whether two roads cross, and how far it is to walk from the
  station to the church, are the same on any map.
- **Statements about the labels do depend on it.** "The church is in square C4" is true on one map and false on
  another.

Time labels work the same way. A network of clocks is spread through space, with a rule for setting them, and an
event's time label is the reading of the network's clock where the event happens. All the events with the same time
label make up a *moment*. A different network, set by a different rule, slices the same events into different
moments.

## Two families of clocks round a body

Two networks appear throughout the site.

**Clocks held still.** Imagine clocks fixed in place round a body, each on its own tower. Their time is set so that
a signal from a master clock far away arrives on schedule everywhere. The time label this gives is called $t$ on the
site, and sometimes the *static time*, because with these labels nothing about a body at rest changes from one
moment to the next. This is the usual textbook choice.

It has drawbacks. The clocks on the towers do not themselves keep $t$: the lower ones run slow and have to be
corrected. And close to a black hole no tower can be built, because nothing there can be held still.

**Clocks falling with space.** Now imagine clocks dropped from rest very far away, all set alike before they are
let go. They fall freely, so they feel nothing and need no correcting. The time label they give is the *flow's
time*, written $T$. On this site these clocks are the ones at rest in the flowing space, and the flow's time is
simply what they read. They fall through a black hole's horizon without trouble.

![Two panels, each with a body's world line as a thick vertical line on the left, distance from the body across and time upwards. In the left panel, moments of clocks held still are level lines, and two events A and B lie on the same line. In the right panel, moments of clocks falling with space are curves that are highest at the body and fall away with distance, and the same A and B lie on different curves](images/moments.svg)

*The same events round a body, sliced into moments by the two families of clocks. Events A and B are at the same time for the clocks held still, and at different times for the clocks falling with space.*

## How the two times are related

For a body at rest, the two labels differ by an amount that depends only on the place:

$$
T = t + \frac{S}{c^2}
$$

Here $S$ is a quantity that grows with distance from the body. It is the flow's speed added up along the way out.
The exact form does not matter here. What matters is what kind of difference it is.

- **At any one place the two times tick together.** The difference is fixed there, so an hour by one is an hour by
  the other. Anything that stays put, or any question about how long something took at one place, comes out the
  same.
- **Between two places they are offset.** Two events in different places that have the same $t$ have different
  $T$. The two families disagree about which distant events are simultaneous, and about nothing else.

Since no measurement can decide which distant events are "really" simultaneous
([Special Relativity](special-relativity.md)), neither family is the correct one.

## What does and does not depend on the choice

| Everyone agrees | Depends on the family of clocks |
| --- | --- |
| What a particular clock reads when a particular thing happens to it | The time label of a distant event |
| Whether two things meet | Which distant events are at the same time |
| The path that light or a falling thing takes through space and time | How fast a far-off clock is running "right now" |
| The colour of light when it arrives | How far apart two things are "at this moment" |
| The angle between two rays at a telescope | Whether space is flowing, and how fast |

The last row deserves a comment. In the description with clocks held still, space does not flow at all: it is
curved and at rest. In the description with falling clocks, space is flat and flows inward. Flow is a feature of
the second description. That does not make it false, any more than a map's grid is false. It does mean the flow
should not be taken for a thing that an instrument could detect directly.

## Three examples from the site

**Falling into a black hole.** By the static time, a thing falling towards a black hole takes for ever to reach
the horizon. By the flow's time it crosses in a finite time, and by its own clock it crosses in a finite time too.
These do not contradict each other. The static labels run out at the horizon, in the way that lines of longitude
run together at the pole, and the falling clocks' labels do not ([Black Holes](../part1/black-holes.md)).

**A white hole.** A white hole is the same spacetime outside as a black hole, described with clocks that are
carried outward with space instead of falling inward. The two differ only in the choice of time
([White Holes](../part1/white-holes.md)).

**Seams.** With two bodies, each body's falling clocks give their own time, and the model uses one family near
each body. Where the two meet there is a seam, a crease in how the moments are drawn. Moving the seam changes the
labels and no measurement ([Seams](../seams/index.md)).

## Where the site uses this

- **Every model on the site keeps the flow's time**, the time of clocks falling with space.
- **Comparisons with general relativity have to allow for it.** General relativity's standard formulas use other
  time labels, so a model can be right and still give different-looking numbers until the labels are converted.
  Paths through space, and what clocks read, need no conversion.
- **When something in the model looks unphysical, the first question is whether it depends on the choice of
  clocks.** The space that seems to appear at a seam is the leading example.

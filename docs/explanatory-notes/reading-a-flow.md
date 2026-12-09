# Reading a Flow

!!! abstract "Key points"
    - A flow is an arrow at every place, giving a speed and a direction. A weather map of the wind is one.
    - A flow can come from a slope, like water running downhill on a map of heights.
    - A flow can *spread*, with more leaving a region than enters it, or *converge*.
    - A flow can *swirl*, going round like water down a plughole.
    - The site's flow of space comes from a slope and has no swirl, except round a spinning body.

## An arrow at every place

A map of the wind shows an arrow at each point: its direction is the way the air is moving there, and its length
is how fast. Mathematicians call this a *vector field*. This site calls it a *flow*, and the one it cares about is
the flow of space, written $\mathbf u$. Bold letters on the site are arrows, with a size and a direction. Plain
letters are numbers.

Three questions can be asked about any flow, and the main text asks all three from Part 2 on.

![Three panels of blue arrows. Slope: arrows point inward across three grey rings, downhill on a map of heights. Spreading: arrows point outward from a centre, and are longer outside a dashed ring than inside it. Swirl: arrows go round a centre in a circle](images/flowreading.svg)

*Three things a flow can do. It can run down a slope, it can spread, and it can swirl.*

## Slope

Take a map with contour lines showing the height of the land. At each point the ground slopes most steeply in one
direction, at right angles to the contours. An arrow pointing that way, with a length saying how steep it is, is
the *slope* of the map. Water runs along it.

So a single number at each place, the height, gives an arrow at each place, the slope. On the site the slope of a
quantity $S$ is written $\nabla S$, and read "the slope of $S$". Two examples matter.

- **The pull of gravity is the slope of the potential.** The potential is the map of heights, and things are
  pulled downhill ([Newton's Gravity](newtonian-gravity.md)).
- **The flow of space is the slope of $S$.** The site builds a quantity called $S$ for each body, and the flow
  runs down it: $\mathbf u = -\nabla S$ ([Potential Flow](../part2/potential-flow.md)).

A flow that comes from a slope in this way is called a *potential flow*. Not every flow does.

## Spreading

Draw a closed curve in the flow, and compare how much flows out of it with how much flows in. If more leaves than
enters, the flow is *spreading* there. If more enters than leaves, it is *converging*. Mathematicians call the
measure of this the *divergence*, written $\nabla\cdot\mathbf u$. It is a plain number at each place: positive for
spreading, negative for converging.

Water flowing steadily along a pipe neither spreads nor converges: what goes in one end comes out the other. A
spring in a pond is a place where the flow spreads, and a plughole is a place where it converges.

The flow of space converges round a body. Space flows in from all sides, and its speed does not rise fast enough
to make up for the shrinking room. Read literally, space is being used up as it goes in. And at the seam between
two bodies the flow spreads, so read literally, space is being made there. [What a Seam Means](../seams/meaning.md)
asks whether that reading should be taken literally, and finds that it should not.

## Swirl

Put a small paddle wheel in a flow. If the flow pushes harder on one side of the wheel than the other, the wheel
turns. The flow has *swirl* there. Mathematicians call it *curl*, written $\nabla\times\mathbf u$.

Swirl is not the same as going round a bend. Water in a straight river has swirl if it runs faster in the middle
than at the banks, because a paddle wheel near the bank would turn. And water can go round a centre with no swirl
at all, if its speed falls off with distance in just the right way.

There is a second way to test for swirl. Walk round a closed loop, adding up how much the flow is with you or
against you at each step. With no swirl inside the loop, the total is zero.

The link to the last two sections is the important one.

- **A flow that comes from a slope has no swirl.** Walk round any loop on a hillside and you come back to the
  height you started at, so the ups and downs add to zero.
- **A flow with no swirl comes from a slope.** If the total round every loop is zero, a map of heights can be
  built for the flow.

So "no swirl" and "comes from a slope" say the same thing. The site uses this constantly: its flow of space for
several bodies is required to have no swirl, and that is what allows it to be the slope of a single $S$.

## Jumps

A flow can also change suddenly across a line, with the arrows on one side pointing a different way from the
arrows on the other. The site calls such a line a *seam*. Along it the questions above need care: the flow may
spread or converge there even though it does neither on either side. [Seams](../seams/index.md) is about these.

## How fast the flow speeds up

One more quantity appears on the site. Follow a small piece of the flow as it moves, and ask how quickly its
velocity changes. That is the flow's *acceleration*.

For the flow of space round a body, the acceleration is exactly the pull of gravity, $g$. Space falls in, speeding
up as it goes, at the rate a dropped stone would. This is how the model gets Newton's gravity: something at rest
in the flow is carried along with it, and so falls at $g$ ([Newtonian](../part1/mechanics/newtonian.md)).

This works only if the flow has no swirl. A flow with swirl speeds up at something other than $g$, which is the
reason the model insists on having none.

## The symbols

| Written | Read as | What it is | Its meaning for the flow of space |
| --- | --- | --- | --- |
| $\mathbf u$ | the flow | an arrow at each place | the velocity of space there |
| $\nabla S$ | the slope of $S$ | an arrow at each place | the flow is minus this |
| $\nabla\cdot\mathbf u$ | the spreading of the flow | a number at each place | negative round a body, where space converges |
| $\nabla\times\mathbf u$ | the swirl of the flow | a turning at each place | zero, except round a spinning body |

## Where the site uses this

- **[Potential Flow](../part2/potential-flow.md)** chooses the flow round several bodies by asking for the right
  speed and no swirl.
- **[Rotating Black Holes](../part1/rotating-black-holes.md)** and
  [Spinning Bodies](../part4/spinning-bodies.md) are the cases where the flow does swirl.
- **[Flows With Curl](../rabbit-holes/flows-with-curl.md)** looks at what happens if swirl is allowed more widely.
- **The players** draw the flow as arrows, and can draw the pull as a second set
  ([Using the Players and the Simulator](../about/players.md)).

# The Two Body Problem

!!! abstract "Key points"
    - With two bodies, their potentials say how fast space must flow, but nothing says in which direction.
    - The two obvious answers fail: adding the two flows (model 2.A) and pointing the flow along Newton's $g$ (model 2.B).

## Where we are

Part 1 took one idea: that space flows into a body at the escape speed, $u = \sqrt{2GM/r}$, and that clocks run slow
by their speed through that space. Adding only Newton's mechanics and special relativity, it gave Newton's gravity,
all four classical tests of general relativity, and black holes, all in agreement with exact general relativity. For a
single, non-rotating body, the flowing space *is* general relativity.

But a single body is the easy case. Space flows straight towards it, at a speed that depends only on the distance, and
symmetry settles everything else. The universe has more than one body in it.

## A second body

Add a second body, the same size as the first, and hold both still for now. (What keeps them apart doesn't matter
yet: this part of the story is about bodies at rest.) Each has its own gravitational potential, and near both, the
potentials add:

$$
\Phi = \frac{GM}{r_1} + \frac{GM}{r_2}
$$

where $r_1$ and $r_2$ are the distances to the two bodies. The hypothesis ties the speed of space to the potential:
$\tfrac12 u^2 = \Phi$, so that clocks held still are slowed as general relativity says. Space should flow at

$$
u = \sqrt{\frac{2GM}{r_1} + \frac{2GM}{r_2}}
$$

That is a speed, and the hypothesis gives no direction to go with it. The natural first guess is that space falls
towards where the pull is, along Newton's $g$. The diagram draws that guess.

![Two equal bodies at rest. Grey lines join points of equal potential: rings round each body close in, a figure eight through the point midway between them, and rings round both further out. Blue arrows show space falling at the speed the potential sets, along g: straight in towards the pair far away, straight in towards each body close to it, and near the centre coming in from above and below and leaving towards each body along the line between them. At the centre itself there is a question mark](images/twobodies.svg)

*A first guess: space falling at the speed the potential sets, along g, round two equal bodies. At the point midway between them it has a speed but no direction.*

## Far away, or close to either body

From far away the pair looks like a single body of twice the mass. The potential is close to $2GM/r$, and space
flows straight in towards the pair at close to $\sqrt{4GM/r}$, just as it would round one body. Everything in Part 1
carries over.

Close to either body, its own potential dominates. The other body adds a little to the speed of space and tips its
direction slightly, but the flow is nearly that body's own, straight in at nearly $\sqrt{2GM/r}$. Again, Part 1
carries over, with a small correction.

## The centre

The trouble is in between, and it is clearest at the centre, midway between the two bodies.

There, the two bodies pull equally in opposite directions, so $g$ is zero. Something let go at rest at the centre
stays where it is. But the potential there isn't zero: it is the two bodies' potentials added, deeper than anywhere
else at that distance from either body. General relativity says a clock held still at the centre runs slow by both
bodies' time dilation together. So, by the hypothesis, space at the centre must be moving past that clock, fast: at
$\sqrt{8GM/d}$, where $d$ is the distance between the bodies.

Moving in which direction? Nothing picks one. The two bodies are the same, so space has no reason to flow towards one
rather than the other, and no reason to flow up rather than down. The diagram shows the difficulty: just above and
below the centre, space comes in towards it; just to either side, it leaves towards the bodies. At the centre itself
it would have to be moving at full speed in all of those directions at once.

## Two obvious ways out

Two models suggest themselves at once. Neither is kept, so each has a letter in place of a number, and a page of its
own in [the Rabbit Holes](../rabbit-holes/discarded-models.md).

**Model 2.A: added flows.** Give each body the flow it would have alone, straight in towards it, and add the two as
vectors. This is the first thing anyone would try, because it is how Newton's pulls combine, and each body's own flow
is already known from Part 1.

It fails because speeds do not add the way pulls do. At the centre the two flows are equal and opposite, so they
cancel, and space doesn't move. A clock held still there would run at the rate of a clock far away, with no time
dilation at all, which isn't what general relativity says. Away from the centre the speed of the added flows no
longer matches the potential, so space no longer falls at Newton's $g$. With the Sun held 1 AU from the Earth, space
at the Earth's surface falls wrongly by 74 m/s², several times $g$ itself, and a clock on the equator runs fast and
then slow as the Earth turns, by up to 69 microseconds in a day. [Added Flows](../rabbit-holes/added-flows.md) has the full account.

**Model 2.B: flow along g.** Keep the speed that the potential sets, and point it along Newton's $g$. That is the
first guess, drawn in the diagram above. It is worth trying because it gives the right speed everywhere, so clocks held still are right, and
the right direction near either body.

It fails in two ways. At the centre $g$ is zero and has no direction to give. And between the bodies the lines of $g$
give the flow a little swirl, so space falls at the wrong rate: by 0.54 m/s² at the Earth's surface.
[Flow Along g](../rabbit-holes/flow-along-g.md) has the full account.

With one body, the speed of space and its direction came from the same place: the body. With two, they come apart.
The potential says how fast space must move, but nothing says which way. That is the two body problem, and the rest
of Part 2 is about how to resolve it.

*The code: studies/flow_gravity.py (how fast space falls at the Earth's surface, in models 2.A and 2.B),
studies/multi_body_clocks.py (the clock on the equator, in model 2.A).*

!!! example "Going further"
    - [2.A Added Flows](../rabbit-holes/added-flows.md): the full account of the first model that failed.
    - [2.B Flow Along g](../rabbit-holes/flow-along-g.md): the full account of the second.
    - [Each Body Separately](../rabbit-holes/each-body-separately.md): a third way of combining bodies, with no single flow.

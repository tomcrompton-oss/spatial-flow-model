# Two Streams

*One of the pages of [Two Flows at Once](superposition.md), which says what the streams and waves are.*

!!! abstract "Key points"
    - The two flows at a place cannot be added as arrows. Their mean is too slow to be the model's flow.
    - Each body's flow can instead be kept over the whole of space, as a *stream* with its own density.
    - No space is made at the seam. Each stream's amount is kept straight through it.
    - If each body takes in space in proportion to its mass, the two streams are exactly equal where the two bodies' pulls cancel, which is where the simulation draws its seam.
    - Light carried by either stream alone follows general relativity's path. Part 2's model is not quite indifferent to the choice of stream, and the simulation's seam picks the better one at each place.

Everything here is for bodies at rest, in flat space unless it says otherwise, with two bodies of a solar mass
200,000 km apart, a distance called $D$.

## Flows do not add

The first thing to try is the mean of the two flows at each place, each weighted by its density.

![Two bodies, with arrows showing the mean of their two flows at each place. Far from the bodies the arrows are long and point inward. Between the bodies, and along the dashed line half way between them, the arrows are short and point along that line towards the bodies' axis. There is no line across which the arrows jump](images/meanflow.svg)

*The mean of the two flows. Each arrow's length is the mean flow's speed as a share of the escape speed there.*

The mean flow has no seam, but it is too slow to be the model's flow. On the plane half way between two equal
bodies it moves at 4% of the escape speed close to the line through them, 46% at 0.3 $D$ from the line, and 93% at
2 $D$. The model needs space to move at the escape speed, since that sets the rate of a clock held still. Each of
the two flows does. Their mean does not, because where the flows oppose each other they cancel. This is the same
failure as [2.A Added Flows](added-flows.md).

## Two streams

Instead, let each body's flow fill the whole of space, with its own density. There are then two *streams* at every
place, one bound for each body. The seam is no longer a boundary. It is only the surface on which the two streams
are equally far along.

### No space is made at the seam

A box across the seam shows what this changes. For the single flow, a cube 1,000 km across on the seam between two
equal bodies has 3.79 box-fulls of space appearing in it every second
([What Is Kept for Space](space-conservation.md#a-box-across-the-seam)). For each stream:

| Through a cube 1,000 km across, centred on the seam | In (units of space a second) | Out | Out less in, as a share |
| --- | --- | --- | --- |
| Two equal bodies, either stream | 4.8954 × 10¹⁸ | 4.8954 × 10¹⁸ | 4 × 10⁻¹¹ |
| Ten to one, the heavy body's stream | 1.9827 × 10¹⁹ | 1.9827 × 10¹⁹ | 9 × 10⁻¹² |
| Ten to one, the light body's stream | 1.3574 × 10¹⁹ | 1.3574 × 10¹⁹ | 5 × 10⁻¹¹ |

*(The same to eight digits with 3 and with 4 points along each side of the cube, and at two step sizes.)*

Each stream comes in from far away, passes through the seam and goes on to its own body, with its amount kept all
the way. The space that the single flow seems to make at the seam is the far body's stream, which the single flow
stops counting there. This also disposes of the difficulty that [What Is Kept for Space](space-conservation.md)
ended on, that for unequal bodies no density agrees on both sides of the seam. Nothing needs to agree, because
neither stream ends there.

### The strength of one stream against the other

For equal bodies the two streams are equal by symmetry. For unequal bodies their relative strength is a free
number, which the single flow does not have. One rule sets it.

**Let each body take in space at a rate in proportion to its mass.** For one body alone this has a simple meaning:
the current of space, its density times its flow, is then the body's pull $\mathbf g$ times a constant that is the
same for every body. With this rule, the two streams are exactly equal at one place: the point between the bodies
where their pulls cancel.

| Heavy body's mass, over the light body's | The heavy stream's density over the light stream's, where the pulls cancel |
| --- | --- |
| 2 | 1.000007 |
| 10 | 1.000046 |
| 100 | 1.000380 |

*(From volumes followed down each stream, 0.001 $D$ off the line through the bodies. The differences from 1 come
from being off the line. On the line the formula below gives 1 to nine digits.)*

That point is where the simulation draws its seam. So the rule ties the two streams to the single flow's own seam:
they balance at the one point the seam is pinned to. Away from that point they do not. Along the ten to one pair's
seam the heavy stream is 1.02 times the light one near the line, 1.63 times at 0.3 $D$ from it, and 5.68 times at
1 $D$.

**Why it is exact.** The paths of things falling from rest round two bodies can be worked out exactly in a special
pair of coordinates, and in those coordinates the line between the bodies is measured by a quantity $\eta$ that
runs from −1 at one body to +1 at the other. For paths close to the line, each stream's density at a place on it
depends on how far that place is from the stream's own body, measured by the integral

$$
I = \int \frac{d\eta}{2\sqrt{\big[(M_0 + M_1) + (M_1 - M_0)\,\eta\big]\,(1 - \eta^2)}}
$$

taken from that body to the place. With intake in proportion to mass, the heavy stream's density over the light
stream's is $\sinh^2(k I_1)/\sinh^2(k I_0)$, where $I_0$ and $I_1$ are the integrals from each body and
$k = \sqrt{2(M_0 + M_1)}$. The two streams balance where $I_0 = I_1$, the half-way point of the integral. A change
of variable shows that the integral is symmetric about the place where the distances to the two bodies are in the
ratio $\sqrt{M_0/M_1}$, which is exactly where the pulls cancel. So the point where gravity vanishes is the true
middle of the line, in the coordinate that the paths themselves pick out. The formula agrees with volumes followed
down each stream to 4 parts in 100,000 at other places on the line, and with a thirty-digit integration of the
paths to nineteen digits where the pulls cancel.

**The streams' combined current is nearly the pull.** With the same rule, the two streams' currents added together
point along Newton's pull to within a degree or two between and around the bodies, and are 1% to 7% smaller in
size. The combined current vanishes where the pull vanishes, but it is not the pull: the pull has no swirl and the
current has a little.

One other way of setting the strength was tried and fails. The two streams together do not arrive evenly from all
directions far away, whatever their strengths, because each stream is brightest along its own tail. The light
body's stream is seven times denser behind the heavy body than on its own side.

## Light carried by one stream alone

If both streams fill the whole of space, a thing moving through it could be carried by either. Does it matter
which? Here light is sent past both bodies with the whole of space taken as one body's stream, so that the other
body has no region of its own. That is the seam's constant put past its limit
([Where a Seam Can Be](../seams/where.md#the-limit)). Each path is compared with general relativity from the same
start, over about 1.4 million km.

| Light, past two equal bodies | With the simulation's seam | All space the left body's stream | All space the right body's stream |
| --- | --- | --- | --- |
| **In Part 2's model, with space curved** | | | |
| Along the line's direction, 0.2 $D$ from it | 24 m | 837 m | 1,043 m |
| Across the line, between the bodies | 33 m | 41 m | 33 m |
| Across the line, behind the left body | 11 m | 11 m | 40 m |
| **With general relativity written exactly in the flow's time** | | | |
| Along the line's direction, 0.2 $D$ from it | 2.3 m | 2.0 m | 2.3 m |
| Across the line, between the bodies | 0.7 m | 0.5 m | 0.7 m |
| Across the line, behind the left body | 1.0 m | 1.0 m | 2.1 m |

*(Furthest distance from general relativity's path. The midpoint rule, with steps of 2 and 1 milliseconds. The first
block is at the longer step and changes by less than 1% at the shorter, apart from the figures of tens of metres.
The second block is at the shorter step, where each figure is about a quarter of what it is at the longer: it is
the step's own error.)*

For the ten to one pair, in Part 2's model, the first path is 125 m out with the simulation's seam, 1.8 km out with
all space the heavy body's stream, and 28 km out with all space the light body's stream. In the exact form all
three are within 35 m.

- **Either stream alone gives general relativity's paths.** With general relativity written exactly in the flow's
  time, light follows the same path whichever body's stream carries it, to the accuracy of the arithmetic. The two
  streams are two descriptions of the same thing.
- **No crossing rule is needed, except at a tail.** A stream that fills all of space has no seam but its own tail,
  behind the other body. The rule is needed only there, or to change from one stream to the other part of the way.
- **Part 2's model is not indifferent to the choice.** A path that passes a body carried by the other body's stream
  is out by up to a kilometre for equal bodies, and by 28 km when the light body's stream is used past the heavy
  body. This is the shortcut found in
  [Where a Seam Can Be](../seams/where.md#a-body-in-the-other-bodys-flow): the model is good where the flow runs
  along the pull, and each body's own stream does that best near its own body.

So the seam is not needed for the physics. Its practical job is to keep each body in the stream that Part 2's
shortcut suits.

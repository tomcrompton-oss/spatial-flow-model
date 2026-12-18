# Where a Seam Can Be

!!! abstract "Key points"
    - The seam is any curve on which the two bodies' $S$ differ by a constant. The simulation picks one constant, and nothing in the flow requires it.
    - As the constant changes, the seam moves from a line behind one body, through a closed curve round it, to an open curve between the bodies, and on to the other body. A closed seam has a tail, a second seam on the line behind the enclosed body.
    - Moving the seam a little changes paths by tens of metres in a million kilometres. A clock thrown between two bodies keeps the same time wherever the seam is.
    - Closing the seam round a body costs up to a kilometre in 1.4 million in Part 2's model, through a shortcut in that model. With the flow corrected, light follows general relativity's path wherever the seam is.

## Where the simulation puts it

Along the line through two equal bodies, each body's $S$ rises away from it. The flow's $S$ is the smaller of the two,
which makes a ridge where they cross, and the flow runs down $S$, away from the ridge on both sides:

![S along the line through two equal bodies. The left body's S rises from zero at the left body; the right body's S rises from zero at the right body. The flow's S, a thick line, is the smaller of the two: it rises from each body and peaks where they cross, half way between, which is the seam. A copy of the right body's S raised by a constant a crosses the left body's further to the right: the seam moved. Arrows below show the flow running down S, away from the seam on both sides](../part2/images/seamprofile.svg)

*S along the line through two equal bodies. The flow's S (thick) is the smaller of the two bodies' own, and the seam is where they cross. Raising one by a constant moves the seam.*

The seam is where the two bodies' $S$ are equal. In the simulation, one body's $S$ carries a constant, chosen so that the
seam passes through the point between the bodies where their pulls cancel and $g = 0$.

- **Two equal bodies:** the plane half way between them.
- **Unequal bodies:** a curve round the lighter body, through the point where $g = 0$. For the Sun and the Earth, it
  is a bowl round the Earth about 260,000 km out on the Sun's side, opening away from the Sun. It crosses the Moon's
  orbit, as [Curved Space](../part2/curved-space.md) shows.
- **Three or more bodies:** a seam between each pair, meeting where all the pulls cancel, as
  [Multiple Bodies](../part2/multiple-bodies.md) shows.

## Somewhere else?

Nothing in the flow requires the constant to be that one. Adding any constant $a$ to one body's $S$ moves the seam,
and the flow is still a flow with no swirl and the right speed everywhere: the seam is any curve where
$S_0 = S_1 + a$.

![Seams for two equal bodies (left) and for one body four times the other (right). The engine's seam, thick and dashed, passes through a dot between the bodies where g is zero. Either side of it, thinner dashed curves are other seams, each where the two bodies' S differ by another constant, bending round one body or the other. On the left, a grey circle round the right body, which crosses these curves, is marked as not a seam](../part2/images/seamlevels.svg)

*The simulation's seam (thick, dashed) passes through the point between the bodies where g is zero. The thinner dashed curves are other possible seams. The grey circle is not one.*

The simulation moves the seam between two solar masses 200,000 km apart by up to 23,000 km towards either body,
shifting the constant by up to 0.3 of $S$ at the point where $g = 0$. Light crosses each, with space curved:

<iframe src="../../viewer/index.html?player&run=../runs/seams/placement.full.json" width="100%" height="520" loading="lazy" title="Light crossing seams in different places"></iframe>

*The seam in three places (dotted): moved towards the left body (blue), the simulation's (grey) and moved towards the
right body (orange); light crossing each, in the same colour, and general relativity's path (dashed). They lie on top
of each other.*
[Open full screen](../../viewer/index.html?run=../runs/seams/placement.full.json){ target=_blank }

| The constant (of $S$ at $g = 0$) | Where the seam crosses the line between the bodies | Light, furthest from general relativity's path |
| --- | --- | --- |
| −0.3 | 23,000 km towards the left body | 19–132 m |
| −0.1 | 7,800 km towards the left body | 5–99 m |
| 0, the simulation's | half way | 9–81 m |
| +0.1 | 7,800 km towards the right body | 20–62 m |
| +0.3 | 23,000 km towards the right body | 20–48 m |

*(Each over a path of about a million kilometres.)* Moving the seam changes each path by tens of metres in a million
kilometres, about 1 part in 10⁷. That is no more than the paths already differ from general relativity's with the
seam where the simulation puts it.

## How far can it be moved?

All the way. The constant can take any value between two limits, and the limits are the two bodies themselves. The
view on [the opening page](index.md#the-seam-in-one-picture) covers the whole range for two equal bodies. The view
below does the same with a second slider, which sets the right body's mass from a tenth of the left body's up to the
same. It starts at a tenth:

<iframe src="../../viewer/seams.html?player&ratio=0.1" width="100%" height="600" loading="lazy" title="The seam moved from one body to the other, with the right body's mass chosen"></iframe>

*The left body has ten times the mass of the right one to start with. The seam is then closed round the heavy body up
to 43, open from there to 94, and closed round the light body above that. The simulation's seam is at 81. As the
right body's mass rises to the left's, these values move to 24, 76 and 50, and the text below the picture gives them
for the masses chosen. While the seam is at the simulation's, it stays there as the mass changes.*
[Open full screen](../../viewer/seams.html?ratio=0.1){ target=_blank }

The four diagrams below pick out the stages for two equal bodies, as the seam is moved from the middle towards the
left body.

![Two equal bodies with a straight seam half way between them. Arrows show the flow: on the left of the seam it runs towards the left body, and on the right towards the right body](../part2/images/seamflow1.svg)

*The simulation's seam. Each body's flow fills its own half.*

![The same two bodies with the seam moved towards the left body. It now curves round the left body and runs off to the left, above and below. Inside the curve the flow runs to the left body, and everywhere else to the right body](../part2/images/seamflow2.svg)

*An open seam. The left body's region is a wedge that runs off to infinity.*

![The seam is now a closed, egg-shaped curve round the left body, longer behind the body than in front. A dashed line, the tail, runs from the back of the egg away to the left along the line through the bodies. Outside the egg all the flow runs to the right body, and above and below the tail it points away from the tail](../part2/images/seamflow3.svg)

*A closed seam, with its tail. Everywhere outside it the flow is the right body's.*

![The closed seam has shrunk until it is hidden under the left body. The dashed tail runs from the left body away to the left. Nearly all the flow runs to the right body](../part2/images/seamflow4.svg)

*A small closed seam, too small to see at this scale.*

**A closed seam can be any size.** Just after it closes, the region inside it is as large as you like. As the
constant nears its limit the region shrinks to nothing, so there is no smallest region that a body must keep. Close
to the body the seam has a fixed shape, four times as far from the body behind it as in front.

![Two panels of closed seams. On the left, two equal bodies, with closed seams of several sizes round the left body. On the right, one body ten times the other, with closed seams round the heavy body on the left and, in red, smaller closed seams round the light body on the right. In both panels the simulation's own seam is a thick dashed line between the bodies, and each closed seam has a dashed tail along the line through the bodies, behind its body](../part2/images/seamclosed.svg)

*Closed seams for two equal bodies (left) and for one body ten times the other (right), with the simulation's seam
for comparison. Each box is 3.2 times the distance between the bodies across.*

## The tail

A closed seam is not the whole seam. Outside it the flow is the other body's everywhere. That body's paths pass the
enclosed body on both sides and meet again on the line behind it, where the flow's part across the line changes
sign. So the line from the back of the closed seam outwards is a second seam, the *tail*. The other body's $S$ is the
same on both sides of it, by symmetry, so the two times agree, and the flow leaves it on both sides. It needs the same
crossing rule, which the simulation applies there.

Paths are sent across the tail of a closed seam round one of two equal bodies, with the constant at 0.15 of its range
and space curved, and compared with general relativity from the same start:

| Path | With the rule: furthest from general relativity's path | Without the rule | The same path with the simulation's seam, which has no tail |
| --- | --- | --- | --- |
| light straight across the tail | 11 m | 15 km | 4 m |
| light at 45° to it | 89 m | 3,600 km | 18 m |
| light at 10° to it | 3 m | 520 km | 2 m |
| a particle at 3,000 km/s straight across | 1.8 km | 66,000 km | 0.9 km |

*(Each over about a million kilometres, except the path at 10°, which is half that. The figures with the rule change
by less than a fifth when the step is halved. The step is 2 milliseconds for light, by the midpoint rule.)*

With the rule, a path that crosses the tail follows general relativity's path about as well as the same path does
when there is no tail to cross. Without the rule it kinks, as at any seam. The tail has been tested with two black
bodies only.

**Even one body can have a tail.** The model's single body has no seam only because the clocks that set its time fall
straight in from every direction. Clocks arriving from rest far away along one direction, as they would for a body
moving through space that is at rest far away, travel on parabolas round it. With $\hat{\mathbf n}$ pointing the way
they come from, their $S$ is $2\sqrt{GM(r + \hat{\mathbf n}\cdot\mathbf x)}$, against the model's $2\sqrt{2GMr}$.
Both give space the escape speed everywhere, with no swirl. But every point behind the body is passed by one clock
that came round above it and one that came round below, and the time switches from one to the other on the
half-line behind the body.

<iframe src="../../viewer/index.html?player&run=../runs/seams/observers.full.json" width="100%" height="520" loading="lazy" title="Observers arriving from one side, round one body"></iframe>

*Observers arriving from rest far away on the left, on parabolas round one solar mass: coming round above it (blue) and
below it (orange). They cross on the half-line behind the body (pink, dashed), where the time switches from one family
to the other.*
[Open full screen](../../viewer/index.html?run=../runs/seams/observers.full.json){ target=_blank }

Close to a body that sits in another body's flow, that flow arrives from one side, and its tail is this half-line.
So a seam belongs to the clocks chosen to set the time, not to the bodies.

## The limit

As the constant nears its limit, the closed seam shrinks onto its body and the tail reaches in to meet it. What is
left is a single seam, a half-line from the body away from the other body. So two bodies have three kinds of seam: an
open seam between them, a closed seam with a tail, and, in the limit, a tail alone. All of space then falls towards
the other body, and the enclosed body has no region of its own.

That breaks the last of the conditions on [Crossing a Seam](crossing.md#the-rule-in-general), but only as a matter
of accuracy. With general relativity written exactly in the flow's time, light follows general relativity's path to
within a few metres whichever body all of space falls towards. In Part 2's model the limit costs what a closed seam
costs. The last two columns of the table at the end of this page measure both, and
[Two Flows at Once](../rabbit-holes/waves-streams.md#light-carried-by-one-stream-alone) sends more paths.

## The same clocks with the seam moved

The clocks of [Crossing a Seam](crossing.md#a-clock-crossing-the-seam) are run again with the seam moved as far
towards the left planet as it will go, so that all of space falls into the right planet and only the tail behind the
left planet is left. The five clocks start at the same places, moving in the same ways, at the same moments.

<iframe src="../../viewer/index.html?player&run=../runs/seamClocksTail/seamClocksTail_bars.full.json" width="100%" height="640" loading="lazy" title="The same five clocks with the seam moved to the tail behind the left planet, and the global time clock"></iframe>

*The same five clocks, with all of space falling into the right planet. The seam is now only the line behind the left
planet. The same clocks with marked bars are
[here](../../viewer/index.html?run=../runs/seamClocksTail/seamClocksTail_marks.full.json){ target=_blank }.*
[Open full screen](../../viewer/index.html?run=../runs/seamClocksTail/seamClocksTail_bars.full.json){ target=_blank }

The pink clock now crosses no seam. It leaves the left planet moving just as the right planet's falling clocks do
there, so it has no arrow w, and it keeps the global time all the way. What has changed is the global time. It is now
kept everywhere by the right planet's falling clocks, and on the left these are ahead of the left planet's, by
0.23 ms at the left planet. So the moment at which the clock is thrown, which the first player called 0, this one
calls 0.23 ms, and the clock still arrives at 1.745 ms. It is the same clock, compared with two different global
times. The held clocks still run at 0.956.

| | The seam in the middle | The seam at the tail |
| --- | --- | --- |
| The thrown clock: its own time on arrival | 1.51558 ms | 1.51558 ms |
| The thrown clock: the global time on arrival | 1.74543 ms | 1.74543 ms |
| Each held clock: its rate | 0.956092 | 0.956092 |
| The falling clock on the right: where it is after 1.745 ms of its own time | (67.11, −74.32) km | (67.11, −74.32) km |
| The falling clock on the left: where it is after 1.745 ms of its own time | (−67.11, −74.32) km | (−64.83, −68.99) km |

*(The thrown clock's own times on arrival differ by 6 parts in 10 million at the step used, and by a quarter of that
at half the step, so the difference is the step's own error.)*

One clock does not quite agree, the one falling on the left. It now falls through the right planet's flow, which
crosses the left planet's pull at an angle, and that is where Part 2's model takes a shortcut (the next section).
After the same time on its own clock it is 5.8 km from where it is with the seam in the middle. Only along the line
between the planets, where the pink clock travels, are the two flows exactly the same. General relativity written
exactly in the flow's time is the same spacetime whichever planet's flow it is written in, and in that form the clock
ends 93 m from where it does with the seam in the middle. As the planets are made lighter, the model's difference
shrinks as the square of the flow's speed, and general relativity's as the fourth power. What is left there comes
from the terms beyond the first post-Newtonian order, which that form leaves out.

## A body in the other body's flow

Closing a seam changes something else. Light that passes close to the enclosed body, outside the closed seam, passes
it in the other body's flow. It crosses no seam, and yet in Part 2's model it follows general relativity less
closely. Light 0.2 $D$ from the line through two equal bodies, where $D$ is the distance between them, ends about
1,040 m from general relativity's path after 1.4 million km, against 24 m with the simulation's seam. When the
enclosed body is the heavier of a ten to one pair, it ends 28 km out.

**The seam is not the cause.** General relativity can be written exactly in the flow's time, for any seam, and in that
form the same light follows general relativity's own path to within a few metres wherever the seam is, as the table
below shows.

**The cause is a shortcut in Part 2's model.** Written exactly in the flow's time, general relativity has clocks that
run very slightly slow even when they move with the flow, and a flow slowed by a factor $1 - 2\Phi/c^2$. Part 2's
model keeps its clocks slowed only by their speed, and slows its flow by $\sqrt{1 - \Phi/c^2}$ instead. The two differ
by a small extra flow, $\tfrac32(\Phi/c^2)\,\mathbf u$. Where the flow runs straight down the pull of gravity, that
extra flow only resets the clocks by a different amount in different places, which changes no path. Each body's flow
in its own region nearly does run that way, so with the simulation's seam the shortcut costs almost nothing. Where a
body sits in the other body's flow, the flow sweeps past the body, across its pull, and the extra flow can no longer
be absorbed into the clocks.

The size bears this out. The extra flow goes as the cube of the flow's speed as a fraction of the speed of light, so
halving the flow's speed should cut the error by 8. With both masses a quarter as large, which halves the flow's
speed, the 1,040 m falls to 130 m. This is one order beyond what Part 2's model is built to, so it is not a failure
of that model.

### With the flow corrected

[The Flow Corrected](../part2/corrected-flow.md) puts in the correction that the shortcut leaves out, keeping clocks
slowed only by their speed, and so makes model 2.3. Here the correction is worked out for each body's flow over the
whole plane, and the same light is sent past with the seam in four places, the last two at the limit:

| Light along the line's direction, 0.2 $D$ from it | The simulation's seam | Seam closed round the left body | All of space the left body's flow | All of space the right body's flow |
| --- | --- | --- | --- | --- |
| **Two equal bodies** | | | | |
| Model 2.2 | 21 m | 1,047 m | 835 m | 1,047 m |
| General relativity written exactly in the flow's time | 2.4 m | 1.8 m | 1.8 m | 1.8 m |
| Model 2.3: clocks slowed only by their speed, the flow corrected | 2.4 m | 1.8 m | 1.8 m | 1.8 m |
| **The left body ten times the right** | | | | |
| Model 2.2 | 116 m | 28 km | 1.8 km | 28 km |
| General relativity written exactly in the flow's time | 5.5 m | 4.6 m | 11 m | 4.6 m |
| Model 2.3: clocks slowed only by their speed, the flow corrected | 5.5 m | 42 m | 11 m | 42 m |

*(Furthest from general relativity's path, over about 1.4 million km, at a step of 1 millisecond by the midpoint
rule. At 2 milliseconds the rows for model 2.2 change by less than 1% where they are large, and the 1,047 m is
1,043 m. The other rows are about four times larger at 2 milliseconds, so they are the step's own error. General
relativity written exactly in the flow's time, for instance, is 7 m out at 2 milliseconds with the seam closed. The
exception is the two figures of 42 m, which are 27 m at 2 milliseconds. They come from the grid that the correction
is kept on, as the note at the end of this page explains.)*

With the flow corrected, the seam can be put anywhere. Light follows general relativity's path as closely as general
relativity written exactly in the flow's time does, wherever the seam is, including the limit where one body has no
region at all. The correction is small. Round two equal bodies it is about 80 to 140 metres a second, where the flow
is between 2,200 and 2,500 kilometres a second. In a body's own region it points almost straight back along the
flow, to within 2° to 7°, and a correction along the flow only changes the flow's speed, which is what Part 2's
shortcut already does. Where a body sits in the other body's flow, it swings sideways, by up to 56°, and the shortcut
cannot make a sideways correction. So the simulation's seam is the best of the seams for Part 2's model, though not
the only one. It keeps each body in the flow that runs most nearly along that body's own pull.

*(The two figures of 42 m come from the grid on which the correction is kept, whose points are 0.02 $D$ apart. With
the step's own error taken out, light carried by the right body's flow all the way ends 3 cm from general
relativity's path in the exact form, and 47 m from it with the flow corrected. Close to the left body the right
body's correction is about 5,500 metres a second, and the grid has it wrong by 25. The correction is counted along
each flow line from the body, as the flow's own $S$ is. Counted from far away, it blows up along the line between the
bodies. The tail is in the simulation's exact flow for two bodies. The flow built from tables, which is used for
three or more bodies, does not have it, and neither does the viewer's own drawing of a seam, so the views on this
page that move the seam draw the tail themselves.)*

*The code: studies/seam_rules.py (placement), web/seams.html (the view that moves the seam, which follows each body's
paths itself), studies/seam_sweep.py (the values at which the seam closes, which the view gives),
studies/seam_smallest.py (the tail, and a body in the other body's flow), studies/seam_frames.py (clocks arriving from
one side), studies/seam_clocks.py (the clocks with the seam moved), studies/seam_unit_lapse.py (the flow corrected),
studies/streams_carrier.py (the 42 m and the grid), studies/seam_players.py (the players on this page).*

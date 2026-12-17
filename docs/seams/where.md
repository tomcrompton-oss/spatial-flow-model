# Where a Seam Can Be

!!! abstract "Key points"
    - The seam is any curve on which the two bodies' $S$ differ by a constant. The simulation picks one constant, and nothing in the flow requires it.
    - As the constant changes, the seam moves from a line behind one body, through a closed curve round it, to an open curve between the bodies, and on to the other body.
    - A closed seam has a tail, a second seam on the line behind the enclosed body.
    - Moving the seam a little changes paths by tens of metres in a million kilometres. Closing it round a body costs more, because of a shortcut in Part 2's model.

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

The simulation moves the seam between two solar masses 200,000 km apart, shifting the constant by up to 0.3 of $S$ at
the point where $g = 0$, which moves the seam 23,000 km towards one body or the other. Light crosses each, with space
curved:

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
kilometres, about 1 part in 10⁷. That is no more than the paths already differ from general relativity's with the seam
where the simulation puts it.

## How far can it be moved?

All the way. The constant can take any value between two limits, and the limits are the two bodies themselves. The
slider in the view below covers the whole range for two equal bodies. It sets the constant, as a percentage of its
range.

<iframe src="../../viewer/seams.html?player&equal" width="100%" height="600" loading="lazy" title="The seam moved from one body to the other, two equal bodies"></iframe>

*Two equal bodies. The flow (arrows) and its seam (dashed) for the value of the constant that the slider sets. At 0
the seam is a single line behind the left body. Up to 24 it is a closed curve round the left body with a tail behind
it. From 24 to 76 it is an open curve between the bodies, and at 50 it is the simulation's seam. Above 76 it closes
round the right body. The pink dot marks where the seam crosses the line between the bodies.*
[Open full screen](../../viewer/seams.html?equal){ target=_blank }

With unequal bodies the stages are the same, but they are no longer evenly placed. In the view below, a second slider
sets the right body's mass, from a tenth of the left body's up to the same. It starts at a tenth:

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

*An open seam, moved towards the left body. The left body's region is a wedge that opens away from the other body
and runs off to infinity.*

![The seam is now a closed, egg-shaped curve round the left body, longer behind the body than in front. A dashed line, the tail, runs from the back of the egg away to the left along the line through the bodies. Outside the egg all the flow runs to the right body, and above and below the tail it points away from the tail](../part2/images/seamflow3.svg)

*A closed seam. The left body keeps an egg-shaped region, about four times as long behind the body as in front.
Everywhere else the flow is the right body's.*

![The closed seam has shrunk until it is hidden under the left body. The dashed tail runs from the left body away to the left. Nearly all the flow runs to the right body](../part2/images/seamflow4.svg)

*A small closed seam. It is too small to see at this scale, and nearly all the flow is the right body's.*

**The seam closes at a definite value of the constant.** Measure the constant as a fraction of its whole range,
starting from the body the seam is moved towards: 0 is that body, and 1 is the other body.

| The bodies | The simulation's seam is at | The seam is closed below |
| --- | --- | --- |
| Two equal bodies | 0.50 | 0.24 |
| One ten times the other, the seam moved towards the heavy body | 0.81 | 0.43 |
| One ten times the other, the seam moved towards the light body | 0.19 | 0.061 |

**A closed seam can be any size.** Just below the value at which it closes, the region inside it is as large as you
like. As the constant goes to 0 the region shrinks to nothing, so there is no smallest region that a body must keep.
Close to the body the seam has a fixed shape, four times as far from the body behind it as in front, and its area
falls as the fourth power of the constant. Lengths below are in units of the distance $D$ between the bodies, and
areas in $D^2$.

| The bodies | The constant | In front of the body | Behind it | Area inside |
| --- | --- | --- | --- | --- |
| Two equal bodies | 0.15 | 0.055 | 0.74 | 0.14 |
| | 0.05 | 0.0062 | 0.032 | 5.6 × 10⁻⁴ |
| | 0.005 | 6.2 × 10⁻⁵ | 2.5 × 10⁻⁴ | 4.3 × 10⁻⁸ |
| Round the heavy body of a 10 to 1 pair | 0.2 | 0.049 | 0.40 | 0.059 |
| | 0.05 | 0.0031 | 0.014 | 1.2 × 10⁻⁴ |
| | 0.005 | 3.1 × 10⁻⁵ | 1.2 × 10⁻⁴ | 1.0 × 10⁻⁸ |
| Round the light body of a 10 to 1 pair | 0.05 | 0.028 | 1.7 | 0.22 |
| | 0.025 | 0.0074 | 0.068 | 1.5 × 10⁻³ |
| | 0.005 | 3.0 × 10⁻⁴ | 1.4 × 10⁻³ | 1.2 × 10⁻⁶ |

*(The seam is found from the exact flow, so these figures do not depend on a step. The values at which the seam
closes come from the flow at 100 and 1,000 times $D$ behind the body, carried on to infinity.)*

![Two panels of closed seams. On the left, two equal bodies, with closed seams of several sizes round the left body. On the right, one body ten times the other, with closed seams round the heavy body on the left and, in red, smaller closed seams round the light body on the right. In both panels the simulation's own seam is a thick dashed line between the bodies, and each closed seam has a dashed tail along the line through the bodies, behind its body](../part2/images/seamclosed.svg)

*Closed seams for two equal bodies (left) and for one body ten times the other (right), with the simulation's seam
for comparison. Each box is 3.2 times the distance between the bodies across.*

## The tail

A closed seam is not the whole seam. Outside it the flow is the other body's everywhere. That body's paths pass the
enclosed body on both sides and meet again on the line behind it. Where they meet, the flow's part across the line
changes sign. So the line from the back of the closed seam outwards is a second seam, which this section calls the
*tail*. The views above show the flow pointing away from it on both sides.

The tail meets every condition for a seam. The other body's $S$ is the same on both sides of it, by symmetry, so the
two times agree. The flow leaves it on both sides. And it reaches neither body. It needs the same crossing rule,
which the simulation applies there. [Crossing a Seam](crossing.md#crossing-the-tail) tests it.

## The limit

As the constant goes to 0, the closed seam shrinks onto its body and the tail reaches in to meet it. What is left
is a single seam, a half-line from the body away from the other body. So there are three kinds of seam for two
bodies: an open seam between them, a closed seam with a tail, and, in the limit, a tail alone.

That last seam is the one that [one body has for observers who all arrive from one
side](conditions.md#in-other-frames-of-reference): close to the enclosed body, the other body's observers are
exactly such observers.

In the limit all of space falls towards the other body, and the enclosed body has no region of its own. That breaks
the third of [the conditions for a seam](conditions.md).

The limiting flow has since been run ([Two Flows at Once](../rabbit-holes/waves-streams.md#light-carried-by-one-stream-alone)).
With general relativity written exactly in the flow's time, light follows general relativity's path to within a
metre or two whichever body all of space falls towards. So the third condition is not needed for the physics. In
Part 2's model the limit costs what a closed seam costs: light passing a body that sits in the other body's flow is
up to a kilometre out for equal bodies, and 28 km out when all of space falls towards the lighter body of a ten to
one pair.

## A body in the other body's flow

Something else changes when a seam is closed. Light that passes close to the enclosed body, outside the closed seam,
passes it in the other body's flow. These paths cross no seam at which the flow jumps, and yet they follow general
relativity less closely than before:

| Path, past both bodies | Seam closed round one of two equal bodies | The simulation's seam | Seam closed round the heavy body of a 10 to 1 pair | The simulation's seam |
| --- | --- | --- | --- | --- |
| light along the line's direction, 0.2 $D$ from it | 1,040 m | 24 m | 28 km | 125 m |
| light 0.5 $D$ from it | 300 m | 10 m | 7.4 km | 65 m |
| light 1 $D$ from it | 88 m | 6 m | 2.1 km | 34 m |

*(Each over about 1.4 million kilometres, with the constant at 0.15 for the equal bodies and 0.2 for the 10 to 1 pair. These figures change by less than 1% when the step is halved, apart from
the smallest, which are at the level of the step's own error. The step is 2 milliseconds for light, by the midpoint rule.)*

So moving the seam a little changes paths by tens of metres, but closing it round a body changes some paths by up
to a kilometre in 1.4 million, about 8 parts in 10⁷, and by more when the enclosed body is the heavier one. Round
the light body of a 10 to 1 pair the same paths stay within 60 m.

**The seam is not the cause.** General relativity's metric can be written exactly in the flow's time, for either
seam. In that form the same paths follow general relativity's own to within a few metres, and the little that is
left shrinks as the step does:

| Light 0.2 $D$ from the line, past two equal bodies | Seam closed round one body | The simulation's seam |
| --- | --- | --- |
| The model of Part 2 | 1,040 m | 24 m |
| General relativity written exactly in the flow's time | 7 m | 10 m |
| The model of Part 2, with both masses a quarter as large | 130 m | 4 m |

*(At half the step the first and third rows change by less than 1% with the closed seam, and the second row falls
to 2 m.)*

**The cause is a shortcut in Part 2's model.** Written exactly in the flow's time, general relativity has clocks
that run very slightly slow even when they move with the flow, and a flow slowed by a factor $1 - 2\Phi/c^2$.
Part 2's model keeps its clocks slowed only by their speed, and slows its flow by $\sqrt{1 - \Phi/c^2}$ instead.
The two differ by a small extra flow, $\tfrac32(\Phi/c^2)\,\mathbf u$. Where the flow runs straight down the pull of
gravity, that extra flow only resets the clocks by a different amount in different places, which changes no path.
Each body's flow in its own region nearly does run that way, so with the simulation's seam the shortcut costs almost
nothing. A body sitting in the other body's flow is different: there the flow sweeps past the body, across its pull,
and the extra flow can no longer be absorbed into the clocks.

The size bears this out. The extra flow is about the cube of the flow's speed as a fraction of the speed of light,
so halving the flow's speed should cut the error by 8. With the masses a quarter as large, which halves the flow's
speed, the error falls from 1,040 m to 130 m.

This is one order beyond what Part 2's model is built to, so it is not a failure of that model.

### With the flow corrected

[The Flow Corrected](../part2/corrected-flow.md) adds a correction to the flow that keeps clocks slowed only by
their speed, and so makes model 2.3. Every other test on this page uses model 2.2, which leaves the correction out.
The correction matters most wherever the flow does not run along the pull. General relativity written in the flow's time has clocks that run very slightly slow even
when they move with space. Shifting the time a little more, by an amount built up along each flow line out from its
body, puts that right, and the flow gains a small correction with it. Here the correction is worked out for each
body's flow over the whole plane, and the same light is sent past again.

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
rule. At 2 milliseconds the first row of each block changes by less than 1% where it is large. The other rows are
four times larger at 2 milliseconds, so they are the step's own error, except the two figures of 42 m. Those are
27 m at 2 milliseconds, so they are not the step's error. They come from the grid that the correction is kept on
for this page, which covers the whole plane 0.02 $D$ apart, as shown below.)*

- **With the flow corrected, the seam can be put anywhere.** Light follows general relativity's path as closely
  as general relativity written exactly in the flow's time does, wherever the seam is, including the limit where
  one body has no region at all. Its clocks are slowed only by their speed. The one case that is further out, 42 m
  for the ten to one pair, does not shrink with the step. It comes from the grid, not from where the seam is.
- **The 42 m comes from the grid.** A later study ran the same light at steps of 2 and 1 milliseconds, and took out
  the step's own error by extrapolating to no step. Carried by the right body's flow all the way, the light is then
  3 cm from general relativity's path with general relativity written exactly in the flow's time, but 47 m from it
  with the flow corrected. The two differ only in the correction, which is read from the grid. Close to the left
  body the right body's correction is about 5,500 metres a second, and the grid has it wrong by 25 metres a second.
  The left body's grid is out by only 0.2 metres a second there. When each body's own flow carries the light round
  it, the flow corrected comes within 1.8 m of general relativity's path.
- **The correction is small.** Round two equal bodies it is about 80 to 140 metres a second, where the flow is
  between 2,200 and 2,500 kilometres a second: 4 to 6 parts in 100,000.
- **In a body's own region it points almost straight back along the flow,** to within 2° to 7°. A correction along
  the flow only changes the flow's speed, which is what Part 2's shortcut already does. That is why Part 2's model
  works for light with the simulation's seam.
- **Where a body sits in the other body's flow it swings sideways,** by up to 56° behind the left body in the right
  body's flow. Part 2's shortcut cannot make a sideways correction, and that is where it fails.

One choice had to be made. The correction can be counted along each flow line from far away, where the falling
clocks start, or from the body, where they arrive. Counted from far away it blows up all along the line between the
bodies, because the flow lines that arrive there have first passed close to the other body. Counted from the body
it is smooth throughout that body's own region. The flow's own $S$ is counted from the body, and the correction
here is too.

### A fast mass

Light is a forgiving test of this correction, because for light it matters only at the order beyond the one Part 2
works to. For a mass it matters at Part 2's own order. [The Flow Corrected](../part2/corrected-flow.md#the-test)
runs a mass at 3,000 km/s past the two equal bodies with the simulation's seam. Part 2's model without the
correction ends 9.0 km from general relativity's path. With the correction the mass ends 94 m from it, which is the
step's own error, and 160 m if it crosses the seam, which is the step's error too.

So the simulation's seam is the best of the seams for Part 2's model, though not the only one. It keeps each body
in the flow that runs most nearly along that body's own pull.

## A seam for each particle?

If the seam can be put anywhere, could it be moved as a particle travels, so that the particle never crosses it?
For any one particle, yes. At every point there are two flows to choose from, one for each body. Each is smooth
everywhere except on its own tail, and the two tails are at opposite ends of the line through the bodies. So at
every point at least one of the two flows is smooth, and the seam can always be kept away from one particle.

It does not remove the crossing rule, for three reasons.

- **A particle that goes round the far body must change flow.** It can stay in the near body's flow almost
  everywhere, but that flow's tail lies behind the far body, and a path round the far body crosses it.
- **Changing flow is the crossing rule.** Sweeping the seam past a particle is the same event as the particle
  crossing a seam that stays still. The particle's time and momentum are reset by the same amounts either way.
- **Two particles would need a conversion.** If each particle carried its own seam, two particles in the same place
  could be in different flows, with different times. Comparing them, or sending light from one to the other, needs
  the crossing rule again.

It would also cost accuracy in Part 2's model, because keeping the seam away from a particle means using the far
body's flow close to the near body, which is the case measured above. No run has been made with a seam that moves
with a particle.

*(The tail is in the simulation's exact flow for two bodies. The flow built from tables, which is used for three or
more bodies, does not have it, and neither does the viewer's own drawing of a seam. The views on this page that move
the seam draw the tail themselves, on the line where the other body's paths meet.)*

*The code: studies/seam_unit_lapse.py (the flow corrected), studies/streams_carrier.py (the 42 m and the grid),
studies/seam_rules.py (placement), studies/seam_smallest.py (how far the seam can be moved, and a body in the other
body's flow), web/seams.html (the views that move the seam, which follow each body's paths themselves),
studies/seam_sweep.py (the values at which the seam closes, which those views give), studies/seam_players.py (the
placement player).*

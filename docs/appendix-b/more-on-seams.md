# More on Seams

[Seams](../part2/seams.md) says why two bodies' flows meet at a seam, where the seam is, and what happens to something
that crosses it. This page has the further tests behind that page: the seam put somewhere else, how far it can be
moved, an orbit that crosses it many times, crossing without the rule, the same rule on boundaries that are not
seams, and seams as other observers would draw them.

The last two use moving bodies, which the main text reaches in [Part 3](../part3/dynamic-models.md).

## Somewhere else?

In the simulation, one body's $S$ carries a constant, chosen so that the seam passes through the point where $g = 0$.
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

All the way. The constant can take any value between two limits, and the limits are the two bodies themselves. As
the constant moves from the middle towards one body, the seam passes through three stages. The four diagrams below
show them for two equal bodies, with the flow drawn everywhere.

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
like. As the constant goes to 0 the region shrinks to nothing, so there is no smallest region. Close to the body
the seam has a fixed shape, four times as far from the body behind it as in front, and its area falls as the fourth
power of the constant. Lengths below are in units of the distance $D$ between the bodies, and areas in $D^2$.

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

### The tail

A closed seam is not the whole seam. Outside it the flow is the other body's everywhere. That body's paths pass the
enclosed body on both sides and meet again on the line behind it. Where they meet, the flow's part across the line
changes sign. So the line from the back of the closed seam outwards is a second seam, which this page calls the
*tail*. The last two diagrams above show the flow pointing away from it on both sides.

The tail meets every condition for a seam. The other body's $S$ is the same on both sides of it, by symmetry, so the
two times agree. The flow leaves it on both sides. And it reaches neither body. It needs the same crossing rule,
which the simulation now applies there. Paths are sent across the tail of a closed seam round one of two equal
bodies (the constant at 0.15), with space curved, and compared with general relativity from the same start:

| Path | With the rule: furthest from general relativity's path | Without the rule | The same path with the simulation's seam, which has no tail |
| --- | --- | --- | --- |
| light straight across the tail | 11 m | 15 km | 4 m |
| light at 45° to it | 89 m | 3,600 km | 18 m |
| light at 10° to it | 3 m | 520 km | 2 m |
| a particle at 3,000 km/s straight across | 1.8 km | 66,000 km | 0.9 km |

*(Each over about a million kilometres, except the path at 10°, which is half that. The figures with the rule change
by less than a fifth when the step is halved. The step is 2 milliseconds for light, by the midpoint rule.)*

With the rule, a path that crosses the tail follows general relativity's path about as well as the same path does
when there is no tail to cross. Without the rule it kinks, as at any seam.

### A body in the other body's flow

Something else changes when a seam is closed. Light that passes close to the enclosed body, outside the closed seam,
passes it in the other body's flow. These paths cross no seam at which the flow jumps, and yet they follow general
relativity less closely than before:

| Path, past both bodies | Seam closed round one of two equal bodies | The simulation's seam | Seam closed round the heavy body of a 10 to 1 pair | The simulation's seam |
| --- | --- | --- | --- | --- |
| light along the line's direction, 0.2 $D$ from it | 1,040 m | 24 m | 28 km | 125 m |
| light 0.5 $D$ from it | 300 m | 10 m | 7.4 km | 65 m |
| light 1 $D$ from it | 88 m | 6 m | 2.1 km | 34 m |

*(Each over about 1.4 million kilometres, with the constant at 0.15 for the equal bodies and 0.2 for the 10 to 1 pair. These figures change by less than 1% when the step is halved, apart from
the smallest, which are at the level of the step's own error.)*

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

This is one order beyond what Part 2's model is built to, so it is not a failure of that model. The corrections of
model 3.3 in [One Potential](../part3/one-potential.md) are the ones that keep clocks slowed only by their speed for
any flow, and they should remove it. That has not been run with a closed seam.

### The limit

As the constant goes to 0, the closed seam shrinks onto its body and the tail reaches in to meet it. What is left
is a single seam, a half-line from the body away from the other body. This is the seam that
[one body has for observers who all arrive from one side](#in-other-frames-of-reference), further down this page:
close to the enclosed body, the other body's observers are exactly such observers.

In that limit all of space falls towards the other body, and the enclosed body has no region of its own. That breaks
the third of [the conditions for a seam](../part2/seams.md#what-makes-a-seam), so the limit itself is excluded,
though the seam can be taken as close to it as you like. Whether that third condition is really needed is not
settled here. No run has been made in the limiting flow.

*(The tail is in the simulation's exact flow for two bodies. The flow built from tables, which is used for three or
more bodies, does not have it, and neither does the viewer's drawing of a seam.)*

## Round and round

An orbit round both bodies crosses the seam twice a time round. Over 20,000 seconds it crosses 27 times. The seam
should take nothing from the orbit and give it nothing, so the orbit's energy should stay the same at every crossing:

<iframe src="../../viewer/index.html?player&state=zzVNNbxMxEP0rljnQSu7G9n7nBlKROHHosSrIyXoTg2MvtndDVOW_M3Y-KC2qoOJQ5RDv2PPmzZs393jCc0bwpOTW4_ntPXajiYdbnGWzeJ55KTZ-Zt1Chawftc6-emswwY8jd3cED072kH2PR6MCnucEOzlosbsZpOzwHDOK9zHmRx3SuwSCLsJaoo3tpL7Mln6KF5PyaqElngc3SoJ9cEKt1oDZC-0hEIRZSRMShvkVxXMDhAheWm3d6cOHXUTCnfBroAEMpOn8OSlxuJ6k2yUp0utEbrBRCfyGi7rpKmjZW606TI6oyqwA9g7gvNRyGVQkAsJB2pcf8Dr-75IsK2fH4cRmrbpOmk-xaISP-UcVoCHphEZOahHUpMLuVcpRC_gV0OAR4H_rsT_YEc5XFaW0zIu8yhjlBecFqSijTV4xmtVtydqCXOVt0xaMFTxr6oY1dVmQvK05hHiTcdrwnFdQcyGW32JdE30Y_TbYAIop0LvXdovSFQpbixa2U9AxyKc28qMJ0k1CQxJEeqvh7VnI1GYy9p99DBKpvpdOmqU8zvr5BbsGA6x2T9fsSfy3ZZPfR6Hf-QHInKfo13b7IXF9EHh_6OwU-qvdlIfSr8iHcSzowl-i2ZEcWq5jWXQxCBc8UgYx-rm6fMnunrBxJPMc9j_ZmIGPM0pbRmkBx6quCU8xxnlTVpzBFTiZ1VnJaFHmtGxqxsuWsKzhbdWUBWurnOYtrx87-eboQXQY3FsPmkzKWbOJY3iBhx_M-6l9oboAsSYYGyUYzCNdHMl-_xM" width="100%" height="560" loading="lazy" title="An orbit round both bodies, crossing the seam, and its energy"></iframe>

*On the left, an orbit round both bodies: the model, space curved (blue), and general relativity (dashed). On the
right, the orbit's energy, its change from the start in parts in a million, which builds up as the orbit goes round.
The energy wanders by a few parts in 10⁷ as the orbit goes round, and drifts by 16 parts in a million over the run,
from the arithmetic's steps.* [Open full screen](../../viewer/index.html?state=zzVNNbxMxEP0rljnQSu7G9n7nBlKROHHosSrIyXoTg2MvtndDVOW_M3Y-KC2qoOJQ5RDv2PPmzZs393jCc0bwpOTW4_ntPXajiYdbnGWzeJ55KTZ-Zt1Chawftc6-emswwY8jd3cED072kH2PR6MCnucEOzlosbsZpOzwHDOK9zHmRx3SuwSCLsJaoo3tpL7Mln6KF5PyaqElngc3SoJ9cEKt1oDZC-0hEIRZSRMShvkVxXMDhAheWm3d6cOHXUTCnfBroAEMpOn8OSlxuJ6k2yUp0utEbrBRCfyGi7rpKmjZW606TI6oyqwA9g7gvNRyGVQkAsJB2pcf8Dr-75IsK2fH4cRmrbpOmk-xaISP-UcVoCHphEZOahHUpMLuVcpRC_gV0OAR4H_rsT_YEc5XFaW0zIu8yhjlBecFqSijTV4xmtVtydqCXOVt0xaMFTxr6oY1dVmQvK05hHiTcdrwnFdQcyGW32JdE30Y_TbYAIop0LvXdovSFQpbixa2U9AxyKc28qMJ0k1CQxJEeqvh7VnI1GYy9p99DBKpvpdOmqU8zvr5BbsGA6x2T9fsSfy3ZZPfR6Hf-QHInKfo13b7IXF9EHh_6OwU-qvdlIfSr8iHcSzowl-i2ZEcWq5jWXQxCBc8UgYx-rm6fMnunrBxJPMc9j_ZmIGPM0pbRmkBx6quCU8xxnlTVpzBFTiZ1VnJaFHmtGxqxsuWsKzhbdWUBWurnOYtrx87-eboQXQY3FsPmkzKWbOJY3iBhx_M-6l9oboAsSYYGyUYzCNdHMl-_xM){ target=_blank }

Some of its wiggles fall at crossings, so the steps were measured one by one:

| Steps taken | How many | Change in energy per step, on average |
| --- | --- | --- |
| across the seam (the crossing step itself) | 27 | at most 2.6 parts in 10¹⁰ |
| within 1,000 km of the seam | 179 | 4.8 parts in 10¹⁰ |
| 1,000–5,000 km from it | 789 | 4.2 parts in 10¹⁰ |
| 5,000–20,000 km | 3,050 | 4.4 parts in 10¹⁰ |
| 20,000–50,000 km | 6,430 | 4.9 parts in 10¹⁰ |
| further away, nearer the bodies | 86,475 | 5.1 parts in 10¹⁰ |

The energy changes no more at the seam, or near it, than anywhere else in the orbit.

## Without the rule

What if nothing changed at the seam: the crosser simply kept its velocity through space, $\mathbf w$, and found itself
in the other side's flow? Then its velocity $\mathbf v = \mathbf u + \mathbf w$ would jump by the jump in the flow,
which between two bodies is up to twice the flow's speed. The path would kink.

<iframe src="../../viewer/index.html?player&state=z7Vffb5swEP5XLO9lkyiFJEDI2x72MKnSpr1NVTQ5cCRejI1sQxZl-d93JjStlFWrkqYlWhUpmON-fvYdHxva0Eno0YbDytDJ7YbqWrrFLfX9a7e-NsBKc73idqFq6xe1EP5PoyT16KFsOvVopaFADxtaS27pZLj1qAZTC9sKGamYtjwTQJglQy8IArIsSQWaGMiUzMn7OUjQTBANglnecLv-4GemcdYNN3wmgE6srsGjxmrG5wuMUjBhUGCZRGvrVDGbvZROJKbo0UwJpe9ujF07TzRnZgE5xTRB5mZvpPSM208N6HULUKvdVlAphw99lzD8jRCGzoHXueVyjn6n6M-AgMxylwniiXY_fqG6u65bpOZa1dVdOgue5yC_uKjOv7N_AlZ2ASTTyrioRNcCegnVgCXjPMbajRL8lZCSqsXHIw6yUpVYe12SJVS2l5Dl8ShL2ItBFgaHmHlEAtOEkZnK129teTxyl9Gk4YwV_TpxF9eybBDC2QDc7t7SuL4aJuE4HYaDgR-FcRqPx5EXJ0EUJWE09NMkDZLUu0qjcZAORuPIj4fDQTBKvTBIw1ESJHHqjyNUDwYYdMaypQsscyzdAV0pi4hx7PRCqBVpHxG7Um5TOFaM8PESPksLumECjVBSKIG6eyDbOsE5POF1jx3MiwI0yAy6I3QGduJRoebf9-dnoVZfmV3cAGaVd1t_FgLTHao3BvOE4dgHrC6NwvQBs8vkMP9jZz4PiekDcpfNYvrRtS9DY3bPz0w_MHg-IfdEgvwmz72Bx7h8ZA45V87TAffZ0CVvEboXow57GsF6pHMR-1MJGp67upTOS5e1AWsxijmg5ltH3k6o4V9N1Ndijh-sf6vohDfc69V3zNa9WKHTLQ4shtOsQVGAHwNsDbpVnOOfG3YZE0zv1nbFje3E-NmxW2FqVtWtDd65mXXDJZj9w7tlvbtwiXNYfNRarcxDybcuwe12-wc" width="100%" height="560" loading="lazy" title="Crossing the seam without the rule"></iframe>

*On the left, two particles crossing the seam: with the crossing rule (blue, green), without it (pink, amber), and
general relativity (grey, dashed). Without the rule, each kinks at the seam and leaves general relativity's path. On
the right, how far each particle is from general relativity's path as time goes on, in the same colours and on a log
scale. With the rule, each stays within 24 km of it. Without the rule, each jumps away at the seam, and ends
tens of thousands of kilometres from it.* [Open full screen](../../viewer/index.html?state=z7Vffb5swEP5XLO9lkyiFJEDI2x72MKnSpr1NVTQ5cCRejI1sQxZl-d93JjStlFWrkqYlWhUpmON-fvYdHxva0Eno0YbDytDJ7YbqWrrFLfX9a7e-NsBKc73idqFq6xe1EP5PoyT16KFsOvVopaFADxtaS27pZLj1qAZTC9sKGamYtjwTQJglQy8IArIsSQWaGMiUzMn7OUjQTBANglnecLv-4GemcdYNN3wmgE6srsGjxmrG5wuMUjBhUGCZRGvrVDGbvZROJKbo0UwJpe9ujF07TzRnZgE5xTRB5mZvpPSM208N6HULUKvdVlAphw99lzD8jRCGzoHXueVyjn6n6M-AgMxylwniiXY_fqG6u65bpOZa1dVdOgue5yC_uKjOv7N_AlZ2ASTTyrioRNcCegnVgCXjPMbajRL8lZCSqsXHIw6yUpVYe12SJVS2l5Dl8ShL2ItBFgaHmHlEAtOEkZnK129teTxyl9Gk4YwV_TpxF9eybBDC2QDc7t7SuL4aJuE4HYaDgR-FcRqPx5EXJ0EUJWE09NMkDZLUu0qjcZAORuPIj4fDQTBKvTBIw1ESJHHqjyNUDwYYdMaypQsscyzdAV0pi4hx7PRCqBVpHxG7Um5TOFaM8PESPksLumECjVBSKIG6eyDbOsE5POF1jx3MiwI0yAy6I3QGduJRoebf9-dnoVZfmV3cAGaVd1t_FgLTHao3BvOE4dgHrC6NwvQBs8vkMP9jZz4PiekDcpfNYvrRtS9DY3bPz0w_MHg-IfdEgvwmz72Bx7h8ZA45V87TAffZ0CVvEboXow57GsF6pHMR-1MJGp67upTOS5e1AWsxijmg5ltH3k6o4V9N1Ndijh-sf6vohDfc69V3zNa9WKHTLQ4shtOsQVGAHwNsDbpVnOOfG3YZE0zv1nbFje3E-NmxW2FqVtWtDd65mXXDJZj9w7tlvbtwiXNYfNRarcxDybcuwe12-wc){ target=_blank }

| Path | With the rule: furthest from general relativity | Without: furthest | Without: its kink at the seam |
| --- | --- | --- | --- |
| light across the middle | 32 m | 15 km | 2.5 × 10⁻⁵ rad |
| light at 45° to the seam | 81 m | 5,300 km | 9.4 × 10⁻³ rad |
| light close to a body | 15 m | 617 km | 1.0 × 10⁻³ rad |
| a particle at 3,000 km/s | 19 km | 35,500 km | 0.31 rad |
| a particle at 10,000 km/s, close to a body | 24 km | 88,000 km | 0.04 rad |

Light kinks a little, because the flow is a small part of its speed; a particle moving at about the flow's own speed is
turned through 18°. And at the hollow sphere's walls, where space meets itself head on, something carried by its space
couldn't cross at all.

## The rule away from seams

The crossing rule isn't special to seams. It is what happens to a particle's momentum when the clock it is timed by changes, and
it works on any boundary between two ways of setting clocks. To test this, the simulation joins two: the model's flow
round one body inside a boundary, and general relativity's own coordinates outside it. With the body at rest, light
crossing either way matches general relativity all the way, if the rule uses the direction of the jump:

| Boundary, the body at rest | The rule, across the jump | The rule, across the boundary |
| --- | --- | --- |
| a circle round the body (the two times agree, up to a constant) | 8–26 m | the same |
| a straight line beside it (they don't) | 4 m | 2,500 km, kinks of 4.6 × 10⁻³ rad |

With the body at rest, nothing depends on time, so even a boundary where the times disagree works. With the body
moving, it doesn't. Here a body moves at a tenth of the speed of light, its flow carried with it; inside, the model's
time, and outside, general relativity's; light passes it, crossing a boundary that moves with the body:

<iframe src="../../viewer/index.html?player&run=../runs/seams/moving.full.json" width="100%" height="560" loading="lazy" title="Light past a moving body, crossing a boundary between two times"></iframe>

*Light passing a body moving up the page at 0.1 c (black): general relativity (dashed), crossing a boundary where the two
times agree (green), and crossing a circle where they don't (pink). Each boundary is drawn dotted where it is as the
light passes.*
[Open full screen](../../viewer/index.html?run=../runs/seams/moving.full.json){ target=_blank }

| Boundary, the body moving at 0.1 c | Light, furthest from general relativity | Its kink at the boundary |
| --- | --- | --- |
| where the two times agree | 0.7–2 km | 4 × 10⁻⁸ rad |
| a circle round the body | 58,000–67,000 km | 0.1 rad |
| a circle fixed in space | 77,000 km | 0.05–0.09 rad |

Where the times disagree, the light carries the wrong moment across, and meets the body where it isn't. Where they
agree, the light follows general relativity to a few millionths of its path. An earlier model ran into this at its
own seams, with light past a moving Jupiter off by seconds of arc ([One Time or Many](one-time-or-many.md)). (The kilometre or so left is tens of
thousands of times smaller than the failures; it may be the next order, and wasn't chased.)

## In other frames of reference

Is the seam always in the same place? It depends on what moves.

**The bodies and their space moving together.** This is how [Part 3](../part3/dynamic-models.md) moves bodies: each
carries its flow with it. Seen from a frame in which the pair moves at a steady velocity, the whole flow is the flow at
rest plus that velocity. Nothing changes but the frame, and the seam moves with the bodies, unchanged.

**The bodies moving through space that is at rest far away.** Now, in the bodies' frame, space streams past. The
observers whose paths the flow follows, falling from rest far away, now arrive from one direction rather than from
every direction. That is a different family of observers, a different way of setting clocks in the same spacetime, and
its seams are elsewhere. Even a single body has one.

![Left: one body with observers falling straight in from every direction, along straight lines; there is no seam. Right: one body with observers arriving from rest far away on the left, on parabolas that come round the body; blue ones come round above it and red ones below, and they meet on a dashed half-line running from the body directly away from where they came from: their seam](../part2/images/seamframes.svg)

*Left, observers falling straight in to one body: no seam. Right, observers arriving from rest far away on one side: they come round the body above and below, and meet on a seam behind it.*

For one body, observers arriving from rest far away along one direction travel on parabolas round it. With
$\hat{\mathbf n}$ pointing the way they come from, their $S$ is $2\sqrt{GM(r + \hat{\mathbf n}\cdot\mathbf x)}$, against the model's $2\sqrt{2GMr}$; both give space the escape speed
everywhere, and both have no swirl. But for these observers, every point behind the body is passed by one that came
round above it and one that came round below, and the time switches from one to the other on the half-line behind the
body. Across it, the flow's sideways part reverses: a seam, round a single body.

<iframe src="../../viewer/index.html?player&run=../runs/seams/observers.full.json" width="100%" height="520" loading="lazy" title="Observers arriving from one side, round one body"></iframe>

*Observers arriving from rest far away on the left, on parabolas round one solar mass: coming round above it (blue) and
below it (orange). They cross on the half-line behind the body (pink, dashed), where the time switches from one family
to the other.*
[Open full screen](../../viewer/index.html?run=../runs/seams/observers.full.json){ target=_blank }

So a seam belongs to the observers chosen to set the clocks, not to the bodies. The model's single body has none only
because its observers fall straight in from every direction. (For two bodies with space streaming past, the observers'
paths cross many times, and the seams are too tangled for the simulation to map cleanly. All that can be said is that
they aren't the seam of the bodies at rest.)

*The code: studies/seam_rules.py (placement, and the rule away from seams), studies/seam_smallest.py (how far the
seam can be moved, the tail, and a body in the other body's flow), studies/seam_energy.py (the orbit's
energy), studies/seam_crossing.py (with and without the rule), studies/seam_moving.py (a moving body),
studies/seam_frames.py (other observers), studies/seam_players.py (the players on this page).*

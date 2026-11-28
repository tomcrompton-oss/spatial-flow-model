# More on Seams

[Seams](../part2/seams.md) says why two bodies' flows meet at a seam, where the seam is, and what happens to something
that crosses it. This page has the further tests behind that page: the seam put somewhere else, an orbit that crosses
it many times, crossing without the rule, the same rule on boundaries that are not seams, and seams as other
observers would draw them.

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

*The code: studies/seam_rules.py (placement, and the rule away from seams), studies/seam_energy.py (the orbit's
energy), studies/seam_crossing.py (with and without the rule), studies/seam_moving.py (a moving body),
studies/seam_frames.py (other observers), studies/seam_players.py (the players on this page).*

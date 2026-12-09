# Crossing a Seam

!!! abstract "Key points"
    - Something crossing a seam keeps its energy, and the part of its momentum at right angles to the flow's jump.
    - To first order that keeps its velocity as a distant observer sees it, so its path goes straight on.
    - Light that crosses a seam follows general relativity's path to a few parts in 10⁸, as closely as light that never crosses.
    - The tail of a closed seam needs the same rule, and with it paths cross the tail just as well.
    - Without the rule, paths kink at the seam.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Energy and Momentum](../explanatory-notes/energy-and-momentum.md): the quantities that are kept, and why.

## The rule

Something crossing the seam changes reference frame, as at the hollow sphere's boundaries. The seam is at rest and
doesn't change with time, so the crosser's energy should be the same on both sides. Between two bodies of the same
kind the flow's jump is straight across the seam, and nothing changes along the seam, so the crosser's momentum
along the seam should be the same on both sides too. The simulation keeps both, and that fixes its momentum across
the seam.

![Two panels, each a dashed seam with region 0 on the left and region 1 on the right; faint arrows show the flow running away from the seam on both sides, at the same speed and with the same part along it. A path crosses the seam. Left, with the rule: the path goes straight on; before the seam, its velocity v (red) is the flow u (blue) plus its velocity through space w (green); after it, v is the same, and w has changed by the jump in the flow. Right, without the rule: w is kept, so v jumps by the jump in the flow, and the path kinks away from general relativity's path (dashed)](../part2/images/seamrule.svg)

*A path crossing a seam. Left, with the rule, its velocity v is kept and the path goes straight on. Right, without the rule, its velocity through space w is kept, and the path kinks.*

To the first order, this keeps the crosser's velocity $\mathbf v$ as a distant observer sees it, in two steps.

1. **Its speed.** The crosser's energy is its kinetic energy plus its potential energy, $\tfrac12|\mathbf v|^2 - \tfrac12|\mathbf u|^2$, since the potential is $-\tfrac12|\mathbf u|^2$. The flow's speed is the same on both sides of the seam, so keeping the energy keeps the size of $\mathbf v$.
2. **Its direction.** The flow's part along the seam is the same on both sides too, so keeping the momentum along the seam keeps the part of $\mathbf v$ along it.

With its size and its part along the seam both kept, $\mathbf v$ is unchanged, and the path goes straight on. What changes is the crosser's velocity
*through space*, $\mathbf w = \mathbf v - \mathbf u$: it changes by the jump in the flow, because the space it is in
has changed. That is the hollow sphere's rule: keep the velocity relative to the boundary.

Its clock carries on too. The flow's time on each side is $T = t + S/c^2$, with that side's $S$, and on the seam the
two are equal, so the crosser carries the same moment across.

**The rule in general.** What the simulation keeps is the energy, and the part of the momentum at right angles to
the flow's jump. Between two bodies of the same kind the jump is across the seam, so this is the momentum along the
seam, as above. The general wording matters in two places. On a boundary that is not a seam the jump is not across
the boundary ([What Makes a Seam](conditions.md#the-rule-away-from-seams)). And between a white body and a black
one the jump is along the seam, so it is the momentum across the seam that is kept
([A White Body Beside a Black Body](white-and-black.md)).

## Paths crossing

Two solar masses 200,000 km apart, at rest, so that the flow at the seam is 0.8% of the speed of light and any kink at
the seam would be large. Light crosses at several places and angles, and particles at 3,000 km per second, each
against general relativity from the same start:

<iframe src="../../viewer/index.html?player&run=../runs/seams/crossing.full.json" width="100%" height="560" loading="lazy" title="Light crossing the seam"></iframe>

*Light crossing the seam: the model, space curved (solid), and general relativity (dashed), over the flow and its seam,
across the middle (blue), at 45° to the seam (orange), close to a body (green) and well clear of both (purple). The
model's paths lie on general relativity's. (The particles are in the player under [Without the rule](#without-the-rule).)*
[Open full screen](../../viewer/index.html?run=../runs/seams/crossing.full.json){ target=_blank }

| Path | Furthest from general relativity's path | Its turn at the seam |
| --- | --- | --- |
| light across the middle, 30,000 km off the line | 32 m | 9 × 10⁻⁸ rad |
| light across, 100,000 km off | 9 m | 1.2 × 10⁻⁷ rad |
| light across, 300,000 km off | 3 m | 3 × 10⁻⁸ rad |
| light at 45° to the seam | 81 m | 9 × 10⁻⁸ rad |
| light crossing close to a body | 15 m | 1.3 × 10⁻⁷ rad |
| light along the seam, 1,000 km beside it (never crossing) | 34 m | |
| a particle at 3,000 km/s, across | 19 km | 5.5 × 10⁻⁵ rad |
| a particle at 3,000 km/s, never crossing | 8.7 km | |

For light, a path that crosses the seam follows general relativity as closely as one that never does, to a few parts in
10⁸, and its turn at the seam is no bigger than an ordinary step's. For the particles, the kilometres are not the seam's: a mass moving between two bodies needs one further small
correction to the flow, which is left out here. [The Flow Corrected](../part2/corrected-flow.md) puts it in, and the particle that never crosses then ends 94 m from general relativity's path, which is the step's own error. The one that crosses
is within a few times the one that doesn't. (The particles' two figures are at a step of 0.2 seconds. At a quarter of that step they settle at 21 km and 9.0 km.)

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

## Crossing the tail

A [closed seam](where.md#the-tail) has a tail behind its body, where the other body's flow meets itself. Paths are
sent across the tail of a closed seam round one of two equal bodies (the constant at 0.15 of its range), with space
curved, and compared with general relativity from the same start:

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

Light kinks a little, because the flow is a small part of its speed. A particle moving at about the flow's own speed is
turned through 18°. And at the hollow sphere's walls, where space meets itself head on, something carried by its space
couldn't cross at all.

*The code: studies/seam_crossing.py (paths crossing, with and without the rule), studies/seam_energy.py (the orbit's
energy), studies/seam_smallest.py (the tail), studies/seam_players.py (the players on this page).*

# Crossing a Seam

!!! abstract "Key points"
    - Something crossing a seam keeps its energy, and the part of its momentum at right angles to the flow's jump. To first order that keeps its velocity, so its path goes straight on.
    - A clock carried across a seam runs on smoothly. Only the falling clocks that it is compared with change.
    - Light that crosses a seam follows general relativity's path to a few parts in 10⁸, as closely as light that never crosses. Without the rule, paths kink.
    - The rule is what a change of clocks does to anything moving. It works on any boundary between two ways of setting clocks, as long as it uses the direction in which the two times differ.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Energy and Momentum](../explanatory-notes/energy-and-momentum.md): the quantities that are kept, and why.
    - [Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md): how one event can carry different time labels.

## The rule

Something crossing the seam changes reference frame, as at the hollow sphere's boundaries. The seam is at rest and
doesn't change with time, so the crosser's energy should be the same on both sides. Between two bodies of the same
kind the flow's jump is straight across the seam, and nothing changes along the seam, so its momentum along the seam
should be the same too. The simulation keeps both, and that fixes its momentum across the seam.

![Two panels, each a dashed seam with region 0 on the left and region 1 on the right; faint arrows show the flow running away from the seam on both sides, at the same speed and with the same part along it. A path crosses the seam. Left, with the rule: the path goes straight on; before the seam, its velocity v (red) is the flow u (blue) plus its velocity through space w (green); after it, v is the same, and w has changed by the jump in the flow. Right, without the rule: w is kept, so v jumps by the jump in the flow, and the path kinks away from general relativity's path (dashed)](../part2/images/seamrule.svg)

*A path crossing a seam. Left, with the rule, its velocity v is kept and the path goes straight on. Right, without the rule, its velocity through space w is kept, and the path kinks.*

To the first order, this keeps the crosser's velocity $\mathbf v$ as a distant observer sees it, in two steps.

1. **Its speed.** The crosser's energy is its kinetic energy plus its potential energy, $\tfrac12|\mathbf v|^2 - \tfrac12|\mathbf u|^2$, since the potential is $-\tfrac12|\mathbf u|^2$. The flow's speed is the same on both sides of the seam, so keeping the energy keeps the size of $\mathbf v$.
2. **Its direction.** The flow's part along the seam is the same on both sides too, so keeping the momentum along the seam keeps the part of $\mathbf v$ along it.

So $\mathbf v$ is unchanged, and the path goes straight on. What changes is the crosser's velocity *through space*,
$\mathbf w = \mathbf v - \mathbf u$, by the jump in the flow, because the space it is in has changed. That is the
hollow sphere's rule: keep the velocity relative to the boundary. Its clock carries on too. The flow's time on each
side is $T = t + S/c^2$, with that side's $S$, and on the seam the two are equal, so the crosser carries the same
moment across.

## A clock crossing the seam

The player below shows what crossing does to a clock. The bodies are two planets as dense as neutron stars, so that
the clocks differ enough to see. Each has 1.4 times the Sun's mass and a radius of 12 km, and they are 184 km apart.
Half way between them the space flows at 0.3 c, away from the seam on both sides. Each path is coloured by its clock's
rate against the global time, from red for the slowest to green for a clock that keeps the global time. The dial on
the top edge shows the global time, which is kept by clocks falling with the space, and the bars under the plot show
how much time each clock has kept.

<iframe src="../../viewer/index.html?player&run=../runs/seamClocks/seamClocks_bars.full.json" width="100%" height="640" loading="lazy" title="Five clocks beside the seam between two planets, and the global time clock"></iframe>

*The pink clock is thrown from the left planet towards the right one. Two clocks are held still either side of the
seam, and two fall with the space either side of it, rising from below the plot towards the planets. The arrow v at
each clock is its velocity, and the arrow w is its velocity through the space. The same clocks with marked bars are
[here](../../viewer/index.html?run=../runs/seamClocks/seamClocks_marks.full.json){ target=_blank }.*
[Open full screen](../../viewer/index.html?run=../runs/seamClocks/seamClocks_bars.full.json){ target=_blank }

The pink clock is thrown from the left planet straight at the right one, at the escape speed. As it climbs through
the left planet's falling space, its rate rises from 0.46 of the global time's rate to 0.835. At the seam its rate
jumps to 1, and its arrow w vanishes. From there it falls with the right planet's space, and keeps the global time
exactly.

Nothing happens to the clock at the seam, and its own time runs on smoothly. What changes is the global time that it
is compared with, which on each side is the time of that side's falling clocks. At the seam the two sides' falling
clocks pass each other at 0.55 c, which is 0.3 c added to 0.3 c in the way that relativity adds speeds. Just before
the seam the thrown clock moves through the left planet's space at that same 0.55 c, so it is moving just as the right
planet's falling clocks are. Against the left planet's falling clocks it runs slow, and against the right planet's it
keeps time. Its energy and its momentum along the seam are kept, and only its momentum across the seam changes.

The clocks that stay on one side do not notice the seam. The two held still beside it run at 0.956 of the global
time's rate, and the two falling with the space keep the global time.
[Where a Seam Can Be](where.md#the-same-clocks-with-the-seam-moved) moves the seam away from the thrown clock, which
then crosses no seam and keeps the same time.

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

For light, a path that crosses the seam follows general relativity as closely as one that never does, to a few parts
in 10⁸, and its turn at the seam is no bigger than an ordinary step's. The particles' kilometres are not the seam's.
A mass moving between two bodies needs one further small correction to the flow, which is left out here.
[The Flow Corrected](../part2/corrected-flow.md) puts it in, and the particle that never crosses then ends 94 m from
general relativity's path, which is the step's own error. The one that crosses is within a few times the one that
doesn't. (The particles' two figures are at a step of 0.2 seconds. At a quarter of that step they settle at 21 km and
9.0 km.)

## Round and round

An orbit round both bodies crosses the seam twice a time round, 27 times in 20,000 seconds. The seam should take
nothing from the orbit and give it nothing, so the orbit's energy should stay the same at every crossing:

<iframe src="../../viewer/index.html?player&state=zzVNNbxMxEP0rljnQSu7G9n7nBlKROHHosSrIyXoTg2MvtndDVOW_M3Y-KC2qoOJQ5RDv2PPmzZs393jCc0bwpOTW4_ntPXajiYdbnGWzeJ55KTZ-Zt1Chawftc6-emswwY8jd3cED072kH2PR6MCnucEOzlosbsZpOzwHDOK9zHmRx3SuwSCLsJaoo3tpL7Mln6KF5PyaqElngc3SoJ9cEKt1oDZC-0hEIRZSRMShvkVxXMDhAheWm3d6cOHXUTCnfBroAEMpOn8OSlxuJ6k2yUp0utEbrBRCfyGi7rpKmjZW606TI6oyqwA9g7gvNRyGVQkAsJB2pcf8Dr-75IsK2fH4cRmrbpOmk-xaISP-UcVoCHphEZOahHUpMLuVcpRC_gV0OAR4H_rsT_YEc5XFaW0zIu8yhjlBecFqSijTV4xmtVtydqCXOVt0xaMFTxr6oY1dVmQvK05hHiTcdrwnFdQcyGW32JdE30Y_TbYAIop0LvXdovSFQpbixa2U9AxyKc28qMJ0k1CQxJEeqvh7VnI1GYy9p99DBKpvpdOmqU8zvr5BbsGA6x2T9fsSfy3ZZPfR6Hf-QHInKfo13b7IXF9EHh_6OwU-qvdlIfSr8iHcSzowl-i2ZEcWq5jWXQxCBc8UgYx-rm6fMnunrBxJPMc9j_ZmIGPM0pbRmkBx6quCU8xxnlTVpzBFTiZ1VnJaFHmtGxqxsuWsKzhbdWUBWurnOYtrx87-eboQXQY3FsPmkzKWbOJY3iBhx_M-6l9oboAsSYYGyUYzCNdHMl-_xM" width="100%" height="560" loading="lazy" title="An orbit round both bodies, crossing the seam, and its energy"></iframe>

*On the left, an orbit round both bodies: the model, space curved (blue), and general relativity (dashed). On the
right, the orbit's energy, its change from the start in parts in a million. The energy wanders by a few parts in 10⁷
as the orbit goes round, and drifts by 16 parts in a million over the run, from the arithmetic's steps.* [Open full screen](../../viewer/index.html?state=zzVNNbxMxEP0rljnQSu7G9n7nBlKROHHosSrIyXoTg2MvtndDVOW_M3Y-KC2qoOJQ5RDv2PPmzZs393jCc0bwpOTW4_ntPXajiYdbnGWzeJ55KTZ-Zt1Chawftc6-emswwY8jd3cED072kH2PR6MCnucEOzlosbsZpOzwHDOK9zHmRx3SuwSCLsJaoo3tpL7Mln6KF5PyaqElngc3SoJ9cEKt1oDZC-0hEIRZSRMShvkVxXMDhAheWm3d6cOHXUTCnfBroAEMpOn8OSlxuJ6k2yUp0utEbrBRCfyGi7rpKmjZW606TI6oyqwA9g7gvNRyGVQkAsJB2pcf8Dr-75IsK2fH4cRmrbpOmk-xaISP-UcVoCHphEZOahHUpMLuVcpRC_gV0OAR4H_rsT_YEc5XFaW0zIu8yhjlBecFqSijTV4xmtVtydqCXOVt0xaMFTxr6oY1dVmQvK05hHiTcdrwnFdQcyGW32JdE30Y_TbYAIop0LvXdovSFQpbixa2U9AxyKc28qMJ0k1CQxJEeqvh7VnI1GYy9p99DBKpvpdOmqU8zvr5BbsGA6x2T9fsSfy3ZZPfR6Hf-QHInKfo13b7IXF9EHh_6OwU-qvdlIfSr8iHcSzowl-i2ZEcWq5jWXQxCBc8UgYx-rm6fMnunrBxJPMc9j_ZmIGPM0pbRmkBx6quCU8xxnlTVpzBFTiZ1VnJaFHmtGxqxsuWsKzhbdWUBWurnOYtrx87-eboQXQY3FsPmkzKWbOJY3iBhx_M-6l9oboAsSYYGyUYzCNdHMl-_xM){ target=_blank }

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

What if nothing changed at the seam, and the crosser simply kept its velocity through space, $\mathbf w$? Then its
velocity $\mathbf v = \mathbf u + \mathbf w$ would jump by the jump in the flow, which between two bodies is up to
twice the flow's speed. The path would kink.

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

## The rule in general

The rule is not special to seams. Each region keeps a time of its own, $T = t + \tau$, where $t$ is general
relativity's time and $\tau$ is how far the region's clocks are set ahead of it. For a black body at rest $\tau$ is
$S/c^2$, and for a white body it is $-S/c^2$. Something crossing a seam keeps its place, its moment in general
relativity's time, and its energy and momentum as general relativity describes them. Only the way they are written
changes, from one region's time to the other's. In the new region's time its moment moves by the jump in the clocks,
$\Delta\tau$. Its momentum changes by its energy times the slope of that jump, and its energy changes by its energy
times the rate at which the jump changes with time:

$$
T_\text{after} = T_\text{before} + \Delta\tau, \qquad
\mathbf p_\text{after} = \mathbf p_\text{before} + E\,\nabla\Delta\tau, \qquad
E_\text{after} = E_\text{before}\Big(1 - \frac{\partial\,\Delta\tau}{\partial t}\Big)
$$

??? derivation "The crossing, from a change of clocks"
    A region's own time is $T = t + \tau$ at each place, where $t$ is general relativity's time. A moving thing's
    energy and momentum are the parts of one object, which is written differently in each time. Let $E$ and
    $\mathbf p$ be its energy and momentum in the region's time, and $E_t$ and $\mathbf p_t$ in general relativity's.
    Changing from $T$ to $t$ at the same place and moment gives

    $$
    E_t = E\,\Big(1 + \frac{\partial \tau}{\partial t}\Big), \qquad \mathbf p_t = \mathbf p - E\,\nabla\tau
    $$

    Crossing the seam keeps the place, $t$, $E_t$ and $\mathbf p_t$. Writing them in the region before and in the
    region after, and keeping the first order beyond Newton, gives

    $$
    T_\text{after} - T_\text{before} = \Delta\tau, \qquad
    \mathbf p_\text{after} - \mathbf p_\text{before} = E\,\nabla\Delta\tau, \qquad
    E_\text{after} - E_\text{before} = -E\,\frac{\partial\,\Delta\tau}{\partial t}
    $$

    where $\Delta\tau = \tau_\text{after} - \tau_\text{before}$ is the jump in the clocks at the seam.

With the bodies at rest the jump doesn't change with time, so the energy is kept. The jump's slope points along the
flow's jump, so only the momentum in that direction changes, and the momentum at right angles to it is kept. Between
two bodies of the same kind the flow's jump is across the seam, which gives the rule above. Between a white body and
a black one it is along the seam, and it is the momentum across the seam that is kept
([One Time or Many](../rabbit-holes/one-time-or-many.md#a-white-body-beside-a-black-body)).

The same rule works on a boundary that is not a seam. To test it, the simulation joins two ways of setting clocks
round one body at rest: the model's flow inside a boundary, and general relativity's own coordinates outside it. The
jump in the clocks is then $S/c^2$, whose slope points straight out from the body. Light is sent across:

| Boundary, the body at rest | Light, with the rule across the jump: furthest from general relativity's path | With the rule across the boundary |
| --- | --- | --- |
| a circle round the body, where the two times agree up to a constant | 8–26 m | the same |
| a straight line beside it, where they don't | 4 m | 2,500 km, with kinks of 4.6 × 10⁻³ rad |

Three things follow for any seam.

- **The rule must use the direction of the jump.** On a seam between two black bodies that is the direction across
  the seam, but it need not be. Every test fails without it.
- **What is carried across must be a time that both sides share.** The simulation's usual rule carries the flow's
  own time across, which works only where the two sides' times agree on the seam. That makes the seam a curve where
  the two bodies' $S$ differ by a constant, as [Where a Seam Can Be](where.md) shows. With bodies at rest nothing
  depends on time, so a boundary where the times disagree still gives the right paths, as the straight line does,
  and carrying general relativity's static time across in place of the flow's puts the times right too. Once bodies
  move, only a time that general relativity gives to every region will do
  ([One Time or Many](../rabbit-holes/one-time-or-many.md)).
- **Each body must be in its own region.** Taking the smaller $S$ does this. It makes the seam a place that space
  flows away from, never into, so nothing carried by its space is carried into it. This one is a matter of accuracy,
  not of principle ([Where a Seam Can Be](where.md#the-limit)).

*The code: studies/seam_clocks.py (the clocks), studies/seam_crossing.py (paths crossing, with and without the rule),
studies/seam_energy.py (the orbit's energy), studies/seam_rules.py (the rule away from seams), studies/seam_players.py
(the players on this page). The simulation's usual rule is engine/flow.py's crossSeam, and the rule in general is
engine/metric.py's crossClock.*

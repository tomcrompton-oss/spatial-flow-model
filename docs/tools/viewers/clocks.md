# Clocks

A run can record two times for each path. The first is the global time, `t`, which is the time of a clock at rest
far away. The second is the path's own time, `pt`, which is the time that a clock carried along the path would
show. Where gravity is strong or the path is fast, the two differ, and the viewer has several ways of showing the
difference. Each is an option of its own, under **Clocks** in the [Results panel](results.md), and they can be
used together. They are greyed out when no shown result has a `pt` column.

## The example

The players on this page all show one run. Three bodies go round a black hole of a million solar masses, for one
turn of the outer body, which takes 7,829 seconds of the global time.

| Body | Its path | Its own time at the end | Its clock's rate |
| --- | --- | --- | --- |
| inner | a circle at 4 Schwarzschild radii | 6,190 s | 0.7906 |
| middle | an orbit between 5.5 and 16 Schwarzschild radii | 7,260 s | 0.9272 |
| outer | a circle at 20 Schwarzschild radii | 7,530 s | 0.9618 |

The rate is the body's own time divided by the global time. On a circle, general relativity gives
$\sqrt{1 - 3GM/rc^2}$, which is 0.7906 at 4 Schwarzschild radii and 0.9618 at 20, and the run agrees with both to
six figures. The middle body's clock runs slowest where it is closest to the hole and fastest where it is furthest
away.

The displays that compare clocks use the same colours. The slowest clock is red, and a clock that keeps the global
time is green. Any other clock is shaded between the two, through yellow, by where its rate sits between the slowest
clock's rate and the global time's. The colours compare the clocks as they stand at each moment of the replay. A
clock that does not run at all, such as one held at a horizon, is red too, and it is left out when the others are
shaded.

## Clock faces

**Clock faces** draws a clock at the head of each path. Its hand is turned by the path's own time, so the hands turn
at different rates. The part of the face that the hand has swept is filled in the clock's colour, and the rim is in
the path's colour.

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/orbits_faces.full.json" width="100%" height="520" loading="lazy" title="Three bodies round a black hole, each with a clock face"></iframe>

*Three bodies round a black hole, each carrying a clock. A clock at rest far away would turn exactly once in this
run. The inner clock turns least, and the outer clock turns most. Press play to watch.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/orbits_faces.full.json){ target=_blank }

**One turn every** sets how much of its own time a clock takes to turn once. Left empty, one turn is the whole run.
A shorter turn makes the hands move faster. The turns that a hand has finished are then filled faintly, and the turn
it is on is filled in full.

## The global time clock

**Global time clock** adds a clock for the global time itself. It sits on the plot's top edge, half in and half out,
because it is not at any place in the picture: it is the clock at rest far away that every other clock is compared
with. It is always green. With the own time counter on, the global time is written beside it.
[Falling, held and thrown](#falling-held-and-thrown), below, has an example.

## The own time counter

**Own time counter** writes each path's own time beside its head, as a number that moves with it.

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/orbits_counter.full.json" width="100%" height="520" loading="lazy" title="Three bodies round a black hole, each with its own time beside it"></iframe>

*The same run, with each body's own time written beside it, in seconds. The time under the plot is the global time.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/orbits_counter.full.json){ target=_blank }

## Velocity arrows

Each result can have two arrows at the head of its path. They are options of the result, not of the clocks, so they
are under **Appearance** for the selected result, and any path can have neither, one or both.

- **Velocity arrow (v)** points the way the path is moving. It is in the path's colour.
- **Through-space arrow (w)** is the path's velocity through the flowing space, which is its velocity less the flow
  of space where it is, $\mathbf w = \mathbf v - \mathbf u$. It is dark. Where the path's file has its own w, in the
  columns `w_x` and `w_y`, the arrow uses that. Otherwise the viewer takes the flow from the background, and next to a
  [seam](../../seams/index.md) that is a blend of the flows on its two sides.

Each arrow has its letter at its tip, and its length is in proportion to its speed. All the arrows are to one scale,
and the fastest that any of them gets is the longest arrow. The key gives that speed. Something that falls with space
has no w arrow, and something held still has no v arrow.

In the model a clock runs slow by its speed through space, at $\sqrt{1 - w^2/c^2}$ of the global time's rate, so the
w arrows show why the clocks differ. [Falling, held and thrown](#falling-held-and-thrown), below, has both arrows on every clock.

## Clock bars

**Clock bars** adds a strip of bars under the plot. The first bar is the global time, in green, and there is one more
for each path, with the path's own time written at its right. The circle at the end of the global time's bar can be
dragged back and forth, to move the replay to any moment. The bars come in two kinds.

**By own time** makes each bar as long as its own time. The bar for the global time reaches the end, and a slower
clock's bar stops short of it.

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/orbits_bars.full.json" width="100%" height="560" loading="lazy" title="Three bodies round a black hole, with a bar for each clock's own time"></iframe>

*Bars as long as each clock's own time. At the end, the inner body's bar has reached 79% of the way, the middle
body's 93% and the outer body's 96%.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/orbits_bars.full.json){ target=_blank }

**With marks** moves every bar along with the global time, so they all reach the end together. Each bar is marked
at equal steps of its own time, and a mark appears as the bar reaches it. A slower clock takes longer over each
step, so its marks are further apart and it has fewer of them. The key says how long a step is.

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/orbits_marks.full.json" width="100%" height="560" loading="lazy" title="Three bodies round a black hole, with a marked bar for each clock"></iframe>

*Bars marked at every 1,000 seconds of each clock's own time. The global time has seven marks, and so do the middle
and outer clocks, a little later each time. The inner clock has only six, spaced wider.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/orbits_marks.full.json){ target=_blank }

## Paths coloured by clock rate

**Colour paths by clock rate** colours each stretch of a path by how fast its clock runs there. The slowest rate
found on any shown path is red, the fastest is green, and the rates between run through yellow. The key gives the
two rates.

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/orbits_colour.full.json" width="100%" height="520" loading="lazy" title="Three bodies round a black hole, their paths coloured by clock rate"></iframe>

*The inner circle is red throughout and the outer circle is green. The middle body's path turns towards red each
time it swings in close to the hole, and back to green as it climbs away.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/orbits_colour.full.json){ target=_blank }

With this option on, a path's own colour is still shown in the legend, on the rim of its clock face and beside its
bar.

With this option and clock faces both on, each clock face is filled in the same way as its path. As the hand turns,
each part of the face it sweeps takes the colour of the clock's rate at that moment, and keeps it. A clock whose rate
changes therefore shows its history on its face. [Black Holes](../../part1/black-holes.md#there-and-back-again) has
an example, a probe that falls in, holds still and climbs back out. Its face fills green, then orange, then red
shading back to green. A clock runs slowly where its rate is low, so its hand moves slowly there too, and a short
stretch at a low rate takes up only a little of the face.

## All together

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/orbits_all.full.json" width="100%" height="600" loading="lazy" title="Three bodies round a black hole, with every clock display on"></iframe>

*The same run with clock faces, the counter, marked bars and coloured paths all on.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/orbits_all.full.json){ target=_blank }

## Clocks held still

A clock does not have to move to be shown. A result whose path stays at one place is drawn as a clock at that
place. In the player below, three clocks are held still at 1.25, 3 and 8 Schwarzschild radii from the same black
hole, while the rings of falling space stream in past them.

<iframe src="../../../viewer/index.html?player&run=../runs/clocks/held.full.json" width="100%" height="520" loading="lazy" title="Three clocks held still near a black hole, with space falling in past them"></iframe>

*Three clocks held still near a black hole. The lower a clock is held, the faster space falls past it, and the
slower it runs: at 0.45, 0.82 and 0.94 of the rate of a clock far away.*
[Open full screen](../../../viewer/index.html?run=../runs/clocks/held.full.json){ target=_blank }

## Falling, held and thrown

The player below is the one on [The Seven Dials](../../part1/mechanics/four-clocks.md), which explains each clock.
It has six clocks round a planet, and the global time clock on the top edge. Space falls in to the planet as rings,
which keep time with the replay. The run lasts 337 microseconds of the global time, and it replays at twice the usual
speed. The bars are in order, from the clock that is slowed least to the clock that is slowed most.

| Clock | What it does | Its clock's rate |
| --- | --- | --- |
| falling | falls with the space, from 50 km to the surface | 1.0000 |
| dropped | is let go from rest, 28 km from the centre, and falls to the surface | 0.9591 |
| orbiting | goes over the planet on a circle, 31 km from its centre | 0.8937 |
| surface | is held still on the surface, 12 km from the centre | 0.8096 |
| rising | is thrown up from the surface at the escape speed | 0.7088 |
| horizon | is held still where an event horizon would be, 4.1 km from the centre | 0 |

<iframe src="../../../viewer/index.html?player&run=../runs/fallingClocks/clocks_bars.full.json" width="100%" height="640" loading="lazy" title="Six clocks round a planet, and the global time clock"></iframe>

*Falling, held and thrown. The falling clock stays on one ring of falling space all the way down, so it does not move
through its space at all, and it keeps the global time exactly. The longer a clock's w arrow, the slower the clock.*
[Open full screen](../../../viewer/index.html?run=../runs/fallingClocks/clocks_bars.full.json){ target=_blank }

The planet is a picture and not a real one. It has 1.4 times the mass of the Sun within 12 km, so that the clocks
differ by enough to see. The dotted circle inside it is where its event horizon would be if all its mass were inside
that circle. A body with a surface has no horizon, and the clock drawn there shows the limit of a clock held closer
and closer to one: its rate is 0, so it is red, its hand never moves and its bar stays empty.

The paths are dashed, and each clock has both arrows, v and w. The key and the legend are hidden in this player,
because the bars name each clock. The same run with marked bars is
[here](../../../viewer/index.html?run=../runs/fallingClocks/clocks_marks.full.json){ target=_blank }.

## Short runs

The clocks' times are in seconds. A run that lasts less than a thousandth of a second has them in microseconds (µs)
or nanoseconds (ns) instead, so that they are not written with an exponent.

## Small differences

In the Solar System the clocks differ by parts in a thousand million or less. The colours still tell the clocks
apart, because they compare the recorded times however close they are. The hands, the bars and the marks move
by the real amounts, though, so a difference that small cannot be seen in them. The paths' colours are also left
plain when the rates differ by less than the run's files can resolve.

## In a run's files

A study can set the same options for a player in its run's [preferences](../formats.md):

| Preference | What it sets |
| --- | --- |
| `showClocks` | Clock faces. |
| `clockTurn` | The time of one turn of a clock face, in seconds, as text. Empty means the whole run. |
| `showGlobalClock` | The global time clock. |
| `showClockCounter` | The own time counter. |
| `clockBars` | The clock bars: `"proper"` for bars by own time, `"marks"` for bars with marks, and empty for none. |
| `colourByClock` | Paths coloured by clock rate. |
| `showClockRates` | Whether the key gives the slowest and fastest rates of the coloured paths (the usual), or only says that red is the slowest and green the fastest. |

A run's preferences can also set `infallTimed`, which has [falling space](background.md) keep time with the replay.
The two arrows are set for each result in the run's config, as `arrowV` and `arrowW`.

*The code: studies/clock_orbits.py (the three orbits, and the clocks held still) and studies/falling_clocks.py (falling,
held and thrown).*

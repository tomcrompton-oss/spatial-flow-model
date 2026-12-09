# The Results Panel

The **Results** tab of the panel beside the plot lists the results that are open and sets how each is drawn.

## The list

The results are listed as a tree. At the top of each branch is an environment: the bodies a group of results share.
Under it are its results, and under each result are its orbits. Every level folds open and shut, and has a box that
shows or hides all of it. A double-click on a result shows it alone.

The buttons above the list act on all of it:

- **All** shows every result, and **None** hides them all.
- **Only selected** shows the selected result alone.
- **Close** takes the selected result out of the viewer. **Reload**, in the Open menu, brings it back.
- **Add…** makes new results from those open ([Added Results](added-results.md)).

Under the list is the selected result, with three tabs of its own: **Appearance**, **Details** and **Choose paths**.
The list and the selected result scroll separately. The line between them can be dragged to give either more room, and
a double-click on it puts it back.

## Appearance

Each path of the result is drawn in a colour and a line style: solid, dashed or dotted. The colour can be chosen one
of three ways:

- a **single colour**;
- a **transition**, from a first colour to a last one through the result's orbits;
- **shade**, the current orbit in full colour and each earlier one fainter.

Below the colours are:

- **tangent**: the straight line along the path at a chosen moment, where the particle would go with no gravity from
  then on. The moment can be dragged to on the plot or typed in, and the line has its own colour and style;
- **line width**: how thick the result's paths are drawn, from half a pixel to 8 pixels. The usual width is 1.6;
- **velocity arrow (v)** and **through-space arrow (w)**: arrows at the head of the path, which move with it in a
  replay. The first is its velocity, and the second is its velocity through the flowing space.
  [Clocks](clocks.md#velocity-arrows) describes them;
- **end arrows**: each velocity-like pair of columns (v, u, a) drawn as an arrow where a path ends;
- **orbits**: a run that goes round is split into orbits where its log says each one ended. Each orbit can be shown
  or hidden in the list, and **show every** shows only every Nth.

## Markers

The markers are under the selected result's appearance, and apply to every result in the view:

- **start / end markers**: an open circle where each path starts and a filled one where it ends;
- **time markers**: dots along each path at every interval of a time column, labelled where there is room. **Markers
  use** chooses the time column (the global time t, or the particle's own time pt), and **every** sets the interval.
  Left empty, the interval is a round one giving about ten markers, and **Auto** goes back to it. In distance / time
  the same list chooses the time on the time axis, and the markers use the other time. A run that has a column of
  Schwarzschild's time, `ts`, can have that on the time axis too;
- **periapsis** and **apoapsis**: an open square at each whole orbit's closest point and an open diamond at its
  farthest, where the run's log says where its orbits end. **On every** marks only every Nth orbit.

## Clocks

Below the markers are the clock displays, for results that record their own time: **clock faces**, the **global
time clock**, the **own time counter**, **clock bars** and **colour paths by clock rate**. [Clocks](clocks.md) describes each, with an example.

## Details

The selected result's summary, worked out from its rows: the calculator, the step, the orbits, and its closest and
farthest distances and its speeds. Under it is the result's log, as the run wrote it.

## Choose paths

Which pairs of columns are drawn as paths. The viewer pairs columns by name (`pos_x` with `pos_y`), and any two columns
can be chosen as a pair. A path can also be split by a column of names, one path for each value, as some studies write
several particles into one csv.

## Hovering on the plot

Hovering on a path shows the values of its nearest row. The status text at the right of the header gives the point
under the pointer.

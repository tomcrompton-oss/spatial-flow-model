# The Background Panel

The **Background** tab of the panel beside the plot sets what is drawn behind the paths: the flow of space, what is
drawn from it, and the bodies.

## The background

**Background** chooses one of the run's backgrounds, from its backgrounds file. Picking one draws its layers, and its
written description appears under the menu. A run with no backgrounds file draws the bodies of the selected result's
environment instead, with space flowing straight in to each at the escape speed. In the [studio](studio.md), such a run
gets a background worked out from its bodies as it opens.

A background can change through a run. A wave's arrows shrink, reverse and grow as it passes, and two stars' flow turns
with them. The viewer draws a background as it is at the replay's time.

## The flow

Each of these can be turned on or off. One that is greyed out has no data in the background shown, and says so when
the pointer rests on it.

- **u arrows**: the flow of space, scaled from what is on screen.
- **g arrows**: the acceleration of space, how fast the flow speeds up.
- **colour map**: a field drawn as colour, red where it is positive and blue where it is negative, such as a wave's
  strain.
- **twist arcs**: how fast space turns things round a spinning hole, and which way.
- **lines**: lines the background carries, such as the seam where the bodies' regions of flow meet.
- **lines of equal |u|**: where space flows at the same speed, labelled in km/s.
- **flow lines**: the paths space itself takes, out of each body against the flow. In distance / time, the flow line
  is repeated up the time axis, and one of the lines goes through the start of the first path shown. A path that
  moves with space, such as a fall from rest far away, then lies exactly along that line.
- **light cones** (distance / time): light's speed outwards and inwards at each point, $u \pm c$, drawn as a cone.

Flow lines and light cones in distance / time are drawn against the global time. They can also be drawn against
Schwarzschild's time, when a run has that time and it is on the time axis (see
[Results](results.md)). Light then goes at $\pm(c^2 - u^2)/c$, so the cones close up at the horizon, and the flow
lines climb beside the horizon without reaching it. Nothing is drawn inside the horizon, where there is no
Schwarzschild's time. This works for one body that is not spinning, and the key says so for any other background.

- **falling space (arrows)**: space drawn moving, as points carried by the flow $u$, each an arrow along $u$.
- **falling space (rings)**: space drawn moving, as rings carried by $u$ into the black bodies, or out of white ones.
  New rings fade in, and rings reaching a body fade out.

Lines of equal $|u|$, flow lines, light cones and falling space use the background's $u$, or the bodies' escape speed
where a run has none. Falling space moves at a speed chosen for the picture, not the real one: the view's typical
$|u|$ moves 30 pixels a second, so where space falls faster the points move faster.

The arrows, arcs, cones and colour-map cells sit on a grid fixed to the plot, so they move with it when it is panned.
Their spacing on the screen stays the same at any zoom. The background key, bottom left, gives the scale of the arrows
and colours.

A background stores the flow at the points of its own grid, and an arrow that falls between those points is drawn
from a blend of the stored values round it. Where the flow changes direction all at once, as it does at a seam, the
$u$ and $g$ arrows blend only the stored values on their own side of the change. Otherwise the values from the two
sides would partly cancel, and the arrows beside a seam would be drawn too short.

## Each layer's look

The triangle beside a layer opens its settings: its colour (a colour map's two colours), and sliders for its density
(arrows, arcs and cones closer together, more flow lines, more levels of $|u|$, finer colour-map cells), its size and
its line width. The density slider runs from a tenth of the usual density to twice it, and most of its length is
below the usual, so that a layer is easy to thin out. Falling space also has a speed, and a box, **keep time with the replay**. With the box ticked, falling
space moves only while a replay plays, and at the replay's own speed, so something falling with space keeps pace
with it. While the replay is paused or stopped it stands still. Rings that keep time are laid out so that one of
them passes through the place of the first path shown, each time the replay starts, loops or is moved. Something that
falls with space is then seen riding its ring all the way down.

The $u$ and $g$ arrows also have a box, **keep off edges**. The arrows sit on a grid measured in pixels on the screen,
so where they fall depends on the size of the window and the zoom. With the box ticked, an arrow is left out wherever
the field at its tip differs from the field at its tail by more than half, so no arrow crosses a sudden change in
the field, such as the edge between two regions of space flowing differently. It is off unless a link turns it on,
because close to a body it also leaves out some arrows pointing straight at it. **Reset** puts a layer back as it was. These settings are kept in your
browser, not in the run's files, and are the same in both views. The one exception is that a run's files can ask for
falling space to keep time with the replay, which holds until you set the box yourself.

## Bodies

- **bodies**: each body, black for a black hole and white otherwise.
- **horizons**: each body's horizon, $2GM/c^2$ (Kerr's $r_+$ for a spinning hole), and a spinning hole's ergosphere
  and ring singularity.
- **photon orbits and ISCO**: one hole's circular photon orbits and innermost stable circular orbits, with its spin and
  against it.
- **spinning bodies**: spinning bodies drawn turning the way they spin, though not at their real speed.

When a run is shown, spinning bodies and falling space move only while the replay plays, and they hold still when it is paused or stopped. With a background on its own they keep moving. Where the browser asks for less motion, spinning bodies and falling space are drawn still, and the legends don't
slide.

## Older runs

Older runs wrote their changing flow as frames on a fixed grid, in `background_<name>.csv` files, and the viewer
draws those too. Each study moves to a backgrounds file when it is next changed or rerun, and
`scripts/convert_backgrounds.py` converts a published run's frames without running it again.

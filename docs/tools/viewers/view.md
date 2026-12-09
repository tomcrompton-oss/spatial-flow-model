# The View Panel

The **View** tab of the panel beside the plot sets how the plot is framed: what is plotted, the units and axes, where
the view is, and what is written on it.

## Plot

- **Plot**: **X / Y path** draws each path in the plane. **Distance / time** draws each path's distance from the
  origin against a time column.
- **Units**: metres, kilometres, astronomical units, light-seconds, Schwarzschild radii, kiloparsecs or megaparsecs.
  A Schwarzschild radius, $r_s$, is that of the heaviest body in the background shown. A run longer than a million
  years shows its time in millions or billions of years.
- **equal aspect** (x / y): a metre as long across as up, so circles look round.
- **time as ct** (distance / time): time as ct, in the distance unit, on a 1:1 scale, so light with no gravity goes at
  45°. To keep that scale the plot shows more time than was asked for where it has room, and the extra time is all
  added at the later end, so a plot that starts at $t = 0$ still starts there.
- **grid**: grid lines at the axes' ticks.

## X axis and Y axis

Each axis says what it shows and in what unit. Either axis can be **logarithmic**, with powers of ten equally spaced;
values of 0 and below are then left out.

Either axis can also be **reversed**. A reversed x axis runs from right to left, and a reversed y axis runs from top
to bottom. A distance / time plot starts with its distance reversed, with 0 on the right, so that something falling
in moves from left to right. An x / y plot starts with neither axis reversed. Arrows, light cones and turning marks
are all drawn to match, so a picture with one axis reversed is a true mirror image.

The y axis has a box, **values**, which shows or hides the numbers along it. With them hidden the plot has more room.
The axis's label is then written without its unit, and time as ct is labelled by its time alone, such as t.
On a small screen, such as a phone, they start hidden. The plot's left margin is only as wide as the numbers need.

Each axis's range can be typed in, in its unit. Return, or **Apply ranges**, shows it.

## Range

- **Zoom**: a slider from a tenth of the fitted view to 10,000 times closer, about the middle of the plot.
- **The joystick** moves the view. Dragging the stick moves it fast, and faster the further it is pushed. The buttons
  round it move the view a small, precise step, and keep going while held.
- **Fit** fits the view to the shown paths again.
- **Centre on** keeps the view centred on a body, or on where a path is at the replay's time (its end when the replay
  is stopped). Zooming keeps it in the middle, and moving the view by hand stops it.

On the plot itself, drag to pan, scroll to zoom at the pointer, shift-drag to zoom to a box, and double-click to fit.
The arrow keys pan, and + and − zoom.

## Measure

With **Measure** on, a click on the plot puts point A and a second click puts point B, and the distance between them is
shown on the plot and in the panel. A click near a path puts the point on the path's nearest row, and shows that row's
result and time. A third click starts again, and Escape or **Clear** takes the points away.

**Row at t =** puts a point on the selected result's row nearest a time typed in, in seconds of t.

## Legends

Which legends and labels are drawn: the **path legend** (top right), the **background key** (bottom left), the time
markers' **interval** (above the plot) and **times** (beside each marker), and **body labels**, each body's mass and
spin under it. **All** and **None** turn them all on or off. The path legend and the background key can each be folded
away to one side with the arrow on their edge.

**Group alike paths** puts paths drawn in the same colour and the same line under one entry in the path legend. The
entry is named by what the paths' names share, with how many there are, so fourteen light rays named fallray1 to
fallray14 become one entry, fallray (14). It is for runs with many paths of one kind, which would otherwise fill the
legend.

## Export

- **Image (PNG)** saves the selected view as a picture, as it is now.
- **Image (SVG)** saves it as a picture that can be scaled and edited.
- **Shown rows (CSV)** saves the shown rows of the shown results as one csv, with a column naming each row's result.
  Hidden orbits are left out, and while replaying, only the rows up to the replay's time are saved.

With [two views](layout.md), the View tab shows the selected view's settings, and Export saves the selected view.

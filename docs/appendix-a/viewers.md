# Viewers

There are two viewers. Both read the files a study writes ([File Formats](formats.md)), and neither does any physics
beyond drawing what those files hold. The formulas they use are a few closed forms: a horizon's radius, $2GM/c^2$
(Kerr's $r_+$ for a spinning hole), the escape speed $\sqrt{2GM/r}$ where a run has no flow of its own to draw from,
and a spinning hole's photon orbits and innermost stable orbits.

The browser viewer is the one being developed. It is to come in three forms of the same page: the **player**, which
replays a run as its page set it up; the **viewer**, the player full screen with every display option; and the
**studio**, which also opens the runs in `logs/`, saves and loads configs, sets up and runs new simulations, and
works out a background from the bodies for a run that has no backgrounds file. The studio now does everything the
desktop viewer does, which is to be retired.

| | Desktop viewer | Browser viewer | Studio |
| --- | --- | --- | --- |
| Code | `viewer/` (Python, tkinter) | `web/` (static HTML and JavaScript) | `web/`, served by `scripts/studio.py` |
| Opens | any run in `logs/` | a run published to the website, or folders from your own computer | any run in `logs/`, saved configs, and folders from your own computer |
| Backgrounds | worked out live from the bodies | read from the run's backgrounds file | read from the run's backgrounds file, or worked out live from its bodies |
| Saves settings | yes: preferences and configs | no, it reads a run's | yes: configs, with their preferences, both views included |
| Runs simulations | yes, from its Sim tab | no | yes, from its Sim menu |

## Desktop viewer

```bash
python3 viewer/csv_viewer.py logs/<study>/<run>/<view>.full.json
```

With no file it opens the newest csv in `logs/`. Several files open together, one tab each. It reads a csv in most
layouts: it detects the delimiter and header row, and pairs columns by name.

It can:

- plot paths in x and y, or any column against time;
- replay runs;
- split orbits and mark their closest and farthest points;
- draw backgrounds worked out live from the bodies in each result's log: flow and gravity arrows, lines of equal
  $|u|$, flow lines, horizons, photon orbits and the innermost stable orbits, and a rotating hole's ergosphere and
  twist.

Its **Sim tab** sets up and runs a single simulation: bodies, a calculator, a start and an end condition. It runs
`studies/run_study.py` from a json config, in its own process, so the run carries on if the viewer is closed.

The desktop viewer doesn't yet read backgrounds files. It works backgrounds out from the bodies a log lists, or reads
an older run's background frames.

## Browser viewer

The viewer embedded in these pages. It needs no server and nothing to install. The website copies `web/` to `viewer/`
when it is built.

The header has three menus. **Open** opens runs, adds them to what is open, and reloads them. **Layout** splits the
window into two views or goes back to one, and hides the panel to give the plot the whole width. **Share** copies a
link to the views as they are, or a player to embed in a page.

### Opening a run

- `viewer/index.html?run=<path to a .full.json>` opens a run full screen.
- **Open run folder…**, in the Open menu, chooses a run folder on your own computer, and dropping a folder on the plot
  does the same.
- To open runs straight from `logs/`, serve the project folder (`python3 -m http.server` from it), then open
  `http://localhost:8000/web/index.html?run=../logs/<study>/<run>/<view>.full.json`.

### The panel

The panel beside the plot has three tabs: **Results** (which results are shown, how each is drawn, and the
markers), **View** and **Background** (the background and the flow, bodies and horizons). Drag its edge to make it wider or narrower; a double-click puts it back. Every control
has hover help, and one greyed out says why it isn't available.

The Results tab lists the results as a tree: each environment (the bodies results share), its results, and each
result's orbits, every level folding open and shut, with a box to show or hide all of it. Under the tree, the selected
result has three tabs of its own: **Appearance** (with the markers), **Details** (its summary and log) and
**Choose paths**. The list and the selected result scroll separately, and the line between them can be dragged to
give either more room.

The View tab has these parts:

- **Plot**: x / y or distance / time, the units, equal aspect (or time as ct), and the grid.
- **X axis** and **Y axis**: what each axis shows, whether it is logarithmic, and its range, which can be typed in.
  Distance can also run right to left.
- **Range**: a zoom slider, from a tenth of the fitted view to 10,000 times closer, and a joystick that moves the view.
  Dragging the stick moves the view fast, and faster the further it is pushed. The buttons round it move the view a
  small, precise step, and keep going while held. **Fit** fits the view to the paths again. **Centre on** keeps the
  view centred on a body, or on where a path is at the replay's time (its end when stopped). Zooming keeps it in the
  middle, and moving the view by hand stops it.
- **Measure**: with Measure on, a click puts point A on the plot and a second click puts point B, and the distance
  between them is shown on the plot and in the panel. A click near a path puts the point on the path's nearest row,
  and shows that row's result and time. A point can also be put on the selected result's row at a time typed in.
- **Legends**: which legends and labels are shown.
- **Export**: the selected view as a picture (PNG, or SVG to scale and edit), or the shown rows of the shown results
  as one csv, with a column naming each row's result.

### Two views

**Split view** shows two views side by side. The new one starts as a copy of the selected one, and from then on each
has its own results and settings: a hole without spin in one and a spinning hole in the other, say, or the same run in
x / y and in distance / time. A click on a view selects it, and the panel shows that view's settings. **Open run
folder…**, **Add run folder…** and **Reload** act on the selected view. **Play** plays both views on one clock, so both are at
the same time. **One view** goes back to the selected view alone.

### What it shows

- **Paths**, in the run's own colours and line styles, with a legend. Each result can be shown or hidden, and has
  its own options:
    - each path's **colour**, one of three ways: a **single colour**; a **transition** from a first colour to a last
      through its orbits; or **shade**, the current orbit in full colour and each earlier one fainter. And its
      **line style**;
    - a **tangent**: the straight line along the path at a chosen moment (dragged to, or typed in), where it would go
      with no gravity from then, in its own colour and style;
    - **end arrows**: each velocity-like pair (v, u, a) as an arrow where a path ends;
    - **orbits**: a run that goes round is split into orbits where its log says each ended. Each can be shown or
      hidden, or every Nth shown;
    - **Choose paths**: which column pairs are plotted, any two columns as a pair, and one path per value of a
      column;
    - a **summary** of the run (calculator, step, orbits, distances, speeds) and its **log**.
- **Added results**: **Add…** in the Results tab opens a dialog that makes new results from those open, each a value
  drawn against t. Several values can be ticked at once, and each becomes its own result:
    - **a difference between two results**: the first less the second at the first one's times (the second
      interpolated to them), as the distance between them, the difference in their distances from the origin, or the
      difference in x or in y;
    - **each orbit**: one value for each whole orbit the result's log gives: its periapsis and apoapsis distances,
      their directions (counted on round, so a precessing orbit's periapsis direction rises), the periapsis's shift
      from the orbit before in seconds of arc, the period, the eccentricity and the semi-major axis. Each is drawn as
      a line through a dot for each orbit;
    - **along the path**: a value at each row: the distance from the origin or from the result's first body, the
      speed, the radial speed, and the angle gone round the body.

  Distances and angles are measured from the result's first body, or the origin if it has none. Added results are
  made again on Reload, kept in a copied view, and in a link.
- **Two views**: x / y, or **distance / time**, each path's distance from the origin against t or pt (as ct, with
  light at 45°, if wanted; distance can run right to left). Either axis can be **logarithmic**.
- **Bodies and horizons**, with a spinning hole's ergosphere and ring singularity, labels with each body's mass and
  spin, and spinning bodies turning the way they spin (not at their real speed).
- **Backgrounds** from the run's backgrounds file. The Background menu lists them; picking one draws its layers and
  shows its written description. A background can have:
    - $\mathbf u$ arrows, the flow of space;
    - $\mathbf g$ arrows, the acceleration of space;
    - a colour map of a field, such as a wave's strain;
    - twist arcs, how fast space turns things round a spinning hole;
    - lines, such as the seam where the bodies' regions of flow meet.
- **Drawn from the flow**: lines of equal $|u|$, and flow lines, the paths of space out of each body. Against time,
  the flow line repeated up the time axis, and **light cones**, light's speed $u \pm c$ outwards and inwards. They
  use the background's $u$, or the bodies' escape speed where a run has none.
- **Falling space**, drawn moving: points carried by the flow $u$, each an arrow along $u$, or rings of space carried
  by $u$ into the black bodies (or out of white ones). The speed is a picture's, not the real one: the view's typical
  $|u|$ moves 30 pixels a second, so where space falls faster the points move faster. They use the same $u$ as the
  lines of equal $|u|$.
- **Each layer's look**: the triangle beside a background layer opens its settings: its colour (a colour map's two),
  and sliders for its density (arrows, arcs and cones closer together, more flow lines, more levels of $|u|$, finer
  colour-map cells), size and line width, and falling space's speed. They are kept in the browser, not in the run's
  files, and are the same in both views.
- **One hole's circular photon orbits and innermost stable circular orbits**, with the spin and against it.
- **A background key** for the arrows' and colours' scale. Arrows are scaled from what is on screen.
- The background's arrows, arcs, cones and colour-map cells sit on a grid fixed to the plot, so they move with it
  when it is panned. Their spacing on the screen stays the same at any zoom.
- **Markers**: where each path starts and ends; **time markers**, dots at every interval of t or pt (a round
  interval, or one typed in), labelled where there is room; and each whole orbit's **periapsis** and **apoapsis**,
  on every orbit or every Nth.
- **Legends**: the paths' legend, the background key, the markers' interval and times, and body labels, each of
  which can be turned off.
- **Units**: metres, kilometres, astronomical units or light-seconds, with equal aspect and a grid if wanted.

Drag to pan, scroll to zoom at the pointer, shift-drag to zoom to a box, and double-click to fit; the arrow keys pan
and + and − zoom. The status line gives the point under the pointer.
Hovering on a path shows the nearest row's values.

**Add run folder…** adds another run folder's results to those open, to compare them, and **Reload** reads everything
again, keeping each result's settings.

**Copy link** copies a link to the views as they are: their runs, settings, framing and what they follow, and each
result's options. **Copy player embed** copies an iframe that shows them as a player in one of the site's pages. Only
runs opened from a web address can be linked, not a folder from your own computer.

Where the browser asks for less motion, spinning bodies and falling space are drawn still, and the legends don't
slide.

### Replay

A run replays over 20 seconds at ×1, at speeds from ×0.1 to ×10. **Play** runs the shown results together; **play in
turn** runs them one after another, each drawn over the last. The replay can pause, restart, loop, and be dragged to
any moment.

### The studio

The studio is the viewer with the parts that need this computer: opening the runs in `logs/`, saving configs, and
running simulations. It needs Python 3.9 or later with numpy (`pip install -r requirements.txt`), and is started from
the project folder:

```bash
python3 scripts/studio.py
```

This serves the project on this computer only, and opens `http://localhost:8770/web/index.html?studio` in the
browser. The page's title becomes **Flow Studio**, and the header gains two menus. Opened without the server, the
address shows the viewer, and says how to start the studio.

- **Open run…** and **Add run…**, in the Open menu, list every view in `logs/` and every saved config, by folder and
  newest first.
- The **Config** menu saves the views as they are as a config: a `.full.json` with a `.config.json` and a
  `.prefs.json` beside it ([File Formats](formats.md)), in `configs/` or beside a run in `logs/`. The config lists the
  selected view's results with their settings, so the desktop viewer and `?run=` read it too, and it also keeps every
  view whole, so **Load config…** opens both views just as they were saved. **Save config** saves over the config
  that is open; **Save config as…** chooses a new folder and name. A config names its runs where they are and
  doesn't copy them.
- The **Sim** menu sets up a simulation: one particle moving round fixed bodies, with the bodies, a calculator, a
  start and a velocity, fixed or adaptive steps, and one or two ends (the run stops at whichever comes first).
  **Sim from selected result…** starts from the selected result's setup: a sim's exact config, or another run's
  bodies, start and velocity. **Run** first works out about how long the run will take, and a second press starts
  it. Each run is `studies/run_study.py` in its own process, so it carries on if the studio or its server is closed.
  A strip in the header shows its progress. A run started in the studio is drawn as it runs: its path grows about
  once a second, with an arrow where the particle is now, and the view follows it until it is moved by hand. When
  the run finishes, the finished run takes its place; a run cancelled or stopped is left drawn as far as it got.
  **Watch**, in **Sims…**, does the same for a sim that is already running.
- **Run study…**, in the Sim menu, runs one of the study files in `studies/`, the ones the pages' runs come from. It
  shows each file's description. The four files that hold several named studies (`orbits.py`, `light.py`,
  `descents.py` and `two_bodies.py`) also offer a choice of study and its parameters, each starting at its default; a
  value can be any expression of the constants and calculators, as on the command line. Anything else a study reads
  from its command line can be typed under **Arguments**. A study runs in its own process, under `scripts/studio.py`,
  which keeps its status file up to date, and its output goes to `logs/.sims/<id>.out.txt`. Its files go where the
  study puts them, under `logs/`. When it finishes, the views it wrote can be opened from **Sims…**; a study that
  writes csv files with no view gets one view of all of them. **Cancel** stops the study and any worker processes it
  started.
- A run with no backgrounds file, such as a sim or an older study, gets a background worked out live: the server
  rebuilds the steady flow each result's log names, from its bodies and the flow's direction, as
  `scripts/convert_backgrounds.py` does, on a grid sized to the run's paths. Results with different flows get a
  background each. One body takes well under a second, and several bodies, whose flow is traced out from each, a few
  seconds. Each background is kept in `logs/.studio/backgrounds/`, so the same runs open at once the next time, and
  adding a run to a view works its background out again to cover both.
- A sim's files go to `logs/<name up to its first _>/<name>_<date and time>`: its `.csv` and `.log`, its config as
  `.json`, and a view (`.full.json`, `.config.json` and `.prefs.json`) so that it opens like any other run. Its
  status file is in `logs/.sims/`, with the desktop viewer's. **Sims…** lists the sims and studies, with each one's
  progress, and opens, adds or cancels them.

`logs/` and `configs/` stay on this computer: `logs/` is not in git. A run goes on the website only when it is
published with `scripts/publish_run.py`.

### The player

Adding `&player` to the address gives the cut-down player embedded in the pages: the plot, the replay controls, and a
button to open the run full screen. It stays fitted to the run and doesn't pan or zoom.

```html
<iframe src="../viewer/index.html?player&run=../runs/<name>/<view>.full.json" width="100%" height="520"
        loading="lazy" title="What the run shows"></iframe>
```

A run's `.prefs.json` sets how the player starts: which backgrounds are drawn, whether the legend shows, the view
(x / y or distance / time, log axes), markers, and so on; its config sets each result's options (tangent, end
arrows, apsides, hidden orbits, colours). The player shows only what these ask for: the desktop viewer's markers and
time markers, on there by default, are off here unless a run's preferences turn them on.

A player made with **Copy player embed** uses `state=` in place of `run=`: it opens the views as they were copied,
two side by side if there were two, framed as they were.

A player on a page waits until it is near the part of the page being read before it loads its run, so a page with
several players doesn't load them all at once. While it loads, it says how many files it has read.

After a change to the viewer, `scripts/check_players.py` checks that every player in the pages looks as it did. It
draws each one with the viewer in `web/` and with the viewer at a git commit (`--base`, HEAD by default) in Chrome
without a window, compares the two plots pixel by pixel, and lists the players that differ. With `--serve` it serves
the comparison page instead, to open in a browser and see each pair side by side.

## Backgrounds that change with time

A background can change through a run. A wave's arrows shrink, reverse and grow as it passes; two stars' flow turns
with them. A backgrounds file holds a field sampled at a run of times, or a pattern that only moves, kept once with
its motion as a few numbers a frame. The viewer draws it as it is at the replay time, interpolating between samples.

Older runs wrote their changing flow as frames on a fixed grid (`background_<name>.csv`). The desktop viewer still
draws those, and works a steady flow out exactly from the bodies instead.

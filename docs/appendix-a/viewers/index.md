# Viewers

The viewers draw the files a study writes ([File Formats](../formats.md)). Neither does any physics beyond drawing what
those files hold. The formulas they use are a few closed forms: a horizon's radius, $2GM/c^2$ (Kerr's $r_+$ for a
spinning hole), the escape speed $\sqrt{2GM/r}$ where a run has no flow of its own to draw from, and a spinning hole's
photon orbits and innermost stable orbits.

There are two viewers. The **browser viewer** (`web/`) is the one being developed, and it comes in three forms of the
same page:

- the **player**, which replays a run as its page set it up, and is the one embedded in these pages;
- the **viewer**, the player full screen with every display option;
- the **studio**, the viewer served from your own computer, which also opens the runs in `logs/`, saves and loads
  configs, runs the studies, sets up and runs simulations of its own, and works out a background from the bodies for a
  run that has no backgrounds file.

The **desktop viewer** (`viewer/`, Python and tkinter) came first. The studio now does everything it does, and it is to
be retired.

| | Desktop viewer | Browser viewer | Studio |
| --- | --- | --- | --- |
| Code | `viewer/` (Python, tkinter) | `web/` (static HTML and JavaScript) | `web/`, served by `scripts/studio.py` |
| Opens | any run in `logs/` | a run published to the website, or folders from your own computer | any run in `logs/`, saved configs, and folders from your own computer |
| Backgrounds | worked out live from the bodies | read from the run's backgrounds file | read from the run's backgrounds file, or worked out live from its bodies |
| Saves settings | yes: preferences and configs | no, it reads a run's | yes: configs, with their preferences, both views included |
| Runs simulations | yes, from its Sim tab | no | yes, from its Sim menu |

## The manual

The browser viewer's window has a header with menus, the plot, a panel beside it with three tabs, and the replay
controls under the plot. Each page below describes one part of it. In the viewer, the **?** button on each part opens
its page.

- [Opening Runs](opening-runs.md): the Open menu, dropping a folder on the plot, and opening a run from its address.
- [The Results Panel](results.md): which results are shown, and how each is drawn, its orbits, markers, summary and
  log.
- [Added Results](added-results.md): new results worked out from those open, such as the distance between two paths
  or each orbit's periapsis.
- [The View Panel](view.md): what is plotted, the units and axes, moving and zooming, measuring, legends and export.
- [The Background Panel](background.md): what is drawn behind the paths, from the flow of space to falling space and
  the bodies.
- [Replay](replay.md): playing a run, together or in turn, at a chosen speed.
- [Layout](layout.md): two views side by side, and hiding the panel.
- [Sharing and the Player](sharing.md): links to what is on screen, and players to embed in a page.
- [The Studio](studio.md): starting the studio, opening the runs in `logs/`, and saving and loading configs.
- [Sims and Studies](sims.md): setting up and running simulations, running the studies, and following them.
- [The Desktop Viewer](desktop.md): the older Python viewer.

## Help in the viewer

Every control has hover help, which appears when the pointer rests on it. A control that is greyed out says why it
isn't available, for example because the run has no data for it.

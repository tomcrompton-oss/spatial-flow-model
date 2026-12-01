# The Studio

The studio is the viewer with the parts that need your own computer: it opens the runs in `logs/`, saves and loads
configs, works out backgrounds from the bodies, runs the studies, and sets up and runs simulations of its own.

## Starting it

The studio needs the project's code and Python 3.9 or later with numpy (`pip install -r requirements.txt`). Start it
from the project folder:

```bash
python3 scripts/studio.py
```

This serves the project on your computer only, and opens `http://localhost:8770/web/index.html?studio` in your
browser. The page's title becomes **Flow Studio**, and the header gains the **Config** and **Sim** menus. Leave the
command running while you use the studio, and stop it with Ctrl+C. Anything it has started carries on. Opened without
the server, the address shows the plain viewer, and says how to start the studio.

The command takes `--port` to use another port, and `--no-browser` to leave the browser alone.

## Opening runs

**Open run…** and **Add run…**, in the Open menu, list every view in `logs/` and every saved config, by folder and
newest first. **Open run…** opens one in place of what is open, and **Add run…** adds it to what is open. The rest of
the Open menu works as in the viewer ([Opening Runs](opening-runs.md)).

## Backgrounds worked out live

A run with no backgrounds file, such as a sim or an older study, gets a background worked out from its bodies as it
opens. The server rebuilds the steady flow each result's log names, from its bodies and the flow's direction, as
`scripts/convert_backgrounds.py` does, on a grid sized to the run's paths. Results with different flows get a
background each, and the [Background panel](background.md) lists them.

One body takes well under a second. Several bodies, whose flow is traced out from each body, take a few seconds. Each
background is kept in `logs/.studio/backgrounds/`, so the same runs open at once the next time, and adding a run to a
view works its background out again to cover both.

## Configs

A config is the views as they are, saved so they can be opened again.

- **Save config as…** saves them in a folder and under a name you choose: in `configs/`, or beside a run in `logs/`.
- **Save config** saves over the config that is open, or asks where the first time.
- **Load config…** lists the saved configs, newest first, and opens one.

A config is a `.full.json` with a `.config.json` and a `.prefs.json` beside it ([File Formats](../formats.md)). The
config lists the selected view's results with their settings, so the desktop viewer and `?run=` read it too. It also
keeps every view whole, so **Load config…** opens both views just as they were saved. A config names its runs where
they are and doesn't copy them, so it opens only while they stay there.

## Where things are kept

- Runs, from studies and sims: `logs/<study>/`.
- Configs: `configs/`, or beside a run in `logs/`.
- The sims' and studies' status files and output: `logs/.sims/`.
- Backgrounds worked out live: `logs/.studio/backgrounds/`.

`logs/` and `configs/` stay on your computer: `logs/` is not in git. A run goes on the website only when it is
published with `scripts/publish_run.py`.

[Sims and Studies](sims.md) describes the Sim menu.

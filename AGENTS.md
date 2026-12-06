# Working on the Spatial Flow Model

This file is for AI coding tools, and for anyone else who wants the short version. The fuller account is the
website's [Appendix A](docs/appendix-a/index.md).

## What this is

A simulation of gravity as a flow of space, as a view of general relativity. It moves particles and light through
flowing space, and its studies compare each model with general relativity or with a measurement. The website,
<https://tomcrompton-oss.github.io/spatial-flow-model/>, is built from `docs/` and embeds the runs.

## Setting up

- Python 3.9 or later with numpy (`pip install -r requirements.txt`). Four studies also need sympy.
- The desktop viewer needs tkinter, which comes with most copies of Python.
- Building the website needs `pip install mkdocs-material==9.5.39`.

Everything is run from the project folder.

## Commands

| To do this | Run |
| --- | --- |
| Run a study | `python3 studies/four_tests.py` |
| Run the quick regression tests (about a minute) | `./run_regression.sh` |
| Run the slower tests against the published runs (about 14 minutes) | `./run_regression.sh --published` |
| Start the studio, the browser viewer with your own runs | `python3 scripts/studio.py` |
| Copy a run into the website | `python3 scripts/publish_run.py logs/<study>/<run> [name]` |
| Redraw the diagrams, or only those named | `python3 scripts/draw_diagrams.py [names]` |
| Build the website | `cp -r web docs/viewer && mkdocs build` |
| Check the embedded players after a viewer change | `python3 scripts/check_players.py` |

Each study's opening notes say what it tests, how long it takes, its settings and what answer to expect. Read them
before running it, because a few studies take an hour or more.

## Where things live

| Folder | What it holds |
| --- | --- |
| `engine/` | The physics, and only the physics: bodies, the flow of space, spacetimes, and the steps that move particles and light. |
| `studies/` | Experiments. Each sets up a case, runs one or more models, compares them with general relativity, and writes a run folder under `logs/`. |
| `tests/` | The regression tests. |
| `web/` | The browser viewer: static HTML and JavaScript, with no build step. It comes in three forms, the player (embedded in pages), the viewer and the studio. `web/waves.html` is a separate page. |
| `viewer/` | The older desktop viewer. It is being replaced by the browser viewer, so it gets no new features. |
| `scripts/` | The studio's server, the diagram drawer, and the tools that publish and check runs. |
| `docs/` | The website's pages, its diagrams, and the published runs in `docs/runs/`. |
| `notes/` | Old drafts and review notes. They are not part of the website. |
| `logs/` | What studies write. It is not in the repository. |

`docs/viewer/` is a copy of `web/` made when the site is built. It is not in the repository, so edit `web/`.

A run goes in a new folder each time, `logs/<study>/<study>_<date>_<time>/`. The numbers that the pages quote come
from its `summary.log`. [File Formats](docs/appendix-a/formats.md) describes every file, and
[Models](docs/appendix-a/models.md) says which code runs each model and which study is behind each page.

## Rules for studies and numbers

- Pass settings to a study through environment variables or command-line arguments, not module-level globals.
  Studies share their runs out over worker processes, and a spawned worker does not inherit the main process's
  globals.
- Before a number goes on a page, check that it has converged, for example by halving the step. Record the step and
  the integrator in the run's summary.
- When a result changes, update every page that quotes it, including the scorecards at the end of each Part and in
  the Conclusion.
- A study that is edited or rerun writes its backgrounds in the backgrounds-file format (`engine/backgrounds.py`),
  with a written description of each background.
- Run anything that takes more than a couple of minutes in the background, and check afterwards that no worker
  processes are left running.

## Rules for the pages

- The pages are written for a keen amateur, in full, plain sentences.
- A page that quotes a figure names the study that produced it, in the footnote at its end.
- Diagrams are drawn by `scripts/draw_diagrams.py`, in its formal style, and are not edited by hand.
- A model that was kept has a number, such as 2.1. A model that was tried and dropped has a letter, such as 2.A.
- New viewer features go in `web/`. Display options belong in the viewer, and saving, loading and running studies
  belong in the studio.

## Checking your work

- After changing `engine/`, run `./run_regression.sh`.
- After changing `web/viewer.js` or `web/index.html`, run `python3 scripts/check_players.py`. It lists the embedded
  players that look different from before, and `--serve` shows each pair side by side.
- After changing a page or `mkdocs.yml`, build the website and read the warnings. Warnings about links to
  `viewer/index.html` are expected when `docs/viewer/` has not been copied in.

## Licence

The code is under the MIT licence and the pages are under CC BY 4.0. See `LICENSE` and `LICENSE-docs.md`.

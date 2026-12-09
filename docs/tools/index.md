# Appendix D – Tools

Every number on these pages comes from a simulation: light, clocks and test particles moved through a model's
flowing space, and compared with general relativity or with a measurement. This appendix describes how the
simulations work, for anyone who wants to run them, check them, or add to them.

- This page: how a simulation runs, what it writes, and how the results are viewed.
- [Running Your Own Simulations](running-your-own.md): how to download the code, rerun a study and set up a simulation of your own.
- [The Simulator](simulator.md): how the code is built, its core classes and the step that moves a particle.
- [Models](models.md): each model in the documentation, and the Python that runs it.
- [The Viewer](viewers/index.md): the viewer and its three forms, which are the player embedded in the pages, the explorer and the studio.
- [Results](results.md): every published run, with its page and study.
- [File Formats](formats.md): what a study writes and the viewer reads.

The code is in the [repository](https://github.com/tomcrompton-oss/spatial-flow-model). It needs Python 3.9 or later
and numpy.

## How a simulation runs

![A flow chart in three coloured bands, with users above and below. At the top, a person and an AI each have an arrow down to a study or a sim. The top band is a blue dashed box labelled Python, with two lines of boxes. On the first line, a study or a sim (studies/*.py) leads to a calculator (engine/), which leads to the run loop. On the second line, studio.py sits below the study with an arrow up to it, and publish_run.py sits to the right. The middle band holds two amber dashed boxes in one line. The box labelled files holds a run folder (logs/<study>/<run>/, with .csv, .log, summary.log, .backgrounds.json and .full.json files), written by the run loop. The box labelled website holds a published run (docs/runs/<name>/), written by publish_run.py from a run folder, and a page. The bottom band is a green dashed box labelled the viewer, holding its three forms: the studio, the explorer and the player, joined by two-way arrows. The studio opens any run folder, and an arrow from it up to studio.py is labelled Run study and New sim. The explorer and the player open published runs, and the player is embedded in a page. Below the viewer, a user has an arrow up to each of its three forms. Each box has a small picture in its top left corner, such as a gear for the calculator and a loop for the run loop](images/pipeline.svg)

*From a study to a page. A person or an AI writes a study or a sim. The Python, in blue, runs it and writes a run folder, and `publish_run.py` copies that run into the website. The files and the website, in amber, sit between the Python and the viewer. The viewer, in green, shows them to a user, and the two-way arrows are the user moving from one form of the viewer to another. The one arrow that goes back up is the studio asking for a run.*

The code is in three parts, kept apart on purpose:

| Folder | What it holds |
| --- | --- |
| `engine/` | The physics, and only the physics: bodies, the flow of space, spacetimes, and the steps that move particles and light. |
| `studies/` | Experiments. Each sets up bodies and starting points, runs one or more models, compares them with general relativity, and writes a run folder. |
| `web/` | The viewer. It draws what a run wrote, and works nothing out beyond drawing it. |

## Three ways to run a simulation

**By writing Python.** A study is a Python script, run from the project folder. It can be one of the studies that
are already there, or a short script of your own that sets up the bodies, a model and a particle.
[Running Your Own Simulations](running-your-own.md) shows both, with a complete example of a dozen lines.

**By asking an AI.** An AI coding tool, such as Claude Code, can do the same work from a request in plain words: for
example, "send light past Jupiter at twice its radius and tell me how far it is bent". It writes the script, runs
it and reads the result back. The repository has a file, `AGENTS.md`, that tells such a tool how the project is
laid out and what its rules are. Much of this site's later work was done this way. Check what comes back as you
would check your own work: read the script, and see that the answer holds when the step is halved.

**Through the studio.** The studio is the form of the viewer that runs on your own computer, started with
`python3 scripts/studio.py`. In its **Sim** menu, **Run study…** runs any study and opens what it wrote, and
**New sim…** sets up and runs a single simulation without any code: the bodies, a model, where the particle starts
and when to stop. In the diagram this is the arrow from the studio up to `studio.py`.

## A study

A study is a Python script, run from the project folder:

```bash
python3 studies/four_tests.py
```

Most take options on the command line. Each study's opening notes (its docstring) say what it tests, how, and how to
run it, for example `python3 studies/lapse_moon.py 90 differenced`. Studies with many independent runs share them out
over eight processes, and the long ones write a `progress.log` as they go, with the time left.

A run has four parts:

1. **Bodies.** Each has a mass and a place. A body can be black (space flows in) or white (out), spin, move in a
   straight line, or go round the origin on a circle.
2. **A calculator.** It gives the flow of space at any place and time, and moves a particle through it. A flow
   calculator (for the flow model) or a spacetime (for curved space and for general relativity's metric) both work
   this way: see [The Simulator](simulator.md).
3. **A particle, or light.** It starts at a place, with a velocity through the coordinates, through space, or moving
   with the space.
4. **Steps.** The calculator moves the particle one step at a time, fixed or adaptive (each step a fraction of the
   distance to the nearest body), until an end condition: a time, a proper time, a distance from a body, or a number
   of orbits.

Most studies then compare: the same start in the model and in general relativity, exact (one body) or to the first
order beyond Newton (several).

## What a run writes

A run's files go in `logs/<study>/<study>_<date>_<time>/`, a new folder each time, so earlier runs are kept.

| File | What it is |
| --- | --- |
| `<name>.csv` | One result: the rows of one or more paths, one row per sample. |
| `<name>.log` | The same result's log: its bodies, calculator, flow, and notes, plus the conserved quantities' drift. |
| `summary.log` | The study's findings, the numbers the pages quote. |
| `<view>.full.json` | Opens the run in the viewer as the study set it up. Names a `.prefs.json` and a `.config.json`. |
| `<name>.backgrounds.json` | What the viewer draws behind the paths: the flow's arrows, its acceleration, a seam, a colour map. |

The numbers on the pages come from the `summary.log`s. Each page's footnote names the studies behind it.

Checks of the code itself, rather than of a model, go in `logs/modelChecks/`. The regression tests (`tests/`,
`./run_regression.sh`, about 20 seconds) check the engine against exact results and earlier runs.

## Backgrounds

A run's paths are drawn over a background: what the space is doing. Backgrounds are written by `engine/backgrounds.py`
into one small file per run, `<name>.backgrounds.json`. Each result's log names it with a `backgrounds:` line.

A file can hold several backgrounds. The viewer lists them in its Background menu, each with a written
description. A background is built from layers:

- **field**: the flow $\mathbf u$ and its acceleration $\mathbf g$ (drawn as arrows), sampled on a grid that is fine
  near the bodies and coarse far out;
- **scalar**: a colour map, such as a wave's strain;
- **twist**: arcs showing how fast space turns, round a spinning hole;
- **lines**: a seam between bodies' regions of the flow;
- **linear**: a flow that is straight in space, such as a plane wave through the plane.

Backgrounds are pictures, not results: values are kept to 0.3%. A pattern that only moves (turning with two stars, or
shrinking with their orbit) is kept once, with the motion as a few numbers a frame. So a file is tens or hundreds of
kilobytes, and covers the screen at any zoom.

Older runs wrote their flow as frames on a fixed grid (`background_<name>.csv`, from `engine/background_frames.py`).
The viewer still draws those. Each study moves to backgrounds files when it is next changed or rerun.

## The viewer

The viewer (`web/`) runs in a web browser. It is static HTML and JavaScript, and it needs no server. It shows a
run's paths, replays them, and draws its backgrounds file. It is one page that comes in three forms:

- the **player** is the cut-down form that these pages embed, which the address makes with `?player`;
- the **explorer** is the same run opened full screen, with every display option;
- the **studio** is the explorer served from your own computer by `scripts/studio.py`. It also opens any run in
  `logs/`, saves and loads configs, runs the studies, and sets up and runs single simulations.

See [The Viewer](viewers/index.md).

## Publishing a run

A page shows a run once it is copied into the website, without the absolute paths in its viewer config:

```bash
python3 scripts/publish_run.py logs/<study>/<run> [name]
```

The run goes to `docs/runs/<name>/`, and a page embeds it as a player. [Results](results.md) lists every published
run, and [File Formats](formats.md) describes each file.

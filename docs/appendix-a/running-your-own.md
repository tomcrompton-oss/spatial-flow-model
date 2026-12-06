# Running Your Own Simulations

[Using the Players and the Simulator](../preface/players.md) covers the simulations built into the pages. This page is for the reader
who wants to download the code and run simulations of their own: a different orbit, a different body, or a model of
their own.

!!! note "Reader's note"
    This needs a little Python. You do not need to be a programmer to rerun a study that already exists, which is
    one command, or a few clicks in the studio. Setting up a new simulation of one particle can also be done in the
    studio; anything more means editing a short script.

## What you need

- **Python 3.9 or later**, with **numpy**. Four of the studies also need **sympy**, for computer algebra.
- The **code**, from the [repository](https://github.com/tomcrompton-oss/spatial-flow-model). Download it as a zip
  from that page, or clone it with git.
- A **web browser**, to look at the results. The desktop viewer needs tkinter, which comes with most copies of
  Python.

Everything below is run from the project folder.

## The studio

The studio is the browser viewer with the parts that need your own computer: it opens any run in `logs/`, runs the
studies, and sets up and runs simulations of its own. Start it from the project folder:

```bash
python3 scripts/studio.py
```

It opens in your browser, at `http://localhost:8770/web/index.html?studio`, and runs on your computer only. Leave the
command running while you use it, and stop it with Ctrl+C; anything it has started carries on. [Viewers](viewers/index.md)
describes it in full.

## Rerun a study

A study is a script that sets up an experiment, runs one or more models, and compares them with general relativity.
There are about eighty, in `studies/`. To run one:

```bash
python3 studies/four_tests.py
```

In the studio, **Run study…** in the **Sim** menu does the same, and opens what the study wrote when it finishes.

Each study's opening notes say what it tests, how long it takes and what answer to expect. Most finish in seconds or
minutes. A few take an hour or more, and five of those have a quick version that takes a few minutes and has a known
answer, for example:

```bash
python3 studies/lapse_moon.py quick
```

[Models](models.md) lists which study is behind each page.

## Look at what it wrote

A run writes a new folder each time, in `logs/<study>/<study>_<date>_<time>/`. The numbers the pages quote are in
its `summary.log`. To see the paths, open the run in a viewer.

**In the studio.** **Open run…**, in the **Open** menu, lists every run in `logs/`, newest first. A run with no
backgrounds file has its flow worked out from its bodies as it opens.

**In the browser.** Open `web/index.html` in a browser, choose **Open run folder…** from the **Open** menu, and pick
the run's folder. Dropping the folder onto the plot does the same.

**In the desktop viewer.** It opens any run, and works the flow out live from the bodies:

```bash
python3 viewer/csv_viewer.py logs/<study>/<run>/<view>.full.json
```

[Viewers](viewers/index.md) describes both, and [File Formats](formats.md) describes every file a run writes.

## Set up a simulation of your own

There are two ways.

**Without writing code.** In the studio, **New sim…** in the **Sim** menu sets up and runs a single simulation: the
bodies, a model, where the particle starts, and when to stop. It says about how long the run will take before it
starts, and opens the result when it finishes. The desktop viewer's *Sim* tab does the same.

**With a short script.** A simulation has four parts: bodies, a calculator (the model), a particle or a ray of
light, and steps. This sends light past the Sun at one solar radius, in the flow model:

```python
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.constants import MS, AU, C

calc = SpecialFlowCalculator([Body(MS)])          #one solar mass at the origin
p = Particle()
p.pos = np.array([-10*AU, 7e8])                   #10 AU before the Sun, one solar radius from the line through it
calc.initPW(p, np.array([C, 0.0]))                #light: speed c through space
while p.pos[0] < 10*AU:
  calc.move(p, calc.stepSize(p, 0.01, 1000.0))    #each step 1% of the distance to the Sun, at most 1000 s
print(np.degrees(np.arctan2(-p.w[1], p.w[0]))*3600, 'arcseconds')
```

A particle can start in three ways: at a velocity as seen from far away, at a velocity through the space it is in
(light, when that speed is $c$), or simply moving with the space. [The Simulator](simulator.md) explains the classes
and the step.

## Choose the model

No single piece of code is the full model for every situation. Which one to use depends on what the bodies are
doing. All of these agree with general relativity on the tests they were run on.

| Your situation | Use | In code |
| --- | --- | --- |
| One body, of any mass, with light or particles near it | 1.2, the flow model. It is exact general relativity | `SpecialFlowCalculator([Body(M)])` |
| One spinning black hole | 1.3, the twisting flow | `KerrFlowCalculator([Body(M, spin=a)])` |
| Several bodies held still, with light or clocks | 2.2, the potential flow with space curved | `MetricCalculator(FlowSpacetime(flow, transverse='flow'))` |
| Two bodies held still, with a fast mass moving among them | 2.3, the flow corrected. Its correction takes from a few minutes to about twenty to work out for each pair of bodies | `MetricCalculator(CorrectedFlow(flow, correction(bodies)))` from `engine/corrected.py` |
| Two bodies going round each other on circles, with light or a light body moving among them | 3.2 and 3.3, one potential | see [Models](models.md#part-3-bodies-on-given-paths) |
| Two bodies moving each other | 4.1. The model's bodies follow general relativity's two-body equations, and it is those that are stepped | `EIHBinary` in `engine/radiation.py` |

Three limits are worth knowing before you start.

- **The simulation works in a plane.** Bodies, particles and light all move in two dimensions.
- **The corrected flow of model 3.3 is worked out for two bodies on circles.** It is not built for three bodies, or
  for an eccentric orbit.
- **A binary is not stepped through the flow itself.** Model 4.1 was worked out by computer algebra, which shows that
  its bodies follow general relativity's two-body equations.

[Models](models.md) lists every model on the site, including the ones that were not kept, with the code for each.
[What Is Still Open](../conclusion/still-open.md) says what has not been run.

## Check your result

A simulation takes steps, and a step that is too large gives a wrong answer that looks perfectly reasonable. Before
trusting a number:

- **Halve the step and run it again.** If the answer changes in a digit you care about, the step is still too large.
  The studies on this site run at two steps and take the result to zero step.
- **Run general relativity through the same code.** `PostNewtonian` and the exact one-body results in
  `engine/exact.py` go through the same steps as the models. What they leave is the floor of your method.
- **Run the tests.** `./run_regression.sh` checks the engine against exact results in about a minute.
  `./run_regression.sh --published` reruns results that the pages quote, and takes about a quarter of an hour.

## Show a run in a page

A run can be copied into the website and shown as a player:

```bash
python3 scripts/publish_run.py logs/<study>/<run> [name]
```

[Appendix A's opening page](index.md#publishing-a-run) describes the rest.

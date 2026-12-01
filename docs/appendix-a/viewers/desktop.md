# The Desktop Viewer

The desktop viewer (`viewer/`) is the first viewer, written in Python with tkinter. The [studio](studio.md) now does
everything it does, and it gets no new features. It is to be retired.

```bash
python3 viewer/csv_viewer.py logs/<study>/<run>/<view>.full.json
```

With no file it opens the newest csv in `logs/`. Several files open together, one tab each. It reads a csv in most
layouts: it finds the delimiter and the header row, and pairs columns by name.

It can:

- plot paths in x and y, or any column against time;
- replay runs;
- split orbits and mark their closest and farthest points;
- draw backgrounds worked out live from the bodies in each result's log: flow and gravity arrows, lines of equal
  $|u|$, flow lines, horizons, photon orbits and the innermost stable orbits, and a rotating hole's ergosphere and
  twist;
- save and load its preferences and configs, in `configs/`.

Its **Sim tab** sets up and runs a single simulation: bodies, a calculator, a start and an end condition. It runs
`studies/run_study.py` from a json config, in its own process, so the run carries on if the viewer is closed. The
studio's [Sims…](sims.md) lists these sims too.

The desktop viewer doesn't read backgrounds files. It works backgrounds out from the bodies a log lists, or reads an
older run's background frames.

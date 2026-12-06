# Spatial Flow Model

Gravity as a flow of space, as a view of general relativity: a simulation that moves particles and light through
flowing space (for one body the "river model", GR in Gullstrand–Painlevé coordinates), with studies that find what the
flow has to be like to stay GR for several bodies, tested against exact GR, post-Newtonian GR and measurement.

**Website, with live viewers of the results: https://tomcrompton-oss.github.io/spatial-flow-model/**

- `engine/` — the physics: the flow of space round bodies (one hole, a spinning hole, two or more bodies with the
  eikonal flow), gravitational waves, and the steps that move particles and light through it
- `studies/` — runnable experiments, each writing a run folder under `logs/`
- `tests/` — regression checks (`./run_regression.sh`, about 20 s)
- `viewer/` — the desktop viewer (tkinter): `python3 viewer/csv_viewer.py logs/<study>/<run>/<view>.full.json`
- `web/` — the browser viewer: static HTML and JavaScript
- `docs/` — the website's pages, the file formats both viewers follow, and the published runs

Python 3.9 or later with numpy (`requirements.txt`; sympy for four studies); tkinter for the desktop viewer.

```bash
python3 studies/grav_wave.py
./run_regression.sh
```

## Licence and citing

The code is free to use, change and pass on under the [MIT licence](LICENSE). The pages, diagrams and published runs
in `docs/` are under [Creative Commons Attribution 4.0](LICENSE-docs.md). Both ask that the author's name and the
licence stay with any copy.

If you use this work, please cite it. [CITATION.cff](CITATION.cff) has the details, and GitHub's "Cite this
repository" button gives them ready to paste.

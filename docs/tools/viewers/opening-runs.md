# Opening Runs

A run is a folder a study writes, with a csv and a log for each result and, usually, a view: a `.full.json` that names
the run's preferences and config ([File Formats](../formats.md)). The viewer opens a run by its view, or, if it has
none, every csv in its folder.

## The Open menu

- **Open run folder…** chooses a run folder on your own computer and opens it in place of what is open. Dropping a
  folder on the plot does the same.
- **Add run folder…** adds a run folder's results to those already open, to compare them. Dropping a folder on the
  plot with the shift key held does the same.
- **Reload** reads everything open again from its files, keeping each result's settings. It is useful while a run is
  being written, or after a study has been run again.

In the studio, the Open menu also has **Open run…** and **Add run…**, which list every run in `logs/` and every saved
config, by folder and newest first ([The Studio](studio.md)).

With [two views](layout.md), everything in the Open menu acts on the selected view.

## Opening a run from its address

`viewer/index.html?run=<path to a .full.json>` opens a run full screen, in the explorer. Each "Open full screen" link under a player
in these pages is one of these.

To open runs straight from `logs/` without the studio, serve the project folder and give the run's path:

```bash
python3 -m http.server
```

then open `http://localhost:8000/web/index.html?run=../logs/<study>/<run>/<view>.full.json`.

A link copied with **Copy link** opens one or two views just as they were copied ([Sharing](sharing.md)).

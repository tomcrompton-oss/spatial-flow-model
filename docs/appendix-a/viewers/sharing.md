# Sharing and the Player

The **Share** menu, in the header, copies what is on screen, either as a link or as a player for a page.

## Copy link

**Copy link** copies a link to the views as they are now: their runs, settings, framing and what they follow, each
result's options, and any [added results](added-results.md). Opening the link shows the same views, two side by side
if there were two. Only runs opened from a web address can be linked, not a folder from your own computer.

## Copy player embed

**Copy player embed** copies an iframe that shows the views as they are now as a player in one of the site's pages,
for runs in the site's runs folder.

## The player

Adding `&player` to the explorer's address gives the cut-down player embedded in these pages: the plot, the
[replay](replay.md) controls, and a button to open the run full screen. It stays fitted to the run, and doesn't pan or
zoom.

```html
<iframe src="../viewer/index.html?player&run=../runs/<name>/<view>.full.json" width="100%" height="520"
        loading="lazy" title="What the run shows"></iframe>
```

A run's `.prefs.json` sets how the player starts: which backgrounds are drawn, whether the legend shows, the view (x /
y or distance / time, log axes), the markers, and so on. Its config sets each result's options: tangent, end arrows,
apsides, hidden orbits and colours. The player shows only what these ask for.

A player made with **Copy player embed** uses `state=` in place of `run=`. It opens the views as they were copied,
two side by side if there were two, framed as they were. If the two views were stacked, the player stacks them too.

On a small screen, such as a phone, the player makes more room for the plot. The numbers along the y axis start
hidden. The path legend and the background key start half open, showing their lines without their names, and the
arrow beside each opens it fully. A player with two views has one more button, which puts one view above the other
and back again.

A player on a page waits until it is near the part of the page being read before it loads its run, so a page with
several players doesn't load them all at once. While it loads, it says how many files it has read.

## Checking the players

After a change to the viewer, `scripts/check_players.py` checks that every player in the pages looks as it did. It
draws each one with the viewer in `web/` and with the viewer at a git commit (`--base`, HEAD by default) in Chrome
without a window, compares the two plots pixel by pixel, and lists the players that differ. With `--serve` it serves
the comparison page instead, to open in a browser and see each pair side by side.

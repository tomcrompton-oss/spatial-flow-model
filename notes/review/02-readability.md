# Area 2: Readability

Reviewer: independent subagent, area 2 of `notes/review-brief.md`. Nothing in `docs/`, `engine/`, `studies/`,
`scripts/`, `web/`, `tests/` or `mkdocs.yml` was edited.

## Top findings (most severe first)

1. **`bounce.svg` (White Holes) draws a mirror image, not a film run backwards.** The "run backwards" panel shows a
   ball moving left with its bounces getting *lower*; the text and the alt text say they get higher. (F1, major)
2. **The two lunar-range players and the clocks player have wrong axis labels, and the lunar curve is not what the
   text describes.** The x-axis reads "D (m)" for an angle in degrees, the y-axes "range_m (m)" and "rate_ppb (m)".
   The curve has a 0.41 m notch with cliffs near 65° that the page never mentions; the text speaks only of "an 11 cm
   term". (P1, P2, major)
3. **The turning-flow player does not show what its caption says.** The Sun's paths end one third of the way to the
   Earth (0.333 AU in the data), not "two thirds", and no path is seen "turning back". (P3, major)
4. **Part 5 has a leftover drafting note and reads as a different document.** `part5.md:51` says "[to be written
   up]"; the page uses "GR" 14 times, and undefined `x`, `k`, EIH, TT, Peters' rate. (S1, major)
5. **Symbols change meaning between pages.** Φ is negative on three pages and positive on three others, so Bernoulli's
   equation is printed with opposite signs in Part 3 and Part 5; the flow's potential is S, then φ; `c` is a constant
   and the speed of light in adjacent paragraphs of Seams; η means two things on one page. (S2, major)
6. **The first hollow-sphere player hides two of its four results.** B (red) and D (amber) "stop at the near wall"
   under the grey wall line, and all four share one approach line; there is no legend. (P4, major)
7. **Captions point at controls the embedded player does not have** (zoom, a View menu, a Background menu), and at
   markers that cannot be seen. (P5, major)
8. **Older players label their lines with file names** (`apple_flow`, `bend4_newton`, `light12_withSpin`) and their
   axes in raw metres (`2e11`); the Seams players show how it should be done. (P6, minor, systemic)
9. **No static diagram has a visible caption.** The only description is alt text, which sighted readers never see,
   and which sometimes carries the explanation the page lacks. (C1, major)
10. **The three scorecards take real decoding**: five or six columns, blanks that mean "not run" even for the model
    that wins, mixed units, and a parenthesised footnote that holds the key. (T1, major)

**What I did not get to.** Phone-width behaviour of tables and players (I saw one phone-width render by accident;
area 9 owns layout). Dark-mode rendering of pages. The desktop viewer (out of scope). Appendix A's File Formats page
and Appendix C's References page were skimmed for tables and long sentences only, not read line by line. I did not
press Play on any player: every judgment about a player is of its opening (final-frame) state.

## How this was checked

- **Pages:** every in-scope page in the nav read in full from the markdown source, except the two just named.
- **Diagrams:** all 52 SVGs rendered and looked at. 46 through `qlmanage` thumbnails; the six wider than 760 px
  (`apple`, `classes`, `pipeline`, `desitter`, `grazing`, `selfmoving`) in a browser, because the thumbnailer crops
  them. `bounce.svg` was also checked against its code in `scripts/draw_diagrams.py:708-734`.
- **Players:** the site was built into `notes/review/scratch/area2/site` and served locally. All 41 distinct runs
  behind the 42 embeds were opened in the player (`?player&run=…`) at 800 × 600 and screenshotted. So the players
  **were rendered, not judged from data alone**. One embed was also viewed inside its page (Rotating Black Holes) at
  the page's real width. Configurations were read with `notes/review/scratch/area2/runs.py`; the turning-flow and
  lunar-range findings were confirmed against the run's csv and `summary.log`.
- **Sentences:** read by eye, then scanned with `notes/review/scratch/area2/sent.py` for sentences of 48 words or
  more and for nested parentheses.
- **Not rerun:** no study was rerun. Nothing here depends on one.

**Overall.** The prose is good. Sentences are short and concrete; the scan found no parentheses nested inside
parentheses anywhere in running text, and only about a dozen genuinely overlong sentences in the main text. The
diagrams are clean and consistent in style. The weak points are the players' labelling, tables that carry too many
digits or too many columns, a handful of dense paragraphs at exactly the places where the argument is hardest, and
Part 5.

---

## Findings

Format: **where** / **what** / **why** / **fix** / **severity** (and confidence where it is not high).

### S. Cross-page and structural

**S1. Part 5 carries a drafting note and a different register.**
- Where: `docs/part5.md:51-52`, and throughout.
- What: "space *is* curved (Einstein's constraint sets its shape round the bodies; [to be written
  up](part2/curved-space.md))". The linked page is written and does not mention Einstein's constraint. Also "the
  model as it now stands" (`:51`). The page says "GR" 14 times where Parts 1–4 say "general relativity" (the only
  other main-text uses are table headers). `x` appears undefined in the table at `:148` ("Circular orbits, $x$ =
  0.001–0.01", "Peters' rate × $(1 + kx)$"); `k` there is not Part 3's `k`. "EIH" (`:142`), "TT" (`:19`), "Peters'
  rate" (`:129`), "octupole" (`:104`) arrive unexplained. Table headers such as "(error / $hL/c$)" (`:63`) need
  decoding. The H1 is "Part 5 – Gravitational Waves"; no other page puts the Part number in its title.
- Why: a reader arriving from Part 4 meets a page written for someone else, and a visible "to be written up".
- Fix: delete the bracketed note and point to Curved Space plainly; write "general relativity" throughout; define
  $x = GM/c^2a$ where it first appears and rename the fitted slope (say $s$); spell out Einstein, Infeld and
  Hoffmann; give the two table columns plain headers ("Error, as a share of the wave's effect"). Add one static
  diagram of the plus and cross stretch, since this is the only Part with none.
- Severity: major.

**S2. The same symbol means different things on different pages.**
- Where and what:
  - Φ **negative**: `part1/mechanics/index.md:70` ("$\tfrac12 u^2 = GM/r = -\Phi$"),
    `part2/two-body-problem.md:20-24`, `part5.md:115` ("$… = -\Phi$").
  - Φ **positive**: `part2/deriving-curved-space.md:37` ("$\Phi = \sum_k GM_k/d_k$"), `part3/one-potential.md:60-64`
    ("$u^2/2 = \Phi$", "$… = \Phi + J$"), `conclusion/step-by-step.md:75`. `conclusion/from-outside.md:48` uses $U$.
    So Bernoulli's equation is printed as "$= \Phi + J$" in Part 3 and "$= -\Phi$" in Part 5.
  - The flow's potential is $S$ with $\mathbf u = -\nabla S$ (Part 2), then $\phi$ with "$\mathbf u$ is its slope"
    (`part3/one-potential.md:61`), then $\mathbf u = \nabla\phi$ (`part5.md:115`). $\phi$ and $\Phi$ sit in one
    equation at `one-potential.md:64`.
  - `part2/seams.md:59-61`: "Adding any constant $c$ to one body's $S$", forty lines before "$T = t + S/c^2$"
    (`:103`), where $c$ is the speed of light. The figures `seamprofile.svg` and `seamlevels.svg` print "S₁ + c".
  - `part4/moving-with-its-own-space.md:47` defines $\eta = m_1m_2/M^2$; the table at `:111` on the same page has
    "Nordtvedt's $\eta$". The previous page uses "mass ratio" 1, 0.1, 0.01 for what this page calls $\eta$ = 0.25, …
  - $k$ is the de Sitter fraction in Part 3 and a slope in `part5.md:148`.
  - $M$ is a mass everywhere, and a length at `part4/spinning-bodies.md:37-38` ("Distances are in $M = GM/c^2$");
    Part 1 measures the same hole in $r_s$.
  - Distance to a body is $r_1, r_2$ (`two-body-problem.md`, `potential-flow.md`) and $d_k$ (`multiple-bodies.md`,
    `deriving-curved-space.md`).
- Why: the intended reader follows equations slowly. A sign that flips silently, or a $c$ that is not $c$, costs
  that reader the thread.
- Fix: pick one convention (the positive $\Phi = \sum GM/d$ suits the later Parts) and say so once; use one symbol
  for the flow's potential, or state "Part 2's $S$ is $-\phi$" at `one-potential.md:61`; rename the seam constant
  ($k_0$ or "a constant $a$") in text and both figures; write "Nordtvedt's parameter" in the table, or call the mass
  parameter $\nu$; give spinning-body distances in $r_s$.
- Severity: major.

**S3. "The engine" is used in reader-facing text and figures without introduction.**
- Where: `part2/seams.md:47, 71, 80, 91, 325`; `seamlevels.svg` legend ("the engine's seam, through the saddle
  (dot)"); `part4/spinning-bodies.md:73` and `conclusion/step-by-step.md:125` ("The engine is planar").
- Why: the engine is the code. Before Appendix A the reader has only met "the simulation". "Saddle" in the figure
  is also not a word the text uses.
- Fix: "the simulation's seam"; "the simulation works in a plane"; "the point where $g = 0$" for "saddle".
- Severity: minor.

**S4. "The arithmetic" is stretched to cover step error.**
- Where: `part2/seams.md:149` ("drifts by 16 parts in a million over the run, from the arithmetic's steps"),
  against `:299` ("to the arithmetic's precision") and `part2/potential-flow.md:106` ("to the rounding of the
  arithmetic").
- Why: rounding and step error are different things; the first phrase is unclear about which.
- Fix: "from the size of the steps".
- Severity: minor.

**S5. The players show a misleading placeholder while loading.**
- Where: every embedded player; seen on `part1/white-holes/` and `part1/rotating-black-holes/`.
- What: for a few seconds each iframe reads "Open a run folder, drop one here, or add ?run=path/to/view.full.json to
  the address", with the speed control at "×0.1".
- Why: a reader scrolling past sees an instruction that looks like an error.
- Fix: in player mode show "Loading…" until the run is drawn.
- Severity: minor.

**S6. Results page omits eleven embedded players and calls two of them retired.**
- Where: `appendix-a/results.md`.
- What: "every published run" lists none of the seven Seams players, `frameDragging`, or `curlRegions`.
  `part1_bending` and `part1_radar` are embedded in The Bending of Light and The Shapiro Time Delay but appear only
  under "Other published runs … not in the current pages". Link texts also differ from page titles ("Newtonian
  Gravity", "Special Relativity", "The Hollow Sphere").
- Fix: add the rows; use the nav titles.
- Severity: minor. (Reported here because the players were my subject; it may belong to area 9.)

### F. Static diagrams

**F1. `bounce.svg` shows a mirror, not a reversal.**
- Where: `docs/part1/images/bounce.svg`, embedded at `part1/white-holes.md:12`; drawn by
  `scripts/draw_diagrams.py:722-729`.
- What: for the "run backwards" panel the code mirrors the points left to right (`pts = [(2*left + 320 - x, y) …]`)
  but keeps their order, and the arrows and the ball follow that order. The panel therefore shows the high arc on
  the right, arrows pointing left, and the ball at rest at the low end on the left: a ball bouncing leftward with
  bounces getting lower. The alt text says "bouncing to the left with its bounces getting higher"; the text says
  "Run backwards, the bounces get higher instead of lower" (`:14`).
- Why: the figure exists to show time reversal and shows a reflection. A reflection of a bouncing ball is obviously
  allowed, so the argument's one surprising step is lost.
- Fix: do not mirror. Keep the arcs where they are, reverse the point order (`pts = pts[::-1]`), so the arrows
  point left along the same arcs and the ball sits at the top-left start of the original, now its end.
- Severity: major. Confidence: high (from the code and the render).

**F2. `redshift.svg` tells a different story from the page.**
- Where: `docs/part1/tests/images/redshift.svg`; `part1/tests/redshift.md:7, 18-22`.
- What: the wave is drawn with its wavelength growing all the way from emitter to receiver, labelled "the same
  crests, arriving further apart" and "the light, stretched out". The text's argument is the opposite emphasis:
  "The pulses arrive as far apart in the flow's time as they were sent. But the receiver's clock runs faster".
- Why: the reader is told in the figure that the light is stretched in transit, and in the text that nothing
  happens to it in transit and the clocks differ.
- Fix: label the wave "the same crests, the same time apart in the flow's time" and put the difference on the
  clocks ("this clock counts 0.1 ms between crests" / "this clock counts 0.1225 ms"). If the growing spacing is
  kept, say it is spacing in space, which grows because the light gains ground faster further out.
- Severity: major. Confidence: medium (the drawing is defensible as spacing in space; the labels are what mislead).

**F3. `fourclocks.svg`: colours break the site's own code, and labels are overprinted.**
- Where: `docs/part1/mechanics/images/fourclocks.svg`; `part1/mechanics/four-clocks.md:13`.
- What: everywhere else blue is $u$, green is $w$, red is $v$ (`vectors.svg`, `steps.svg`, `parallel.svg`,
  `seamrule.svg`). Here clock 3's $w$ is green, clock 4's $w$ is **red**, and clock 2's "w = 0" is blue with a blue
  arrow that is its $v$. Flow arrows run through the labels "w = 0" and "w ≈ 2u".
- Fix: draw both $w$ arrows green; give clock 2 a red $v$ arrow or none; move the three labels clear of the arrows.
- Severity: minor.

**F4. `spacetime.svg` and `whitetime.svg` swap colours.**
- Where: `part1/black-holes.md:61`, `part1/white-holes.md:81`.
- What: on Black Holes the falling observer is blue and light is red. On White Holes, whose left panel is the same
  black-hole diagram, the faller is red and light is blue. In `whitetime.svg` the faller's line also covers the "h"
  of "horizon".
- Fix: one scheme for both; move the label.
- Severity: minor.

**F5. The seam is drawn three ways.**
- Where: red dashed in `potentialflow.svg`, `watershed.svg`, `threebodies.svg`, `stretched.svg`,
  `lunarranging.svg`, `movingbodies.svg`, `onepotential.svg`; black dashed in `seamwhy.svg`, `seamrule.svg`,
  `seamframes.svg`, `seamfold.svg` and in every player; black, blue and red in `seamlevels.svg`.
- Fix: black dashed everywhere, matching the players.
- Severity: minor.

**F6. Small overprints that cost legibility.** Each is minor.

| Figure | What is overprinted |
| --- | --- |
| `spacefall.svg` | the bottom flow arrow touches the first letter of the caption line |
| `parallel.svg` | "particle" straddles the box's left edge |
| `apple.svg` | "the apple, moving up through it" and "space falling at 11.19 km/s" run across the grey flow arrows |
| `bending.svg` | the $b$ line passes through the word "Sun" |
| `falling.svg`, `outflow.svg` | "horizon: space at c" sits on the central dot, and arrowheads touch the text |
| `hollowsphere.svg` | "radius R" is crossed by a flow arrow; "−GM/R, the same everywhere inside" is crossed by the centre line and both shell walls |
| `stretched.svg` | the red arrow strikes through "stretched by u²/c²" |
| `carrying.svg` | "thrown forward and over the top" and "falls straight down" lie over the flow arrows |
| `squeeze.svg` | the dashed curve strikes through "everywhere" |
| `ownspace.svg` | a flow arrow covers the left panel's $v$ label |
| `seamrule.svg` | "kink" starts under the arrowhead and reaches the right margin |
| `jupiterrays.svg` | "between them" reaches the right margin |
| `dumbhole.svg` | the downstream sound symbol sits on the channel wall |
| `peeling.svg` | a stray grey tick at the top right of the plot |
| `midpoint.svg` | the dashed arrow crosses "1. half a step, at the start's rates" |
| `classes.svg` | "wraps" is cut by the SpecialFlowCalculator box |

**F7. `twister.svg`: "seen from above its equator".**
- Where: in-figure caption and alt text, `part1/rotating-black-holes.md:33`.
- What: the view is down the spin axis onto the equatorial plane. "From above its equator" reads as a side view.
- Fix: "looking down on its equatorial plane".
- Severity: minor.

**F8. `spinswirl.svg` does not say the swirl is exaggerated.**
- Where: `part4/spinning-bodies.md:21`.
- What: the middle and right panels draw the swirl as large as the inflow; the text says it "matters only close in"
  and is "far too small to matter anywhere but close to a spinning body". In the right panel the inner arrows
  tangle, and the spiral is hard to see.
- Fix: add "swirl much exaggerated"; thin the inner ring of arrows.
- Severity: minor.

**F9. `lunarranging.svg` and `jupiterlight.svg` print the results before the page reaches them.**
- Where: `part2/curved-space.md:13, 95`.
- What: the first figure on Curved Space already says "Flat flowing space: 11 cm. Space stretched across the flow:
  as general relativity has it." `desitter.svg` and `squeeze.svg` do the same on their pages.
- Why: the page is built as test, failure, fix; the figure gives the ending away, and the numbers are then stated a
  third time in the table.
- Fix: keep the set-up in the figure and leave the results to the text and table.
- Severity: minor.

### P. Players

**P1. Wrong axis labels on three players.**
- Where: `runs/multiBodyPN/multiBody_lunar` and `runs/lapseTwoBodies/lapseTwoBodies_lunar`
  (`part2/curved-space.md:19, 71`); `runs/multiBodyClocks/multiBody_clocks` (`part2/potential-flow.md:97`). Cause:
  `web/viewer.js:416-423` appends the length unit to any column name that has no unit of its own.
- What: the x-axis reads "D (m)" for the Moon's angle in degrees, 0 to 360. The y-axes read "range_m (m)" and
  "rate_ppb (m)" (parts in 10⁹ labelled as metres).
- Why: a wrong unit on an axis is the first thing a careful reader checks.
- Fix: name the columns with their units, as the newer runs do ("angle from the Sun (degrees)", "extra range (m)",
  "rate less general relativity's (parts in 10⁹)"), and republish. Safer still, make `axes()` add no unit to a
  column it does not recognise.
- Severity: major. Checked by rendering and by reading the code.

**P2. The lunar-range curve is not the curve the text describes.**
- Where: `part2/curved-space.md:19-26` and `:71-74`.
- What: the plotted range sits near 3.74 m, drops to 3.335 m at 50°, and jumps back between 60° and 70°; the same
  mirrored at 290–310° (csv: 3.742, 3.705, 3.605, 3.476, 3.365, 3.335, 3.444, 3.736 …). That is a 0.41 m notch with
  a cliff where the Moon crosses the seam. The text says only "an 11 cm term, shorter when the Moon is on the Sun's
  side", which is the cos D component (`summary.log`: "cos D part: −0.111 m"). The caption (`:21`) names the axes
  and nothing to look for. The only place the seam is connected to the notch is the alt text of `lunarranging.svg`.
  The curve is also sampled every 10°, so the cliff is drawn as a slope.
- Why: the reader is shown a 40 cm feature and told about 11 cm. They cannot tell whether they are looking at the
  failure, a bug, or the seam.
- Fix: say it. "The range is about 40 cm shorter while the Moon is on the Sun's side of the seam, within about 65°
  of the Sun's direction. Lunar laser ranging fits the part that goes as the cosine of the angle; here that part is
  11 cm." Put the same in the caption, and mark the seam's angle on the plot. Sample more finely near the seam.
- Severity: major. Confidence: high on the mismatch; I did not check why the notch has that shape (areas 4 and 5).

**P3. Turning-flow paths: the caption says two thirds, the player shows one third.**
- Where: `part3/curving-the-turning-flow.md:38-43`; `runs/turningEikonal/turning_paths`.
- What: caption: "from the Sun (blue), turning back two thirds of the way to the Earth". Every `path_sun_*` csv
  ends at 0.333 AU, its largest distance, with no return leg. The run's own `summary.log` says the Sun's paths "fill
  0.631 AU round it (then turn back)", so the published paths were stopped short. The Earth's paths (orange) reach
  0.02–0.06 AU and at this scale are a sliver beside a dot.
- Why: the player is the page's evidence that "the Sun's flow stops", and it shows paths that simply end early.
- Fix: trace the Sun's paths to their turning point, or change the caption to what is drawn and mark the 2/3 AU
  circle. Add an inset or a second player zoomed on the Earth.
- Severity: major. Checked against the data.

**P4. Hollow sphere, "carried with the space": two results cannot be seen.**
- Where: `part2/hollow-sphere.md:86-89`; `runs/hollowSphere/hollowSphere_smooth`.
- What: the caption says "A (blue) crosses the inside and stops at the far wall; B (red) and D (amber) stop at the
  near wall; C (green) stops at the centre." In the render, one amber line runs in from the left (A, B and C are
  under it), a green line stops at the centre, and a blue one at the far wall. B's and D's vertical "stopped" lines
  lie exactly on the grey wall and are invisible. No legend is shown.
- Fix: offset the four starts slightly in time or draw the walls as bands behind the paths; turn the legend on with
  plain names ("A: carries on", …). The same applies to `hollowSphere_boundary`, whose caption does not say which
  line is which.
- Severity: major.

**P5. Captions that send the reader to controls the player lacks.**
- Where and what:
  - `part1/tests/precession.md:70`: `("shade earlier orbits", under View)`. The player has no View menu.
  - `part3/carrying-the-flow.md:35`: "(the Background menu has both)". The player has no Background menu.
  - `part1/rotating-black-holes.md:75-76`: "Zoom in on the hole to see its horizon (dotted circle) and ergosphere
    (dashed)." The player does not zoom (`web/viewer.js:1465`; `appendix-a/viewers.md:75`).
  - `part1/rotating-black-holes.md:70`: "The markers are each orbit's closest and furthest points." The config
    turns them on, but at the embedded size I could not find one among the arrows and arcs.
- Fix: prefix each with "In full screen, …", as the same caption already does for "colour map"; enlarge or drop
  the markers.
- Severity: major for the zoom instruction (the horizon and ergosphere the caption promises are not visible
  without it); minor for the others.

**P6. Legends and axes on the older players.**
- Where: all Part 1 players, and `twoBodyTests`, `threeBodies`, `turningEikonal`, `gravWave`, `binaryWaves`,
  `binaryOutgoing`.
- What: legends show file names: `apple_flow`, `orbit_newton`, `regions_plain`, `bend4_flow` … `bend30_newton`,
  `perihelion_gr`, `around1.2AU_newton` (twelve entries), `shapes_plus`, `ring_1l_135deg`, `body1`. On
  `kerrPaths_light` the names `light12_…` and `light30_…` are in units of $M$, while the text and caption say "6 and
  15 $r_s$". Axes are in metres with ticks like `2e11` and `-7.5e11`, where the text speaks of AU, km or $r_s$; the
  frame-dragging player is in AU while its text is in $M$. The Seams, Part 4 and one-potential players already have
  plain-language legends and sensible units.
- Why: the brief asks whether labels and legends are legible. These are legible but not readable.
- Fix: rename the results as the Seams players are named, and set `unit` in each run's prefs (AU for the orbit
  players, km for the apple-scale ones, light-seconds or $r_s$ near holes).
- Severity: minor each; together they make Part 1's players look unfinished beside Part 2's.

**P7. Kerr orbits player is a tangle.**
- Where: `part1/rotating-black-holes.md:72`; `runs/kerrPaths/kerrPaths_orbits`.
- What: three many-loop orbits in blue, red and near-black (the text says "grey") overlap completely, over grey
  arrows and green arcs, with the legend and the background key covering two corners at the page's width. The
  point, that the closest approach moves on 37°, 74° and about 50° an orbit, cannot be read off.
- Fix: show one and a half orbits of each with the apsides marked large, or replace it with a plot of the closest
  point's angle against orbit number (three straight lines of different slope), as the Mercury and binary players
  do.
- Severity: major (the player does not make its point).

**P8. Rotating Black Holes caption has a sentence that does not parse.**
- Where: `part1/rotating-black-holes.md:74-75`.
- What: "Green arcs: the twist, how fast the river's twist turns something falling straight in through it, the way
  it is turned."
- Fix: "Green arcs: the twist. Each arc shows which way, and how fast, the river turns something falling straight
  in."
- Severity: minor.

**P9. Radar echo player shows one line and no comparison.**
- Where: `part1/tests/shapiro.md:77-84`; `runs/part1/part1_radar`.
- What: a single amber zig-zag of distance against time. The hole, the "Earth" and the mirror are not marked, and
  the flat-space trip the delay is measured against is not drawn. The caption then gives nine numbers.
- Fix: add the flat-space trip as a dashed line and mark the hole at $x = 0$; cut the caption to the two numbers
  that matter (legs differ by 189 µs; round trip 113 µs longer than flat).
- Severity: minor.

**P10. Precessing-orbit player: Newton's ellipse is the same blue as the orbit.**
- Where: `part1/tests/precession.md:67`; `runs/strongOrbit/orbit`.
- What: the dashed Newtonian ellipse is drawn in the flow orbit's blue, among eleven faded blue loops. Elsewhere
  Newton is orange dashed (`newtonian_apple`, `newtonian_orbit`) or grey dashed.
- Fix: grey or orange dashed.
- Severity: minor.

**P11. Seam energy player invites the wrong reading.**
- Where: `part2/seams.md:146-152`.
- What: the plot is a steady downward staircase to −16 parts in a million with a wiggle on each tread. The text
  says "Some of its wiggles fall at crossings", but the 27 crossings are not marked, so the reader cannot see that
  the steps belong to the orbit and not to the seam. The table below does settle it.
- Fix: mark the crossing times on the plot (ticks or faint vertical lines).
- Severity: minor.

**P12. Players that open as a blur.**
- Where: `runs/binaryWaves/binaryWaves` (`part5.md:154`), `runs/gravWave/gravWave` (`part5.md:32`).
- What: both open on the final frame with the whole trail drawn: an orange ring and a fuzzy green one for the
  inspiral; overlapped polygons for the three wave rings. The inspiral's caption says "Press Play"; the wave
  rings' caption does not.
- Fix: open these two at the start, or draw only a short tail; add "Press Play" to `part5.md:34`.
- Severity: minor.

**P13. Flashes captions describe a circle that is not drawn.**
- Where: `part1/black-holes.md:149-151`.
- What: "Each flash would spread in a circle in still space. Here the whole circle is carried inward". The player
  draws twelve rays as a fan; no wavefront is drawn.
- Fix: "Each flash's twelve rays would end on a circle in still space; here their ends are carried inward".
- Severity: minor.

**P14. White-hole flashes: two greys.**
- Where: `part1/white-holes.md:90-91`.
- What: "the flow (grey arrows), while $g$ (dark arrows)". Mid-grey and dark grey arrows interleave over the whole
  plot and are hard to tell apart.
- Fix: draw $g$ in the green the static `outflow.svg` uses.
- Severity: minor.

**P15. Static graphs carry replay controls.**
- Where: the lunar-range, clocks, Mercury, periastron, residuals, own-space, energy and peeling players.
- What: Play, step and speed controls under a graph with nothing to play (several have an empty slider).
- Fix: hide the transport bar when a run has no time column, or embed these as images.
- Severity: minor.

**P16. Seams players: long legends cover the paths.**
- Where: `seams/crossing`, `seams/placement`, `seams/without`.
- What: eight to eleven legend lines of up to 60 characters cover the top-right quarter of the plot, including
  part of the 45° ray, at 800 px; more at the page's 740 px.
- Fix: collapse the legend by default on these three, since the captions give the colours, or shorten the names.
- Severity: minor.

### T. Tables

**T1. The scorecards.**
- Where: `part2/conclusion.md:31-43`, `part3/conclusion.md:30-41`, `part4/conclusion.md:30-41`.
- What: five or six columns of ticks, crosses and numbers. Blank means "not run", which is explained only in a
  parenthesised italic footnote, and the model that wins has blanks: in Part 3's card "One potential" is blank for
  the ball, the clocks and lunar ranging, directly above "Only one potential passes every test it was run on". Part
  4's second column is headed "… space curved". Units mix inside a row ("❌ 0.12 m" beside "✅ 0.0 mm";
  "measured: 2.8 ± 4.1 mm" in the row label). One Part 2 row has no verdict marks at all ("5.4% long").
- Why: these are the pages a returning reader goes to, and the tables the Prior Work page calls "the most
  distinctive part of this work".
- Fix: write "not run" in the cell (or "passes, by construction" where that is the truth); one unit per row; move
  each row's measured limit to its own column; spell out the Part 4 header; give the hollow-sphere row a mark or
  move it out.
- Severity: major.

**T2. Tables with more digits than message.**
- Where and what:
  - `part2/hollow-sphere.md:123-129`: nine-decimal seconds ("0.002845382") in five columns, three of them identical
    in every row. The point, that only "the flow's time across" differs, is one column in five.
  - `part1/tests/redshift.md:49-53`: two twelve-digit columns that are identical.
  - `part1/mechanics/newtonian.md:117`: a row of five identical values.
  - `part1/black-holes.md:109-126`: "Exact GR" repeats "Arrives" to the last digit in sixteen rows.
  - `part4/spinning-bodies.md:40-45`: two identical columns before the ratio.
- Fix: milliseconds or microseconds with four figures; replace a duplicated comparison column with "difference"
  or a single sentence ("each agrees with exact general relativity to …").
- Severity: minor each; the hollow-sphere one is the worst.

**T3. Tables whose headers do not say what the numbers are.**
- Where and what:
  - `part2/seams.md:212-215`: columns "The rule, across the jump" and "The rule, across the boundary"; cells
    "8–26 m", "the same", "2,500 km, kinks of 4.6 × 10⁻³ rad". Nothing says these are distances from general
    relativity's path. Row labels carry the logic in parentheses: "(the two times agree, up to a constant)",
    "(they don't)".
  - `part2/seams.md:76-82`: "Light, furthest from general relativity's path: 19–132 m". A range of what? (Two rays,
    from the player's legend.) The header "The constant (of $S$ at $g = 0$)" is hard to parse.
  - `part2/seams.md:280-285`: an unlabelled first column with blanks, and "Space lost through the volume". The
    sentence before it, "with the flow turned round the line through the bodies into three dimensions" (`:277-278`),
    needs a second reading.
  - `part1/tests/precession.md:56-60`: the step columns hold "simulated ÷ exact − 1", said only after the table;
    "Scaled down: 10,000" means by a factor of.
  - `part1/tests/bending.md:42` and `part1/tests/shapiro.md:24`: "At a third of the step" (of what quantity?).
  - `part4/moving-with-its-own-space.md:50`: header "Each body moving with its averaged space in".
  - `part4/moving-with-its-own-space.md:89-91`: a one-row table whose first header ("Ring nearest the body") does
    not describe its cell ("at every orbit, mass ratio and point tried").
  - `part4/each-body-in-the-others-flow.md:80-82`: a one-row table.
  - `appendix-b/one-time-or-many.md:19`: a 90-character first header, then "1 Jupiter radius | 10 | 100".
  - `appendix-b/two-checks.md:11-20`: "Scored out of 10" with no word on how.
- Fix: put the quantity and unit in the header; turn one-row tables into sentences; say what earns a 10.
- Severity: minor each; the first Seams table is major, since it carries that section's argument.

**T4. Tables that mix kinds of row or cell.**
- Where: `part2/curved-space.md:77-82` (metres in three rows, "(2.8 ± 4.1) mm" in the fourth, in a different
  column); `:99-104` ("positions to under 10 µas" in the middle column only); `part3/carrying-the-flow.md:55-58`
  ("Expected: (2.8 ± 4.1) mm" is the measurement's uncertainty, not an expectation, beside "1.8 × 10⁻⁸ m");
  `part1/rotating-black-holes.md:58-62` (third row is a different kind of thing, with "the same" and a blank);
  `part1/black-holes.md:188-193` ("2299.0 by its clock, 3831.6 of the flow's" in one cell);
  `part2/multiple-bodies.md:50-56` (sentences in the numeric columns of the last two rows).
- Fix: one unit per column; put the measurement in the caption line or its own row spanning the table.
- Severity: minor.

**T5. Prose in tables.**
- Where: `conclusion/from-outside.md:69-84` (cells of 40 to 60 words), `appendix-c/prior-work.md:10-21` (cells of
  up to 70 words), `conclusion/step-by-step.md:7-24` (five columns of clauses).
- Why: on a narrow screen each becomes a column of one-word lines; even on a wide one the eye cannot scan them.
- Fix: for the first two, a short list per step ("Brought in as … / From the flow? …"); keep the step-by-step table
  but cut it to four columns by moving "Where it comes from" to the paragraphs below, which repeat it.
- Severity: minor (major on a phone; I did not test that).

### W. Sentences and passages

Listed in page order. Only passages worth changing are here; most pages need nothing.

**W1. `part1/hypothesis.md:34-37`** (62 words). "So the gravitational time dilation of a clock in a gravity well is
exactly … – or, if the surrounding space were falling into the well, the speed a clock would need to 'swim against
the tide' just to stay where it is." This is the sentence the whole site hangs on. Fix: stop after "escape from the
well." Then: "Now suppose space itself is falling into the well at that speed. A clock holding still is then
swimming against the tide at exactly the escape speed." Minor.

**W2. `part1/mechanics/index.md:38-40`.** Postulate 3 states a rule and takes it back after a dash: "does not
change a particle's velocity $v$ – in the Newtonian version of the mechanics. In the relativistic one … crossing
between regions does turn $v$ a little." Fix: state it as two cases from the start. Minor.

**W3. `part1/mechanics/newtonian.md:14-23`.** "apparent velocity", "local velocity" and "gravitational velocity"
are used as names for $\mathbf v$, $\mathbf w$ and $\mathbf u$ without being introduced; the index page calls them
"velocity as seen by a distant observer", "relative to that space" and "velocity of space". Fix: one set of names.
Also `:112`: "with the moment the apple has fallen 10 m placed between the last two steps" (means interpolated),
and `:140`: the caption says "its second-order form" four lines before the text explains it. Minor.

**W4. `part1/mechanics/special-relativistic.md:41-44`.** Three "it"/"this" with different referents: "With
Newtonian addition this exactly cancels … With it, entering the first moving region slows its local velocity
slightly, and as it crosses further regions this becomes a rotation". Fix: name the subject each time ("With the
relativistic formula, the photon's velocity through space …"). Minor.

**W5. `part1/tests/bending.md:4-7`.** The page opens "Newtonian gravity also predicts" with nothing for "also" to
follow, and "he found it was only half the correct value" leaves "it" to be the 1911 value two clauses back. Minor.

**W6. `part1/tests/bending.md:33-37`.** "Special flow gives the full deflection, 99% of the observed 1.75″" raises
a question (why 99%?) and does not answer it (the run's $b$ is 7 × 10⁸ m, a little more than the Sun's radius).
Then: "light started off the axis where space is flowing in at $u$ has general relativity's impact parameter
$b/(1 + u/c)$, not $b$, so it passes a little closer than $b$ (by 4.4 parts in 10⁵, starting at 10 AU) and bends
that much more than $4GM/c^2b$." "Impact parameter" has not been defined. Fix: say why 1.74 is not 1.75; move the
subtlety to a note. Minor. Also `:62`: "(2.8 at 30 Schwarzschild radii, from 150 out on either side)" is cryptic.

**W7. `part1/tests/precession.md:35-38`.** "It is about the same angle an orbit at every scale (4 × 10⁻⁸ radians
at the coarsest step), which for Mercury's tiny precession is a large part. Because the error falls as the step
squared, two runs give the answer for no step at all". "It" is the step's error, last named a sentence earlier;
"the answer for no step at all" is extrapolation described too briefly to follow. Fix: "The step's error is about
the same angle each orbit … Since the error falls as the step squared, the results at two steps can be projected
to a step of zero". Also `:70-71`: "precesses about 20° an orbit – exact general relativity gives 19.5°" leaves the
reader wondering whether 20 and 19.5 disagree. Minor.

**W8. `part1/tests/shapiro.md:13-22`.** Two explanations are braided: "That is the two ends' clocks (below), not
the light: the speed of light is only a local limit. Light's local velocity $w$ is always $c$, but seen from a
distance it can be more or less than $c$, depending on whether it travels with or against the flow of space." The
first sentence says the 0.042 s is not the light; the next two describe the light going faster and slower. Also
`:13-15`: "the planets are placed where exact general relativity's light ray with that closest approach would take
it, so the two can be compared directly" ("it", "the two"). Fix: say first that in the flow's time the light does
take longer one way than the other; then that the difference is exactly the offset between the flow's time and
Schwarzschild's at the two ends; then that a round trip cannot see it. Major: this is where the page turns.

**W9. `part1/rotating-black-holes.md:38-41`.** "The twist and the shear go together, each needing the other, and
between them they keep a small falling frame moving with the things around it. The background the river flows
through is still flat, but in a subtler sense: the river's whole effect on a fish comes from the plain differences
in its velocity and twist from place to place, as if measured with an ordinary ruler." Neither sentence can be
pictured. Fix: cut to what the simulation uses: "Space at one moment is no longer flat. But the river's effect on
a fish still comes only from how its velocity and twist differ from place to place." Major. Also `:54`: "boosted
by the change in its velocity" ("its" is the river's).

**W10. `part1/white-holes.md:130-133`** (56 words, three numbers, two holes). Split after the semicolon. Minor.

**W11. `part2/hollow-sphere.md:54-57`.** "what the space inside the sphere is doing as it crosses … Inside, it
must move at the surface's escape speed … It must also move at the *same* speed throughout each part of its path".
"It" is the faller, then the space, then the space along the faller's path. Fix: repeat "space". And `:99-104`:
"Keeping both is what its velocity relative to a boundary at rest comes to." Fix: "For a boundary at rest, keeping
both is the same as keeping its velocity relative to the boundary." Minor.

**W12. `part2/seams.md:5-7`.** One sentence lists seven things the page will do. Fix: a list, which would also
serve as the page's contents. Minor.

**W13. `part2/seams.md:18-20`.** "With it, the model *is* general relativity … so a path's shape in space should
be general relativity's exactly, seam or no seam. That makes it the sharpest test". Two different "it". Minor.

**W14. `part2/seams.md:96-101`.** The paragraph that explains the rule: "Its energy is … and the flow's speed is
the same on both sides of the seam, so the energy keeps the size of $\mathbf v$; the flow's part along the seam is
the same on both sides too, so keeping the momentum along it keeps that part of $\mathbf v$." Fix: two numbered
steps (size of $\mathbf v$ from the energy; direction from the momentum along the seam), then the conclusion.
Major: the page calls itself the hardest, and this is its key step.

**W15. `part2/seams.md:108-110`.** "Two solar masses 200,000 km apart, at rest, so that the flow at the seam is
0.8% of the speed of light and any kink at the seam would be large." No verb. Also `:131-133`: "the one that
crosses is within a few times the one that doesn't" (the one what? within a few times what?). Also `:217-219`: a
chain of four fragments joined by semicolons. Also `:236-237`: two parenthesised sentences end the section.
Minor.

**W16. `part2/curved-space.md:28-29`.** "The cause is the Sun's potential. It goes into the speed of space round
the Earth as well as the Earth's own". Fix: "The Sun's potential adds to the speed of space round the Earth". And
`:62`: "Light sees why it works." And `:106`: "40 times what radio telescopes would see" (can detect). Minor.

**W17. `part3/carrying-the-flow.md:8-14`.** The distinction the page turns on, "The pattern is *taken along*, but
the space itself doesn't move with the Earth", is stated once, abstractly, before the figure. Then "a ball"
becomes "the balls" mid-paragraph, and the text's "100 km up … 145 s" becomes the player's "one Earth radius above
… 35 minutes" without a word. The table row "Clocks at rest on the Earth, one pulsing to another" (`:42`) is not
mentioned in the text. Fix: one sentence on the picture ("as if the Earth slid through still space, dragging only
the arrows with it"); say the player uses a higher drop so the paths can be seen. Minor.

**W18. `part3/carrying-the-flow.md:51-53, 57`.** "It is chosen so that the Earth's own flow is just its own, as if
the Sun weren't there." And "the accuracy of the flow's tables" (tables have not been mentioned). Minor.

**W19. `part3/curving-the-turning-flow.md:27-30`.** "Round the Sun they leave it with no spin, so their energy is
that constant, not zero, and space round the Sun falls a little slower than its escape speed … The Sun's space is
squeezed". "No spin" here means no angular momentum, on a site where spin means a body's rotation; "squeezed" is
not explained and is not what the graph shows (it shows slower). And `:49`: "The stretch is measured from the flow
relative to the body it belongs to, so that it is the same in every frame." Fix: "they leave the Sun moving
straight out"; "slowed" for "squeezed", or say what is squeezed. Major: this paragraph is the page's "why".

**W20. `part3/one-potential.md:17-27`.** The fit. "General relativity's Moon is then fitted to the model's: its
start is free, and its orbit is turned by a fraction $k$ of de Sitter's rate, also free." Then $k = 0$ is "turns as
general relativity's does" and $k = 1$ is "doesn't turn at all", which reads backwards for something called a
fraction of the rate. Then: "each model is run twice, with the speed of light as it is and a thousand times larger,
and the difference is added to Newton's Moon: any error in the model's Newtonian part cancels." Four passives hide
who fits what to what. Fix: three numbered steps, and define $k$ as "the share of de Sitter's turn the model's
Moon is *missing*". Major: every number in Part 3's scorecard for the Moon depends on reading this.

**W21. `part4/each-body-in-the-others-flow.md:19-22, 29-30`.** "Here it is tried anyway, because it is the
simplest way to leave a body's own flow out, and the tests of this part are a pair of comparable masses." And "it
agrees with general relativity together with the pulsar's other timing effects." Minor.

**W22. `part4/moving-with-its-own-space.md:57-63`.** "What the first row computes is general relativity's first
post-Newtonian spacetime, rearranged. … The change of time doesn't change the averaged motion, because the model's
time runs at the same rate as general relativity's at each body, so averaging in either gives the same pair. That
step is argued, not computed. The rows below it are computed in the model's own form." The reader cannot tell
which step is "that step", nor what "the same pair" is. This is the one place the page admits an argued step, so
it has to be the clearest paragraph on the page. Fix: "The first row is computed in general relativity's usual
time. That it also holds in the model's time is argued, not computed: [one sentence]. The other rows are computed
in the model's time." Major. Also `:84-87`: "On it, each body's space was measured the same way"; `:100`: "Further
out it grows … and close in it goes to zero" ("it" is the quantity in the caption above).

**W23. `part4/spinning-bodies.md:23-25` against `:61-63`.** First: "space is flat, as in Part 1: for one body at
rest, the model's curved space and corrections reduce to Part 1's flat river in other coordinates." Later: "here
the swirl is the moving potential the many-body model already has, and once space may be curved the twist isn't
needed as a separate rule." Is space flat or curved in this run? Fix: say once, plainly, what the run uses. And
`:66-67`: "Einstein's equations require the curl to have no curl of its own, which this swirl's hasn't". Minor;
confidence medium that the two statements are consistent and only read as a clash.

**W24. `appendix-a/simulator.md:235`.** "Three kinds of check keep the engine honest:" is followed by four
bullets. Minor.

### C. Captions and alt text

**C1. Static diagrams have no captions.**
- Where: all 52 images, e.g. `part2/curved-space.md:13`, `part2/seams.md:28`.
- What: each is `![long alt text](file.svg)` and nothing else. About half have a sentence inside the drawing; the
  rest (`vectors`, `steps`, `fourclocks`, `seamwhy`, `seamlevels`, `seamrule`, `seamframes`, `potentialflow`,
  `watershed`, `othersflow`, `movingbodies`, `onepotential`, `carrying`, `funnel`) have only a legend. The alt text
  is a careful description, and in places holds content a sighted reader never gets: `lunarranging.svg`'s alt is
  the only statement that the seam "crosses the Moon's orbit about 60 degrees either side of the Sun's direction;
  on the Sun's side of it … the range comes out shorter" (see P2).
- Why: the brief asks whether captions say what to look for. For diagrams there is nothing to ask it of. Players
  all have an italic caption, so the page's two kinds of figure are treated differently.
- Fix: give each diagram a one-line italic caption in the players' style, saying what to notice. The alt texts are
  a ready source.
- Severity: major, as a gap; each instance is small.

**C2. Alt text.** Every image has it; none is empty or a file name; lengths run from about 150 to 743 characters.
They describe what is drawn, in order, with the numbers. This is well done. Three notes:
- `bounce.svg`: the alt describes the intended picture, not the drawn one (F1).
- `shelloptions.svg` (743) and `classes.svg` (705) are long for alt text; a screen reader cannot pause inside
  them. A short alt plus a caption or a "described in the text below" would serve better.
- The players are `<iframe>`s with a `title`, which is right, but the canvas inside has no text alternative, so
  for a reader who cannot see, the italic caption is all there is. Several captions give colours and axes only
  (`part2/curved-space.md:21`, `part2/seams.md:141`, `part4/each-body-in-the-others-flow.md:67`). Add the result:
  "… the two lie on top of each other".

**C3. Player captions that do not say what to look for.**
- `part2/curved-space.md:21`: axes only (see P2).
- `part2/hollow-sphere.md:119-120`: says all four pass through; does not say why four lines fan out afterwards
  (they differ in the flow's time across, as the table shows).
- `part2/seams.md:141`: "An orbit round both bodies: the model, space curved (blue), and general relativity
  (dashed)." Add that the dashed line cannot be seen because it lies under the blue.
- `part4/moving-with-its-own-space.md:95-97`: explains the log axes; does not say the thing to see is that all
  four lines fall towards 10⁻⁸ as the ring shrinks.
- Severity: minor each.

**C4. Verdict before evidence.**
- Where: `part1/tests/bending.md:55-57`, `precession.md:65-67`, `shapiro.md:75-77`.
- What: "**Test — passed**" stands above the player on each page, so the player reads as an afterthought.
- Fix: move the verdict below the player and its caption.
- Severity: minor.

---

## Checklist: static diagrams

"Shows it" = shows what the alt text and the surrounding text say. All have alt text. None has a visible caption
(C1).

| Figure | Page | Shows it | Legible | Note |
| --- | --- | --- | --- | --- |
| `part1/images/spacefall.svg` | Hypothesis | yes | yes | arrow touches caption line (F6) |
| `mechanics/images/ants.svg` | Mechanics | yes | yes | |
| `mechanics/images/vectors.svg` | Mechanics | yes | yes | |
| `mechanics/images/steps.svg` | Newtonian | yes | yes | |
| `mechanics/images/apple.svg` | Newtonian | yes | mostly | labels over arrows (F6) |
| `mechanics/images/parallel.svg` | Special Relativistic | yes | mostly | "particle" on the box edge (F6) |
| `mechanics/images/regions.svg` | Special Relativistic | yes | yes | |
| `mechanics/images/fourclocks.svg` | The Four Clocks | yes | no | colours and overprinted labels (F3) |
| `tests/images/redshift.svg` | Redshift | partly | yes | labels contradict the text's argument (F2) |
| `tests/images/bending.svg` | Bending | yes | mostly | $b$ line through "Sun" (F6) |
| `tests/images/precession.svg` | Precession | yes | yes | |
| `tests/images/shapiro.svg` | Shapiro | yes | yes | |
| `part1/images/funnel.svg` | Black Holes | yes | yes | |
| `part1/images/falling.svg` | Black Holes | yes | mostly | horizon label on the dot (F6) |
| `part1/images/spacetime.svg` | Black Holes | yes | yes | colours swap on the next page (F4) |
| `part1/images/twister.svg` | Rotating Black Holes | yes | mostly | "from above its equator" (F7); arcs cross arrows |
| `part1/images/bounce.svg` | White Holes | **no** | yes | mirror, not reversal (F1) |
| `part1/images/reverse.svg` | White Holes | yes | yes | |
| `part1/images/outflow.svg` | White Holes | yes | mostly | horizon label on the dot; only four small $g$ arrows |
| `part1/images/whitetime.svg` | White Holes | yes | mostly | colours swapped; "horizon" overprinted (F4) |
| `part2/images/twobodies.svg` | The Two Body Problem | yes | yes | |
| `part2/images/hollowsphere.svg` | Hollow Sphere | yes | mostly | two labels overprinted (F6) |
| `part2/images/shelloptions.svg` | Hollow Sphere | yes | yes | alt is 743 characters (C2) |
| `part2/images/potentialflow.svg` | Potential Flow | yes | yes | seam red here, black elsewhere (F5) |
| `part2/images/watershed.svg` | Potential Flow | yes | yes | |
| `part2/images/seamwhy.svg` | Seams | yes | yes | |
| `part2/images/seamprofile.svg` | Seams | yes | yes | constant called $c$ (S2) |
| `part2/images/seamlevels.svg` | Seams | yes | yes | "engine's", "saddle", $c$ (S2, S3) |
| `part2/images/seamrule.svg` | Seams | yes | mostly | "kink" under the arrowhead (F6); "GR" |
| `part2/images/seamframes.svg` | Seams | yes | yes | red here, orange in the player |
| `part2/images/seamfold.svg` | Seams | yes | yes | |
| `part2/images/lunarranging.svg` | Curved Space | yes | yes | prints the results (F9); alt explains what the text does not (P2) |
| `part2/images/stretched.svg` | Curved Space | yes | mostly | key label struck through (F6) |
| `part2/images/jupiterlight.svg` | Curved Space | yes | yes | prints the results (F9) |
| `part2/images/threebodies.svg` | Multiple Bodies | yes | yes | |
| `part3/images/movingbodies.svg` | Dynamic Models | yes | yes | |
| `part3/images/carrying.svg` | Carrying the Flow | yes | mostly | labels over arrows (F6) |
| `part3/images/grazing.svg` | Curving the Turning Flow | yes | yes | |
| `part3/images/squeeze.svg` | Curving the Turning Flow | yes | mostly | label struck through (F6); shows "slower", text says "squeezed" (W19) |
| `part3/images/desitter.svg` | One Potential | yes | yes | prints the result |
| `part3/images/jupiterrays.svg` | One Potential | yes | mostly | label at the margin (F6) |
| `part3/images/onepotential.svg` | One Potential | yes | yes | |
| `part4/images/selfmoving.svg` | Bodies Moved by the Flow | yes | yes | |
| `part4/images/othersflow.svg` | Each Body in the Others' Flow | yes | yes | |
| `part4/images/ownspace.svg` | Moving With Its Own Space | yes | mostly | $v$ covered (F6) |
| `part4/images/spinswirl.svg` | Spinning Bodies | yes | mostly | swirl exaggerated, not said (F8) |
| `part6/images/dumbhole.svg` | Part 6 | yes | mostly | symbol on the wall (F6) |
| `part6/images/peeling.svg` | Part 6 | yes | yes | stray tick (F6) |
| `part6/images/pairs.svg` | Part 6 | yes | yes | |
| `appendix-a/images/pipeline.svg` | Appendix A | yes | yes | |
| `appendix-a/images/classes.svg` | The Simulator | yes | mostly | "wraps" cut (F6); alt 705 characters |
| `appendix-a/images/midpoint.svg` | The Simulator | yes | mostly | label crossed (F6) |

## Checklist: players

All rendered in the built site's player at 800 × 600, opening state only (Play not pressed). "Point without
explanation" = would a reader who has read the paragraph above, but not the caption, see the point.

| Player (run) | Page | Matches caption and text | Labels, legend, colours | Point without explanation | Note |
| --- | --- | --- | --- | --- | --- |
| `newtonianFlow/newtonian_apple` | Newtonian | yes | file-name legend | yes | P6 |
| `newtonianFlow/newtonian_orbit` | Newtonian | yes | file names; axes `1e7` m | yes | P6 |
| `specialFlow/special_regions` | Special Relativistic | yes | file names | yes | |
| `redshift/redshift_star` | Redshift | yes | no legend; fine with caption | partly | shows equal spacing; the clocks' difference is in the caption only |
| `part1/part1_bending` | Bending | yes | file names, ten entries | yes | P6 |
| `mercuryCentury/mercuryCentury` | Precession | yes | file names | yes | |
| `strongOrbit/orbit` | Precession | yes | Newton in the orbit's blue | partly | P10; caption cites a menu the player lacks (P5) |
| `part1/part1_radar` | Shapiro | yes | one line, nothing marked | no | P9 |
| `blackHoles/blackHoles_fall` | Black Holes, White Holes | yes | no legend; fine | yes | |
| `blackHoles/blackHoles_flashes` | Black Holes | mostly | no legend; fine | yes | "circle" not drawn (P13) |
| `blackHoles/blackHoles_probe` | Black Holes | yes | no legend; fine | yes | |
| `kerrPaths/kerrPaths_orbits` | Rotating Black Holes | partly | "grey" is near black; keys cover corners | **no** | P7; markers not visible, zoom not possible (P5) |
| `kerrPaths/kerrPaths_light` | Rotating Black Holes | yes | legend in $M$, text in $r_s$ | yes | P6 |
| `whiteHoles/whiteHoles_flashes` | White Holes | yes | two greys | partly | P14 |
| `whiteHoles/whiteHoles_fall` | White Holes | yes | no legend; fine | yes | pair sits side by side at 320 px each; fine |
| `hollowSphere/hollowSphere_smooth` | Hollow Sphere | **no** | no legend; B and D hidden | no | P4 |
| `hollowSphere/hollowSphere_boundary` | Hollow Sphere | yes | no legend; lines not identified | partly | P4, C3 |
| `twoBodyTests/twoBodyTests_bothHoles` | Potential Flow | yes | twelve file names | yes | busy but readable |
| `multiBodyClocks/multiBody_clocks` | Potential Flow | yes | y-axis "rate_ppb (m)"; no legend | yes | P1; orange and yellow coincide, as the caption says |
| `multiBodyPN/multiBody_lunar` | Curved Space | **no** | "D (m)", "range_m (m)" | no | P1, P2 |
| `lapseTwoBodies/lapseTwoBodies_lunar` | Curved Space | partly | same wrong labels; file names | partly | P1, P2: the fix is plain to see, the notch is not explained |
| `seams/placement` | Seams | yes | good names; long legend | yes | P16 |
| `seams/crossing` | Seams | yes | good names; legend covers a ray | yes | P16 |
| `seams/orbit` | Seams | yes | good | yes | C3 |
| `seams/orbitEnergy` | Seams | yes | good | partly | P11 |
| `seams/without` | Seams | yes | good | yes | the clearest player on the site |
| `seams/moving` | Seams | yes | good | yes | |
| `seams/observers` | Seams | mostly | no legend; fine | yes | paths meet at the seam and stop; caption says "cross" |
| `threeBodies/threeBodies` | Multiple Bodies | yes | no legend; five colours as captioned | partly | busy |
| `movingBodies/multiBody_moving` | Carrying the Flow | yes | good | yes | caption cites a menu the player lacks (P5) |
| `turningEikonal/turning_paths` | Curving the Turning Flow | **no** | no legend; axes `1e11` m | no | P3 |
| `lapseMoonResiduals/lapseMoon_residuals` | One Potential | yes | good | yes | |
| `carriedBodies/binary_periastron` | Each Body in the Others' Flow | yes | good | yes | |
| `carriedBodies/binary_centre` | Each Body in the Others' Flow | yes | good | yes | add a mark at the origin |
| `eccentricBodies/ownSpace` | Moving With Its Own Space | yes | good; log ticks as −8 … −3 | partly | C3 |
| `frameDragging/frameDragging` | Spinning Bodies | yes | good; axes in AU, text in $M$ | yes | P6 |
| `gravWave/gravWave` | Part 5 | yes | file names | no, until played | P12 |
| `binaryWaves/binaryWaves` | Part 5 | yes | `body1`, `body2`, `ring` | no, until played | P12; caption does say Press Play |
| `binaryOutgoing/binaryOutgoing` | Part 5 | yes | `ring_1l_0deg` …; key says "the stars' flow" over a strain map | yes | |
| `horizonPeeling/horizonPeeling` | Part 6 | yes | no legend; fine | yes | caption is a model: says what to look for |
| `curlRegions/part1_regions` | The Step and the Geodesic | yes | good | yes | |

## For other areas

- **Areas 4 and 5.** `appendix-b/step-and-geodesic.md` shows that for the flow of
  `part1/mechanics/special-relativistic.md:39-56` (space flowing down, faster to the right) the true path is not
  the curved one the main page presents as the result of "Thomas precession": the geodesic keeps its velocity
  through space and is simply carried down. The main page gives no hint of this. I only read it; I did not check
  the physics.
- **Areas 4 and 5.** The 0.41 m notch in the flat-space lunar range (P2) is three times the "0.12 m" the Part 2
  scorecard gives for that model. The 0.12 m is the cos D component. Whether a cosine fit is the fair summary of a
  curve with a cliff in it is a question for the claims review.
- **Area 9.** S6 (Results page), and the phone-width behaviour of T1 and T5.

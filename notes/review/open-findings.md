# What is still open from the review

An audit of the review's area files against the pages and code as they stand on branch `review-fixes` at commit
`d15933c`, on 28 November 2026, after the summary's fifteen fixes.

## Since the audit

Settled and committed on 28 November, after this list was written: findings 1, 2, 3, 4, 6, 8, 9, 10, 14, 15, 16, 17,
19, 20, 22, 23 and 24 of the major list, with tests for lunar ranging's Sun term and the seam rule (11) and a quick
argument for the five long studies (12). Findings 5, 7 and 18 were already fixed when the audit was made. Finding 21
(phone layouts) is left as it is by choice. Finding 13 is settled too: a binary worked out in the model's own time, on any orbit, an eccentric binary followed
as an orbit, and light past the Sun with the corrections (`studies/binary_model_time.py`, `binary_any_orbit.py`,
`binary_centre.py`, `binary_eccentric_orbit.py`; outputs in `notes/review/scratch/audit28/`). Not done under 13: a
binary stepped through the flow itself, and a falling pair for the Nordtvedt effect. Finding 11's remainder is settled as well: `tests/test_published.py` now holds the Moon's quick case, the binary's
1.166 and 1.333, the Hulse–Taylor rate, a binary's wave from the wave equation and fast particles in a wave, which
between them run `FreeFallTurning`, `CarriedBodies`, the fourth-order step, `engine/radiation.py`,
`engine/wave_source.py` and `WaveSpacetime`. The Moon's 90-day figure, −0.009, is still held by no test (about an
hour), and `FreeFallPN` is still run by no test. Nothing else is left open on the major list. The minor findings below are
as the audit left them, except where one of the fixes above happened to settle them.

## How this was checked

- Every finding in files `01` to `09` was read. Each was checked against the current page or code by reading the
  place it names, or by searching for the words it quotes.
- Nothing was rerun, and no page, diagram or player was looked at as rendered. A finding about how a diagram or
  player looks is listed as "not rechecked" unless a fix is known to have redrawn or republished it. Only four
  diagrams have changed since the review (`bounce`, `carried`, `passing`, `seamprofile`).
- "Open" means the words or code the finding objected to are still there, or the thing it asked for is not. It does
  not mean the finding is right. Where a later fix may have changed the facts behind a finding, that is said.

## In short

| Area | Fixed by the fifteen fixes | Still open, major | Still open, minor |
| --- | --- | --- | --- |
| 1. Reading level | 4 of 13 | 3 | about 35 small points |
| 2. Readability (diagrams, players, tables, sentences) | 5 | 9 | about 60 small points |
| 3. Flow of the argument | 7 of 16 | 3 | 6 |
| 4. Every claim | 23 | 8 | about 45 |
| 5. Every test | 11 | 2 | 16, and 6 tests never run |
| 6. Code, tests and structure | 6 | 3 | about 45 |
| 7. References | the entries and citations | 0 | 5 |
| 8. Prior work | all the findings but the small ones | 0 | 6 |
| 9. Anything else | 9 | 5 | about 30 |

The counts of small points are approximate, because several findings are lists.

## Open and major, ranked

### A. Statements that are wrong or say more than was shown

1. **Black Holes: light "at only 0.23c relative to someone holding still".** `docs/part1/black-holes.md:75`. Someone
   holding still measures the light passing at $c$; 0.23c is its speed in the flow's coordinates. (4a, 7)
2. **"The Moon hardly needed it."** `docs/part4/moving-with-its-own-space.md:71`, `docs/part4/conclusion.md:22`. The
   review found a project log where the Moon without the moving potentials loses most of its turn. One Potential
   now says the three corrections together "take the Moon test from 98 km to 2.7 cm", which sits badly with "hardly
   needed". Needs the Moon run with only that correction removed. (4b, 3)
3. **"For light those corrections are too small to matter."** `docs/part3/one-potential.md:90`. No run compares light
   with and without them. (4b, 6)
4. **Off circles: the check is at Newton's order and is close to true by how the flow is built.**
   `docs/part4/moving-with-its-own-space.md:102` still says "on any orbit". The page does not say the eccentric flow
   has no first post-Newtonian corrections, that it is launched evenly in every direction about each body, or that
   7 to 25% of the plane is reached only by paths that have crossed. The rule the algebra uses (a regularized
   geodesic) is also not the averaged-velocity rule the page states. (4b, 7; 5b, F5; 9, H2)
5. *Withdrawn: already fixed.* `docs/part5.md:123` now says "The model takes the reaction's potential from general
   relativity. It is not derived from the flow." The audit's search missed it. (4c, C6)
6. **Redshift: the 13-digit agreement is the same formula on both sides.** `docs/part1/tests/redshift.md:58`. What the
   run checks is that pulses arrive as far apart as they were sent. (4a, 8; 5a, F9)
7. *Withdrawn: already fixed on the page.* `docs/part1/rotating-black-holes.md:64` now says the two figures are the
   simulation's step error. Still open in the code: `KerrFlowCalculator` converges at first order. (5a, F8; 6a, F2)
8. **Two Appendix B tables have no source.** `docs/appendix-b/one-time-or-many.md:22` ("+1,757,180 | +1,606,733 |
   +106,274" and the "17″" toy model), and `docs/appendix-b/two-checks.md:11` ("Scored out of 10", with no rule and
   scores the logs do not support). (4c, C13 and C14)
9. **Ticks beside "argued".** `docs/part4/conclusion.md:34-35` still shows "✅ argued" for the pair's centre and
   Nordtvedt's η. (9, H6)
10. **"Light past Jupiter … which general relativity makes 0.25 µas."** `docs/part2/conclusion.md:43` and the table at
    `docs/part2/curved-space.md:119-120`. The review found the sub-microarcsecond figures were the step's error. The
    Jupiter fix (`fc4c8db`) reran the test with converged rays for Part 3; whether these Part 2 figures are now
    converged was not rechecked. (5a, F12)

### B. Evidence that is missing

11. **No automated check on most headline results.** The fixes added a guard on the circular binary and pinned five
    short studies. Still unguarded: the Moon's $k$ and what is left (`lapse_moon.py`), the binary's 1.166 and 1.333
    (`carried_bodies.py`), the Hulse–Taylor rate, lunar ranging's Sun term, and the seam rule against general
    relativity. Still untouched by any test: `engine/radiation.py`, `engine/wave_source.py`, `FreeFallTurning`,
    `FreeFallPN`, `CarriedBodies`, `WaveSpacetime` and the fourth-order step. (6b, top finding 1)
12. **The long studies have no quick mode.** `lapse_moon.py` as the page runs it takes about an hour; `de_sitter.py`,
    `lunar_orbit.py`, `eccentric_flow.py` and `flow_field_equations.py` take 50 minutes to 2 hours. None can
    reproduce a quoted number quickly. (6b, top finding 2)
13. **Tests a referee would ask for, none run.** A binary computed in the model's own time; an eccentric binary run
    as an orbit through the engine; frame dragging off the plane; light bending and the Shapiro delay with the
    corrections in; the reaction carried by the flow for comparable masses. No page says plainly that the model is
    not defined beyond the first post-Newtonian order for several bodies. (5b, missing tests; 9, R2 and R3)

### C. How it reads

14. **"Order" is used in three senses and never given a size.** No page says that each step beyond Newton is smaller
    by about $v^2/c^2$. (1, F6)
15. **What Comes From Outside** is still the hardest page, in the Conclusion, with no reader's note, and it is where
    three studies are first met. (1, F5; 3, F5)
16. **The scorecards** still use a blank for "not run", explained only in a footnote, and mix units within a row.
    (2, T1)
17. **The lunar-range player shows a 40 cm notch where the Moon crosses the seam; the text speaks only of 11 cm.**
    `docs/part2/curved-space.md:19-26`. (2, P2)
18. *Withdrawn: already fixed.* The published paths were redrawn in `54be6c7`. Each of the Sun's paths now reaches
    0.667 AU and turns back, as the caption says. The audit measured them wrongly. (2, P3)
19. **Captions send the reader to controls the embedded player lacks** (zoom, a View menu, a Background menu).
    (2, P5)
20. **No diagram has a visible caption.** All 52 have alt text only. (2, C1)
21. **On a phone**, the step-by-step table is three screens tall and scrolls sideways, and the seam players' legends
    cover the paths. (9, L1 and L4)
22. **Each Body in the Others' Flow "goes back to" a flow Part 3 did not build**, and quotes a Moon figure
    ($k = +0.47$) that is on no Part 3 page. (3, F6)
23. **Part 3 uses $J$ a page before the equation that defines it**, and spends a whole page on a model it then
    discards. Part 1 is 14,000 words on known physics while the pages carrying the site's own claim are the
    shortest. (3, F7 and F8)
24. **Passages rated major that are unchanged:** the Shapiro page's turn (`shapiro.md:13-22`), Rotating Black Holes
    on shear (`:38-40`), the seam rule's key paragraph (`seams.md:70`), Curving the Turning Flow's "why" (`:28`),
    and the Moon fit (`one-potential.md:18-25`). (2, W8, W9, W14, W19, W20)

## Open and minor, by area

### 1. Reading level

- Part 5 has no reader's note, and its derivation of the wave equation is still in the main text.
- Bernoulli's equation on One Potential now uses $S$, but what $\partial S/\partial t$ and $J$ mean is not put in
  words.
- Deriving Curved Space has no "In words" section, and $ds^2$ is never said in words.
- Terms used without explanation: eikonal and Hamilton–Jacobi (`potential-flow.md:31`); "momentum constraint"
  (`spinning-bodies.md:28`); Raychaudhuri, the Hamiltonian constraint and Burke–Thorne in the step-by-step table;
  $\oplus$ (`special-relativistic.md:33`); $r_s$ at `hypothesis.md:31`; impact parameter (`bending.md:35`); boost;
  "pipeline" (`one-potential.md:26`); eccentricity; PPN (`clocks.md:25`); Crocco's theorem, vorticity, $B$ and
  $\mathbf w_m$ (`flows-with-curl.md:8`).
- No page says the simulations are in two dimensions until Part 5.
- Small things: "fungible"; "apsides" (`precession.md:71`); $k_B$ and $\hbar$ unnamed (`part6/index.md:28`); "the
  flow's tables" (`carrying-the-flow.md:57`); nine-decimal times on Hollow Sphere; no note on what a
  milliarcsecond is; Appendix B's introduction does not say its pages are harder.

### 2. Readability

- **Text, checked:** "The engine is planar" (`spinning-bodies.md:80`, `step-by-step.md:128`) and "the engine's seam"
  in an alt text; "the arithmetic" for step error; the caption sentence about green arcs that does not parse
  (`rotating-black-holes.md:77`); "seen from above its equator"; the swirl diagram not marked as exaggerated; "Test
  — passed" above the player on three pages; "Three kinds of check" followed by four (`simulator.md:235`); the
  flashes caption describing a circle that is not drawn.
- **Players, not rechecked:** the hollow-sphere player hides two of its four results (rated major); the Kerr orbits
  player is a tangle (rated major; another session has since republished that run); older players label lines
  with file names and axes in metres; the placeholder text shown while a player loads; static graphs carry replay
  controls; six smaller points.
- **Diagrams, not rechecked:** `redshift.svg` shows the light stretched in transit where the text says the clocks
  differ; `fourclocks.svg` breaks the colour code; `spacetime.svg` and `whitetime.svg` swap colours; the seam is
  drawn three ways; sixteen small overprints; four figures print results before the page reaches them.
- **Tables:** more digits than message in five tables; headers that do not say what the numbers are in ten; mixed
  rows in six; long prose in three.
- **Sentences:** nineteen passages rated minor, W1 to W24 less those above.

### 3. Flow

- Pages that do not lead to the next: eleven places, including no link from Part 2's conclusion to Part 3 and no
  link from Part 6 to the Conclusion. Part 6 is not announced and does not say it needs only Part 1.
- Multiple Bodies sits after Curved Space's hand-off to Part 3, and its note on "eikonal" comes four pages after
  the word.
- Part 2's scorecard has six figures for the two rejected rules (74 m/s², 0.54 m/s², 1.07 m, 0.60 m, 6,400 µas,
  760 µas) that are on no other page and name no study.
- Duplication: Gullstrand and Painlevé named six times before Part 1's conclusion says "we have rediscovered" them;
  the step-by-step page repeats Spinning Bodies' table.

### 4. Claims

- **Part 1:** "69 µs a day" is a swing of ±69 µs (`potential-flow.md:106`, `part2/conclusion.md:34`); Shapiro's
  second table is at a third of the step, unsaid, and "tenfold" is four to twelve times; Mercury's 43.01″ against
  the accepted 42.98″ is not explained, and the Sun's mass has been corrected since, so the figure may now be
  stale; "about 15 minutes" for 16.6; "a hair seen from a kilometre"; "4.5% short" for 4.3%; "never: reaches the
  centre at" for a run that stops at 0.05 $r_s$; "as anything short of general relativity does"; Gullstrand and
  Painlevé "each noticed" a flow; "In 1915".
- **Part 2:** "27 times" (the raw 11 cm) beside a table and scorecard that use 0.12 m, and "fails by 11 cm" on the
  step-by-step page; "For a single body, this curved space is flat space in other coordinates" holds only to first
  order; "exactly 1" and "Nothing is chosen" on Deriving Curved Space; the 0.7 to 2 km left with a moving body
  "wasn't chased"; the scorecard's 0.54 m/s² is the space's acceleration, and a dropped apple still falls at $g$.
- **Parts 3 and 4:** "general relativity for bodies on given paths" without the order (`part4/conclusion.md:6`);
  "Curving space doubles every error" (the centre goes from 0.17 to 0.18); the turning flow "passes lunar laser
  ranging" where only the Sun term with a held mirror is run; `lapse_moving.py` prints 0.0200 mas for Cassini
  where the pages say 0.01; the binary's 1.166 and 1.333 rest on an extrapolation; "Half the difference is the
  part that comes from the spin" (it is the part odd in the spin, and the even part is not compared); "All three
  tests show it, growing with how alike the masses are"; the carried flow's cost for light is not linked; the
  ball "falls 100.6 km" from 100 km up; "by the same amount at every distance".
- **Parts 5 and 6 and the appendices:** "held exactly" for the wave (to first order in the strain); the inspiral
  player "from 150 km" shows the last 0.4 s, which starts near 103 km; Part 6 quotes 0.49997 where its table uses
  a mean; its power column comes from no study; Appendix A's index says every number comes from a simulation, that
  the code needs only numpy, that the numbers come from `summary.log` files, and that the tests take about 20
  seconds (the review timed 137); `simulator.md:207` says "GR's 1.75 at this distance" for 1.741; Clocks says
  "Every member of the family is the same spacetime"; Each Body Separately says the orbit's turning "is exact for
  any mass ratio" and gives η = −1 with no log; `frame_dragging.py` prints "step 4.3" for step 4.2;
  `horizon_peeling.py` opens "a hunch, not for the docs".
- **Code lines:** Part 2's conclusion, The Two Body Problem, Deriving Curved Space and the two mechanics pages have
  none; Bending and Shapiro do not name `part1_examples.py`; Part 5's line leaves out `grav_wave.py` and
  `binary_outgoing.py`; no code line gives the arguments the published numbers need; the seam studies' summaries
  and the Mercury step log are not published.

### 5. Tests

- Part 2's lunar test is a two-way light time to a held mirror. It fixes the stretch but cannot see the flow's
  direction, and no orbit is run until Part 3. The page and scorecard do not say so.
- The clocks test on Potential Flow passes by construction, which the page does not say.
- The seam's crossing rule is an exact identity between two ways of setting clocks; the page still argues it from
  residuals. The seam is the eikonal equation's first-arrival solution, which is not named.
- The comparator `PostNewtonian` differs from the page's metric for bodies at rest by a cross term between the
  bodies, worth 1 to 4 km in the particle comparisons; no page says so. The exact re-slicing was not added to
  `seam_crossing.py`.
- White Holes does not say what the faller meets after 2324.0 s; Hollow Sphere calls a first-order failure "a small
  additional complication"; Potential Flow's "within 0.0005°" is the step's error with no halving shown; the
  moving-boundary test crosses once and its inside is general relativity re-timed, not the model.
- One Potential does not say the Jupiter test cannot see the moving potentials; "the one place the model's flow has
  curl" (`spinning-bodies.md:73`) leaves out moving bodies' potentials; Cassini's "2 parts in 10⁵" and "0.01 mas"
  differ by two.

### 6. Code

- **Engine:** light on adaptive steps does not converge as the step squared, which matters where a light result is
  "taken to zero step"; `exact.py`'s `kerrPrecessionExact` is 33% out for a weak field with no warning;
  `flowForce` has a floor of 10⁻¹⁰ of the force, and the Models page does not say lunar-precision runs need
  `MetricCalculator`; `gravity()` and `run.py`'s `nearest(p.pos)` take bodies at $t = 0$; `NewtonianCalculator`'s
  step is first order, unsaid; a fixed-step run stops up to a step short; an environment variable changes
  `split.py`'s physics with no record.
- **Structure:** helpers live inside studies (`two_body_escapes.py` is imported by 30 others); the speed of light
  is patched three ways; nine orphaned studies; nothing records the commit or versions a run was made with.
- **Published runs:** the bending and radar players were made before the momentum step became the default and no
  longer reproduce exactly; the Mercury log calls the Sun a white hole; five published files that nothing points
  at; `curlRegions` appears in no study.
- **Scripts:** `publish_run.py` removes paths only from the config; a mistyped diagram name does nothing; a
  zero-length arrow divides by zero; `convert_backgrounds.py` deletes frames even when the log was not rewritten.
- **Viewer:** dropping several files keeps only the first; one empty csv aborts a run; quoted commas split; the
  replay rescans every row on every frame; `?run=` accepts any URL.

### 7 and 8. References and prior work

- Page numbers for Lense and Thirring (1918) and for Painlevé and Gullstrand are unchecked; the 19.2 mas a year has
  no source; scorecard cells are uncited; one citation style is not applied everywhere; four new entries lack
  journal details.
- Prior Work: Kirkwood (1953, 1954) and Nurowski, Schücking and Trautman (1999) could not be read; Einstein-æther
  theory and the fluid analogues are not mentioned; "What looks new" still uses "slicing" unexplained; the table
  has no journal references; the catalogue bullet does not name the rules proposed elsewhere.

### 9. Anything else

- "The same flow": the step-by-step page's row for step 2.2 still adds only the stretch, where the code also slows
  the flow at that step. Part 2's conclusion now says "only very slightly slower".
- Symbols still used two ways: $k$, $J$, $N$ and $M$, $a$, $\gamma$, $t$ and $T$, $D$. The hover text covers some.
- Names for one thing: the model, the model's time, the particle's velocities, "lunar ranging" and "lunar laser
  ranging", "four classic tests" and "four classical tests", two kinds of dash.
- Sentences that state the flow as fact: "one physical idea added" (`part1/conclusion.md:40`); "There is no
  preferred frame of reference" (`four-clocks.md:20`), where the flow's time is a preferred setting of clocks.
- The scorecards quote a measurement's precision beside a difference from general relativity in a set-up the
  measurement did not make.
- Long equations on Deriving Curved Space run off a phone's screen; three pages load 4 to 8 MB of player data.

## Fixed, for the record

Reading level F1 to F4. Readability F1, P1, S1, S2, S6. Flow F1 to F4, F12, F15, and the constraint check in F5.
Claims 4a: 1, 2, 4, 5, 6. Claims 4b: 1, 2, 5, 8, most of 4 and 14. Claims 4c: C1 to C5, C8 to C12, C16. Tests 5a:
F1. Tests 5b: F1 to F4, most of F6 to F8. Code 6a: F1. Code 6b: the publish script's deletion, the binary guard,
the pinned studies, the results rows. Area 9: B2, B5, T1, H1, H3, H5, H7, H8, and η in T2.

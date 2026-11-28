# Area 4a: every claim, Parts 1 and 2

Reviewer scope: every page under `docs/part1/` and `docs/part2/` (23 pages). The full list of 263 claims is in
`notes/review/claims-a.csv`: 219 supported, 28 overstated, 12 unsupported, 4 contradicted; 81 checked by rerunning
something, 182 by reading logs and code or by my own calculation. Scratch scripts and rerun output are in
`notes/review/scratch/area4a/`.

## Top findings (most severe first)

1. **A table row with no run behind it** (`curved-space.md:124`, repeated on the Part 2 scorecard): "Stretched across
   the flow by u²/c²: 0.000592850 s, 0.27% longer". No study runs this case. Major.
2. **The hollow sphere's "7 parts in 10⁸" is not reproducible as the study stands** (`curved-space.md:129`). The study
   has a 120-second wall-clock limit and writes no log; on the review machine every curved run hit the limit. Major
   (unverified, not shown wrong).
3. **The seam energy table has no source** (`seams.md:153-161`), and its one traceable cell disagrees with the log
   (3.5 against 3.0 × 10⁻¹⁰). Major.
4. **"Where the seam is put makes no difference to any path"** (`seams.md:85`, `294`, `326`; `conclusion.md:56`) is
   stronger than the run: the distance from general relativity's path changes steadily with the seam's position, 132 m
   to 20 m. Major (overclaim).
5. **The three-body fall's separation is put down to relativity without a test** (`multiple-bodies.md:60-62`). Major.
6. **"By less than a micrometre"** (`curved-space.md:9`) is contradicted by the study's own log (25 micrometres), and the
   sentence as worded is false physics. Major.
7. **Light "moves at only 0.23c relative to someone holding still"** (`black-holes.md:74-75`): that observer measures c.
   Major (wrong as stated; one clause).
8. **The redshift test's 13-digit agreement is the same formula on both sides** (`redshift.md:51-57`). Major
   (misleading precision).
9. **"69 µs a day"** (`potential-flow.md:106-107`, scorecard) is a daily swing of ±69 µs, not 69 µs gained a day. Minor.
10. **Shapiro's second table uses the finer step without saying so** (`shapiro.md:53-59`). Minor.
11. **Mercury's "exact general relativity, 43.01″"** is for the repo's constants and orbit; the accepted figure is 42.98″
    (`precession.md:34`, `step-by-step.md:46`). Minor.

**What I did not get to.** Not rerun, checked by reading published logs only: the Mercury step table and the
century run (minutes to 43 minutes each), `hollow_sphere.py`, `two_body_tests.py`, `three_bodies.py`,
`multi_body_clocks.py`, `multi_body_pn.py`, the lunar half of `lapse_two_bodies.py`, `seam_rules.py`, `seam_moving.py`,
`seam_energy.py`, `seam_frames.py`, `kerr_paths.py`, `part1_examples.py`. The Shapiro part of `four_tests.py` was
killed by my 900 s limit under load before it printed; I checked its exact-GR column by my own integral instead. I
did not open the viewer JSON files to check that the players show what the captions say, and I did not re-read the
cited papers (Hamilton and Lisle; Williams, Turyshev and Boggs; Will): those rows say "from memory".

## What was rerun, and what it showed

All bounded with `perl -e 'alarm N; exec @ARGV'`; output in `scratch/area4a/*.out`.

| Study | Result |
| --- | --- |
| `newtonian_flow.py` | every number on `newtonian.md` reproduced |
| `special_flow.py` | `special-relativistic.md` caption reproduced |
| `redshift_pulses.py` | every number on `redshift.md` reproduced |
| `four_tests.py bending` | both bending tables reproduced to every digit |
| `four_tests.py precession` | the scaled-orbit rows reproduced to every digit (8 of 9 finished when this was written) |
| `four_tests.py shapiro` | did not finish in 900 s under load; not reproduced by rerun |
| `black_holes.py` | every number on `black-holes.md` reproduced |
| `white_holes.py` | every number on `white-holes.md` reproduced |
| `kerr_comparison.py` | light and orbit tables reproduced (killed by my limit on its last line) |
| `lapse_two_bodies.py jupiter` | Jupiter table and scorecard row reproduced, bar one cell (finding 17) |
| `seam_crossing.py`, `seam_space.py` | identical to the 26 November logs; match `seams.md` |
| `hollow_sphere_curved.py` | flat case reproduced; curved case produced no result (finding 2) |

Own scripts (in `scratch/area4a/`):

- `indep.py`, `indep2.py`: mpmath integrals, nothing imported from the repo. They confirm the exact deflection
  (8.4407891 × 10⁻⁶ rad at the light's own impact parameter; 0.36776647 rad at 7 r_s), the exact Shapiro delays
  (212.6860 and 78.6095 µs) and Shapiro's formula (232.4082 and 98.0322 µs), the clock offsets (0.140245 s, 0.119249 s),
  the 20–60 r_s orbit's 19.50°, the black hole page's closed-form times, and the standard values: 1.7512″ at the Sun's
  limb, 42.981″ a century for Mercury, 2 r_s/c = 19.708 µs.
- `along_g.py`, `along_g2.py`: the scorecard's 74 and 0.54 m/s².
- `seam_angle.py`: where the Sun–Earth seam is.
- `three_fall.py`: an independent Newtonian integration of the three-body fall.

One thing worth knowing about the bending test: it compares the direction of the light's velocity through space at
±10 AU with the infinity-to-infinity integral. I checked that this is legitimate: in these coordinates the
finite-distance shortfall (b²/2D², 1.1 × 10⁻⁷) cancels at leading order, which is why the agreement goes on improving
to 1.8 × 10⁻⁹ at the finer step.

## Findings

### 1. The hollow sphere's 0.27% has no run behind it

- **Where:** `docs/part2/curved-space.md:124`; `docs/part2/conclusion.md:38` (scorecard, "0.27% long").
- **What is wrong:** "Stretched across the flow by u²/c² | 0.000592850 | 0.27% longer". The page's code line gives
  `studies/hollow_sphere_curved.py`, but that study runs only two insides: flat, and space shaped exactly as general
  relativity has it. The string 0.000592850 appears nowhere in `studies/`, `logs/`, `notes/` or `docs/runs/`.
- **Why it matters:** it is a nine-digit "result" in a results table and on the scorecard, and it is the one place
  Part 2 tests its own curved space in a strong field.
- **My check:** 2ρ/u_R with ρ = 9.5125 r_s gives 0.000592834 s, 0.27% over. So the size is right; the figure differs
  from the page's in the fifth digit and is a hand calculation.
- **The fix:** add the case to `hollow_sphere_curved.py` (the inside with γ = δ + (u²δ − uu)/c², shell radius set by
  the circumference) and quote what it prints; or relabel the row "calculated, not run: 2ρ/u_R" with the figure to
  three digits.
- **Severity:** major. Confidence high that no run exists; the number itself is about right.

### 2. "General relativity's figure to 7 parts in 10⁸" could not be reproduced

- **Where:** `docs/part2/curved-space.md:129-130`.
- **What is wrong:** "the simulation's faller then crosses in 0.000591234 s, general relativity's figure to 7 parts in
  10⁸". `hollow_sphere_curved.py` only prints (no log is kept anywhere) and `run()` has `limit=120`, a wall-clock limit
  in seconds. On the loaded review machine all four curved runs stopped at it before reaching the shell and were
  reported as "stalled at x = -1.046 R (v 3.1e-01 c)"; no crossing time was printed. The flat run did give 0.000623216.
- **Why it matters:** the result depends on how fast the machine is, and a time-out is reported with the same word,
  "stalled", as the physical result the Hollow Sphere page is about.
- **The fix:** limit by steps, not seconds; report a time-out as a time-out; write a log and publish it. Then rerun on
  a quiet machine and confirm the 7 × 10⁻⁸.
- **Also:** "shorter along the flow by 1 − r_s/R" is the metric's factor; lengths are shorter by √(1 − r_s/R). The same
  ambiguity runs through the page ("stretched by u²/c²" is the metric, lengths by u²/2c²). Say once which is meant.
- **Severity:** major (unverified). I could not verify this; I have no evidence it is wrong.

### 3. The seam energy table cannot be traced

- **Where:** `docs/part2/seams.md:153-164`.
- **What is wrong:** the table of steps by distance from the seam (204, 791, 3,048, 6,432, 53,997 steps; 3.5 to 6.6
  parts in 10¹⁰) is in no study, log or note. `seam_energy.py` prints one line per orbit: "across a crossing at most
  3.0e-10; an ordinary step typically 3.6e-10, at most 2.2e-09". The table's first row says "at most 3.5 parts in
  10¹⁰" where the log says 3.0 × 10⁻¹⁰ (3.2 with flat space).
- **Why it matters:** the sentence that follows, "less, if anything, since the seam is far from both bodies", rests
  on a breakdown nobody can rerun.
- **The fix:** have `seam_energy.py` print the breakdown and correct the first row, or replace the table with the two
  numbers the study does print.
- **Severity:** major. The conclusion (no more at the seam than elsewhere) is supported by the log.
- **Related, minor:** `seams.md:299` "keeps its energy, to the arithmetic's precision". It is the step's precision:
  3 × 10⁻¹⁰ a step and a drift of 1.6 × 10⁻⁵ over the run, 40,000 single steps' worth, so the errors add. No run shows
  the drift falling with the step.

### 4. "Makes no difference to any path"

- **Where:** `docs/part2/seams.md:85-86`, `294`, `326`; `docs/part2/conclusion.md:55-56`.
- **What is wrong:** "Where the seam is put makes no difference to any path"; "no path changes at all"; "moving it
  23,000 km changes no path". The placement table itself shows the distance from general relativity's path changing
  with the seam: for light at 45° it goes 132, 99, 81, 62, 20 m as the constant goes from −0.3 to +0.3, a steady trend,
  not scatter. 132 m in a million kilometres is 1.3 parts in 10⁷, not "a few parts in 10⁸".
- **Why it matters:** this is the evidence for the page's central claim that a seam is bookkeeping. The honest
  statement is that paths change by no more than they already differ from general relativity's, and the page asserts
  without a run that this is "the model's own error at this order".
- **The fix:** say "changes each path by tens of metres in a million kilometres, about 1 part in 10⁷, no more than the
  paths differ from general relativity's with the seam where the engine puts it". To earn "the model's own error at
  this order", run the placement at half the masses: a second-order residual should fall fourfold relative to the
  first-order bending.
- **Severity:** major (overclaim). Same point for `seams.md:19-20`, "a path's shape in space should be general
  relativity's exactly": to first post-Newtonian order.

### 5. The three-body fall: an untested explanation

- **Where:** `docs/part2/multiple-bodies.md:56`, `59-62`.
- **What is wrong:** the one path that does not match Newton's ends 0.83 AU from it. The page says the fall passes
  "close enough that relativity's own corrections ... start to matter", and that "Newton's own path is the same at
  half the step, to 5 × 10⁻⁸ AU, so the difference is not the step". Neither statement is printed by
  `three_bodies.py`, and the second tests the wrong path: it is the flow model's step and its seam crossings that need
  ruling out, not Newton's.
- **My check (`three_fall.py`):** an independent Newtonian integration reproduces the study's Newtonian end point and
  is step-independent to 10⁻⁸ AU, so that part holds. Closest approach is 75,882 km, so "comes within 75,000 km" is
  slightly off (say 76,000 km, about 26,000 r_s). In the published paths the flow and Newton are already 134 km apart
  before the close pass, and the flow passes 24 km closer. That is the right size for a relativistic effect at
  r_s/r = 4 × 10⁻⁵, but it is also what a step or seam error would look like.
- **The fix:** run the same start in `MetricCalculator(PostNewtonian(bodies))` and in the flow at half the step. If
  the flow follows the post-Newtonian path through the close pass, say so with the number; if not, the page has a
  failure to report.
- **Severity:** major (unsupported explanation of the only mismatch on the page). Confidence that it is untested: high.
- **Related, minor:** `multiple-bodies.md:59` "match Newton's gravity" has no tolerance. The 4 AU circle differs by
  0.0011° an orbit, twice the "within 0.0005°" claimed for two bodies on `potential-flow.md:87`.

### 6. "By less than a micrometre"

- **Where:** `docs/part2/curved-space.md:9-10`.
- **What is wrong:** "In general relativity, the Sun changes the Earth–Moon distance only through its tide, by less
  than a micrometre." The study's own log (`docs/runs/multiBodyPN/summary.log`) says "GR: the Sun adds only its tide,
  about GM_S D_moon^3/(AU^3 c^2) = 2.5e-05 m": 25 micrometres. I get the same. And as worded the sentence is false:
  the Sun's Newtonian tide changes the Moon's distance by thousands of kilometres. What is meant is the Sun's effect on
  the light time to a mirror held at a fixed distance.
- **The fix:** "In general relativity, the Sun's potential changes the measured range to a mirror at a fixed distance
  only through its tide, by about 25 micrometres."
- **Severity:** major (a false sentence and a number 25 times out, though nothing later depends on it).

### 7. Light "at only 0.23c relative to someone holding still"

- **Where:** `docs/part1/black-holes.md:74-75`.
- **What is wrong:** 0.23c is the light's speed in the flow's coordinates (c − u). Someone holding still at 1.7 r_s
  measures the light passing at c, as line 84 of the same page says ("light always passes the observer at c").
- **The fix:** "it gains only 0.23c on the flow, as plotted in the flow's time" or "seen from far away".
- **Severity:** major by the brief's scale (a wrong physical statement), though it is one clause.

### 8. The redshift test's precision is the formula compared with itself

- **Where:** `docs/part1/tests/redshift.md:51-57`.
- **What is wrong:** "The simulated ratio matches general relativity's to 1 part in 10¹³ or better." The ratio is the
  two clocks' rates, each set in the simulation to √(1 − r_s/r), which is also the general relativity column. What the
  simulation adds is that the pulses arrive as far apart as they were sent (spread 10⁻¹³ to 10⁻¹⁸ s) and that the climb
  time matches (1 part in 10⁸).
- **Why it matters:** twelve matching digits read as a test passed to twelve digits. The real content is the argument
  on the page, which is sound, plus the equal spacing.
- **The fix:** say so: "the two columns are the same formula; what the simulation checks is that the pulses arrive as
  far apart as they were sent, to 1 part in 10¹³, and that each climb takes general relativity's time, to 1 part in
  10⁸".
- **Severity:** major (misleading test), confidence high. Area 5 may cover this in more depth.

### 9. "69 µs a day"

- **Where:** `docs/part2/potential-flow.md:106-107`; `docs/part2/conclusion.md:34`.
- **What is wrong:** "rate out by 5.2 parts in 10⁹: 69 µs a day". A steady 5.2 × 10⁻⁹ would be 453 µs a day. The log
  says the rate swings by ±5.243 × 10⁻⁹ and the time by ±68.8 µs over a day, "the steady part taken out".
- **The fix:** "rate swings by ±5.2 parts in 10⁹ through the day, the clock's reading by ±69 µs" (and ±20 µs for GPS).
- **Severity:** minor.

### 10. Shapiro: the second table is at a different step

- **Where:** `docs/part1/tests/shapiro.md:51-60`.
- **What is wrong:** the "Simulated" column (134.0783, 106.7463, ...) is not the first table's column differenced
  (212.6859 − 78.5906 = 134.0953), and not the pattern in the published `checks.log` (134.0954, 106.7633, 70.6437,
  43.3206, 15.9967). It matches the third-of-the-step run, which I reconstructed from the log's "finer" column
  (134.0783, 15.9838). "Agree to a few thousandths of a microsecond" is true only there; at the stated step it is
  0.014–0.019 µs.
- **The fix:** head the column "Simulated, at a third of the step", and have `four_tests.py` print that pattern.
- **Also:** line 36, "tenfold at a third of the step": the ratios are 9.5, 5.6, 4.3, 12.5, 7.8, 10.2. Say "four to
  twelve times".
- **Severity:** minor.

### 11. Mercury: 43.01″ is the repo's orbit, not Mercury's 42.98″

- **Where:** `docs/part1/tests/precession.md:24`, `34`, `43`; `docs/conclusion/step-by-step.md:46`.
- **What is wrong:** "Mercury's real orbit" and "Exact general relativity ... 43.01″ a century". With IAU constants and
  elements I get 42.981″, the accepted value. The repo's 43.0104″ comes from `engine/constants.py`: GM_sun = G ×
  1.989 × 10³⁰ is 0.030% high, and the start (aphelion 6.982 × 10¹⁰ m at 38,860 m/s) gives perihelion 4.5990 × 10¹⁰ m
  and a period of 87.946 days against 87.969.
- **Why it matters:** a reader who knows 42.98 will take 43.01 for an error. The comparison itself is fair, since both
  sides use the same orbit.
- **The fix:** one clause: "43.01″ for this orbit and these constants; the accepted figure for Mercury is 42.98″". Or
  use GM_sun = 1.32712440 × 10²⁰.
- **Severity:** minor.

### 12. Small numerical slips, Part 1

All minor.

- `precession.md:17`: "Light crossing 2 AU takes about 15 minutes". It is 998 s, 16.6 minutes.
- `precession.md:19`: "about the width of a hair seen from a kilometre". 5 × 10⁻⁷ rad at 1 km is 0.5 mm; a hair is
  0.05–0.1 mm. Say "a hair seen from a hundred metres" or "a grain of sand seen from a kilometre".
- `precession.md:62`: "the leading formula is 4.5% short". With the nominal orbit the leading term is 0.150624 against
  0.157407: 4.3% short (the exact value is 4.5% more). No study prints it.
- `black-holes.md:125-126`: "never: reaches the centre at 2451.35". The run stops the light at 0.05 r_s; it needs about
  another 0.35 s to the centre. Say "reaches 0.05 r_s at".
- `black-holes.md:223`: "2621.7 s each, exactly" is not printed by `black_holes.py`. My closed forms give the mean of
  the two legs as 2621.6–2622.0 s depending on the end point. Have the study print it.
- `bending.md:32`: the first three give half, "as anything short of general relativity does". Other theories give
  other fractions. Say "as Newton's gravity and special relativity do".
- `bending.md:33`: "99% of the observed 1.75″". The 0.5% is b = 7.00 × 10⁸ m against the Sun's 6.957 × 10⁸ m, not the
  model; say so.
- `special-relativistic.md:48`: "This is an example of Thomas precession (Wigner rotation)". No derivation or
  reference. I could not verify the identification; for light it reads more naturally as aberration in a shear flow.
- `conclusion.md` (Part 1) `:33-35`: Gullstrand and Painlevé "each noticed that Schwarzschild's solution ... can be
  written as flat space with space flowing inward". They found the metric but took it for a different solution, and
  did not read it as a flow. Say "found a form of the solution which was later recognised as".
- `tests/index.md:3`: "In 1915 Einstein proposed three tests". Usually dated to the 1916 review.

### 13. Small numerical slips, Part 2

All minor.

- `curved-space.md:103`: general relativity at 10 radii is given as −0.01 µas; the rerun prints −0.02.
- `curved-space.md:13` (alt text): the seam crosses the Moon's orbit "about 60 degrees" from the Sun's direction. The
  engine's seam crosses at about 70°.
- `curved-space.md:91`: "to better than 10 microarcseconds" has no reference on the page (the study cites Fomalont and
  Kopeikin 2003, whose accuracy was about 10 µas).
- `curved-space.md:25-26` against the scorecard: the page says "an 11 cm term ... 27 times" (the raw term); its own
  table and the scorecard use the difference from general relativity, 0.1208 m (29 times); `step-by-step.md:59` says
  "fails by 11 cm". Pick one.
- `curved-space.md:59`: "For a single body, this curved space is flat space in other coordinates." Only to first
  order, as the derivation page says. Part 1 stands because Part 1 does not use the stretch.
- `deriving-curved-space.md:59-62`: "For it to be exactly 1 ... needs |∇S|² = 2Φ". Carried to the next order the
  condition is |∇S|² = 2Φ(1 + 3Φ/c²), which gives the page's own u² = 2Φ(1 − Φ/c²). I rederived both. Say "to leading
  order" in the first sentence.
- `deriving-curved-space.md:73-75`: "exactly the potential flow ... Nothing is chosen". Exactly at first
  post-Newtonian order; and which solution S is taken, the seam's constant, is chosen.
- `potential-flow.md:110`, `conclusion.md:17` (Part 2): the potential flow keeps the clocks "exactly". It keeps
  general relativity's first-order rate, which is what the study compares with.
- `seams.md:132-133`: the particles' "kilometres of noise, from converting the starting velocity between the two ways
  of setting clocks". The cause is asserted, not tested, and 9–19 km is a thousand times light's residual.
- `seams.md:237-238`: the 0.7–2 km left with the body moving is honestly labelled "wasn't chased", but it is 10 to 60
  times the at-rest residual. Worth one run.

### 14. Numbers whose study is not named on the page

Minor, but each cost time to trace.

- `bending.md:59-62` and `shapiro.md:79-83`: the players and their captions' numbers come from
  `studies/part1_examples.py` (`docs/runs/part1/summary.log`), not the `four_tests.py` the code lines name.
- `curved-space.md:19-26`: the first player, the 3.6 m, the 11 cm and "27 times" come from `studies/multi_body_pn.py`,
  not named.
- `precession.md:28-31`: the Mercury step table comes from `logs/mercurySteps/`, which is not published under
  `docs/runs/`.
- `conclusion.md` (Part 2): the scorecard has no code line. Its sources are `multi_body_rules.py` (74 m/s²),
  `lapse_two_bodies.py` (lunar and Jupiter rows) and `multi_body_clocks.py`. No study prints 0.54 m/s²; I reproduced
  it (`along_g2.py`).
- `seams.md`: none of the six seam studies' summaries is published under `docs/runs/seams/`; they are only in
  `logs/modelChecks/`.
- `two-body-problem.md`: no code line; its two "fail" bullets rest on `multi_body_rules.py`.

### 15. Notable, though supported

- **The scorecard's 0.54 m/s².** It is the space's own acceleration (u·∇)u for the along-g flow, as the row's label
  says. A body let go from rest in that flow, with the engine's default step, falls at Newton's g to 6 × 10⁻⁷ m/s²
  (`along_g.py`). So the along-g flow fails "space falls at g" but not "a dropped apple falls at g". Worth a clause,
  since a reader will take the row to mean the second.
- **The scorecard's last column.** Its first three ticks are carried over from the flat potential flow, not rerun
  with space curved (g and held clocks are unchanged by the stretch; orbits with curved space appear only on
  `seams.md`). Fine, but "passes everything" is partly by argument.
- **"Argued" and "not run" labels.** Where the pages argue they mostly say so: the clock held still in the shell
  (`hollow-sphere.md:141`), three-body curved space (`multiple-bodies.md:67`), the scorecard's blanks, the moving
  boundary's residual, two bodies with space streaming past. The exceptions are findings 1, 3, 4 and 5.

## Numbers that appear on other pages

| Number | Here | Elsewhere | Agree? |
| --- | --- | --- | --- |
| Apple 1.4272 s against 1.4271 s | `newtonian.md:128` | `step-by-step.md` 1.1 | yes |
| Bending to 1.5 parts in 10⁸ | `bending.md:34` | `step-by-step.md` 1.2 | yes |
| Mercury 43.01″ | `precession.md:34` | `step-by-step.md` 1.2 | yes, both the repo's orbit (finding 11) |
| 1.741″ at b = 7 × 10⁸ m | `bending.md:30` (1.74) | `appendix-a/simulator.md:207` | yes |
| Kerr: 2 in 10⁵, 2 in 10⁴ | `rotating-black-holes.md:62` | `step-by-step.md` 1.3 | yes |
| Horizon at 2324.0 s; arrival times | `black-holes.md` | `white-holes.md` | yes |
| Hollow sphere 5.4%, 0.27% | `hollow-sphere.md:162`, `curved-space.md:123-124` | Part 2 scorecard | yes (0.27% unsourced everywhere) |
| Lunar ranging, flat potential flow | 11 cm (`curved-space.md:25`); −0.1208 m (table) | 0.12 m (scorecard); 11 cm (`step-by-step.md:59`, `part3/carrying-the-flow.md:61`) | two definitions in use |
| Jupiter 408 µas | `curved-space.md:101` | 410 (scorecard, `from-outside.md:62`) | yes, rounded |
| Clocks 69 µs a day | `potential-flow.md:106` | scorecard | yes (same wording problem) |
| Light past a moving Jupiter, seconds of arc | `seams.md:237` | `appendix-b/one-time-or-many.md` (1.76″) | yes |
| Curved space "from Einstein's Hamiltonian constraint"; fails by 13% and up to 82% flat, holds to 10⁻¹⁰ curved | not on any Part 2 page | `step-by-step.md:15`, `64-66` | **no**: Part 2 derives the space from the post-Newtonian metric re-sliced and never mentions the constraint or these figures, though step-by-step links them to the Part 2 pages |

The last row is for whoever reviews the Conclusion pages: either Part 2 should say where the constraint comes in, or
step-by-step should cite the study behind 13%, 82% and 10⁻¹⁰ rather than the Part 2 pages.

## A note on the engine's constants

`engine/constants.py` has `MS = 1.989E30`, `RSUN = 700000000`, `AU = 1.495979E11`, and Mercury started from a rounded
aphelion and speed. Every comparison on these pages uses the same constants on both sides, so none of the
agreements is affected. But each figure a reader might check against a textbook comes out slightly off: 1.74″ for
1.75″, 43.01″ for 42.98″, 2.95413 km for 2.95325 km. One sentence on the Four Tests index page would cover them all.

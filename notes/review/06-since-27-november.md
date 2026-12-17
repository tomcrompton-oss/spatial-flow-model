# Review 6: the site since 27 November

This review reads the website as it stands on `origin/main` at 56008ac (14 December 2026). It looks hardest at the
pages changed since the review of 26 to 28 November (8f5863c). It looks for four things: overclaims, physics slips,
numbers that disagree between pages, and terms used in more than one sense. A finding already in `open-findings.md`
is left out unless it has spread to new pages. No page was edited.

## How it was done

- I read the hub pages in full: the Synopsis, The Model, the landing page (`docs/index.html`) and the five Conclusion
  pages. I also read Part 5's second-order sections and Part 7's opening pages and conclusion.
- Separate reviewers read the appendices and front matter, and checked terms and numbers across the site in three
  parts: "flow" against "stream"; model numbers and counts; and "order", "exact", "seam" and "carried".
- Six more reviewers read Parts 1 to 7, the Interlude and the rabbit holes. They were stopped part-way when the session
  ran short of its usage allowance. Once it had reset, on 14 December, I resumed them one or two at a time to finish.
- The reviewer for symbols and terms across the site was not resumed. Instead, a script listed every letter that has a
  hover against each page's own use of it.
- I checked each finding against the page before putting it here. Where I could not, it is marked [not rechecked].
- 26 short studies were rerun, one at a time, with a time limit. After the Part 1 review, the bending part of
  `four_tests.py` was rerun as well. None of my study processes were left running.
- Markers:
  - [read]: checked by reading the page and the study or log it names;
  - [rerun]: checked against this review's rerun on 14 December;
  - [calc]: checked by my own calculation;
  - [blame]: dated with `git blame`;
  - [not rechecked]: a reviewer's finding I did not check line by line.

There are no critical findings. There are thirteen major ones, and several of them have one cause. Part 7 arrived on
11 December and Part 5 reached the second order beyond Newton on 12 to 14 December, but summary sentences written on
29 November were not brought up to date (findings 1, 3 and 13). The others are claims that say more than their studies
show (findings 2, 4, 5, 6, 7 and 10), physics slips (findings 9 and 12), and pages that contradict each other
(findings 8 and 11). None of them overturns a study's result. They concern what the pages say about the results.

## Major findings

**1. The Conclusion still describes the model as it was on 29 November.** [read, blame, rerun]

- `conclusion/still-open.md:4`: "The model is built to the first order beyond Newton. Nothing here tests it beyond that
  for more than one body."
- `still-open.md:49-51`: higher orders matter near a black hole or for merging neutron stars, "and the model as it
  stands does not have them".
- `still-open.md:42-43`: "The radiation reaction of Part 5 is general relativity's. The flow carries it correctly, but
  does not yet produce it."
- `conclusion/objectives.md:40`: "The model also stops at the first order beyond Newton for several bodies."
- `docs/index.html:109`: "For more than one body the model is built to the first order beyond Newton".
- Against these:
  - the same page, `still-open.md:6`, `:59-66` and `:79-84`;
  - step 5.3 at `step-by-step.md:32` and `:144-152`, and the Conclusion's rows at `conclusion/index.md:58-60`;
  - for the reaction, step 5.2: `from-outside.md:134` ("Yes, at the leading order. Checked") and `step-by-step.md:137`
    ("step 5.1's reaction now comes from the waves").
- The rerun of `second_order_feedback.py` gives the energy's second-order coefficient as −2.783791 with the field fed
  back, against general relativity's −2.783854.
- Dates: the stale lines are from 29 November (278d6a5) and 6 December (452bd60). Step 5.2 reached the pages on
  12 December (4e83f4f) and step 5.3 on 13 and 14 December (b3f55e3, a6d7ddd).
- The same wording, true but now incomplete, is at `conclusion/index.md:4-5`, `synopsis.md:68`,
  `explanatory-notes/orders.md:96`, `general-relativity.md:114-115`, `checking-a-simulation.md:86-87` and
  `tools/index.md:74-75`.

**2. The Conclusion's answer rests on two overclaims about what has been tested.** [read]

- `conclusion/index.md:26`: "That step is as far as the Solar System and the binary pulsars test gravity."
  - The binary pulsars' best-known test, the Hulse–Taylor decay, is the radiation reaction, which lies beyond the first
    order. `part4/conclusion.md:53-54` says so itself. The same claim is at `about/index.md:18-20`.
  - [not rechecked against the source: the double pulsar's periastron advance is now measured well enough to need
    second-order terms.]
- `conclusion/index.md:28-29`: "Space can be pictured as flowing, everywhere general relativity has been tested, and
  the picture is exact."
  - General relativity has also been tested on merging black holes, which `objectives.md:40-41` says is beyond the
    model.
  - For several bodies the model is built only to an order (`conclusion/index.md:4-5`).
  - Clocks carried by free-falling observers fail where their paths cross (`seams/meaning.md:92-94`,
    `prior-work.md:28`).
  - Both lines date from 29 November.

**3. What Comes From Outside counts five inputs, lists six, and leaves out Part 7.** [read]

- `from-outside.md:4-6` and `:18-31`: three inputs and "Two more", then "Everything else follows from the flow and
  those five".
- The page's own What is left (`:144-147`) adds a sixth: the flow's second-order terms, "argued to be Wilson and
  Mathews', not solved".
- There is no row for step 7.1, and the density of dark energy is not among the inputs. Five pages say it is put in by
  hand:
  - `still-open.md:40-41`;
  - `part7/conclusion.md:52-53`;
  - `conclusion/index.md:79-80`;
  - `step-by-step.md:34`;
  - `objectives.md:119-120`.
- One of the five inputs, "Space at rest far from the bodies" (`:141`), does not hold for 7.1, whose space flows
  outward at u = Hr far away.
- Smaller points:
  - The key point at `:5` says "the radiation reaction", where `:28` says "beyond the leading order".
  - `conclusion/index.md:86-87` sums the page up as "All but three can".

**4. Part 7 says dark energy's push "needs no pressure to be put in", but the density it puts in is that pressure.**
[read, calc]

- The claim:
  - `part7/index.md:6`, a key point: "Dark energy's push needs no pressure to be put in."
  - `part7/index.md:111-112`: "The flow picture needs no pressure put in. The push follows from the density staying
    the same".
  - The same at `part7/conclusion.md:18` and `conclusion/objectives.md:117-118` and `:122`.
- Energy conservation ties the two together. As space spreads, a density changes at dρ/dt = −3H(ρ + p/c²). So a
  density that stays the same has a pressure of −ρc²: it is the negative pressure under another name.
- The site's own fluid page says so. `rabbit-holes/unified-fluid.md:58-60`: "To behave this way the fluid must have a
  pressure, and the pressure must be negative ... The work done by the pressure as the piece spreads is what keeps its
  density up."
- `part7/index.md:112-113` says that the two accounts "are the same solution of the same equations". It never says
  that the input of one is the pressure of the other. (My first draft of this note counted that line as enough. The
  Part 7 reviewer's evidence changed my mind.)

**5. The Local Group's ✅ compares a formula with itself, and the page describes the zero-gravity radius wrongly.**
[read, calc]

- The row: `part7/conclusion.md:38` and `conclusion/index.md:63` give a ✅ for 1.4 to 1.8 million parsecs, against
  Chernin and others' 1.3 to 1.6. `round-a-star.md:4` calls it "close to the distance astronomers find".
- Both ranges come from one formula, the zero-gravity radius of Schwarzschild–de Sitter's spacetime,
  (3M/8πρΛ)^(1/3), which the model reproduces exactly.
  - The page's range is that formula with an uncited mass of 2 to 4 × 10¹² solar masses and ρΛ = 5.85 × 10⁻²⁷ kg/m³.
    It gives 1.40 and 1.77 million parsecs. [calc]
  - Chernin's range is the same formula with his own mass and a larger density.
  - So the agreement tests the inputs, not the model.
- `round-a-star.md:43-45`: "nearby galaxies beyond about that distance are seen moving away from us, and those inside
  it are not." The site's own rabbit hole says otherwise:
  - `dark-energy-galaxies.md:146`: "the galaxies are at rest at about 1.0";
  - `:165-167`: "So the zero-gravity radius and the place where the galaxies are at rest are different things",
    1.38 million parsecs against 0.96.

**6. The front pages promise a simulation behind every result, and the ✅ legend says "run".** [read]

- What the pages promise:
  - `synopsis.md:10`: "Every claim on this site is tied to a simulation that you can replay in the page".
  - `docs/index.html:61`: "every step is a simulation you can watch"; `:66`: "a simulation behind every result";
    `:103-104`: "Every result comes with its simulation, embedded in the page".
  - `about/index.md:16-17`: "Every number comes from a run ... Nothing is quoted from memory or from a formula
    alone".
  - `explanatory-notes/orders.md:142-143`: "every number on the site comes from a simulation".
  - The legend at `about/reading.md:100-101`: "✅ means the model was run on the test".
- What the scorecards hold:
  - ✅ rows that are "exact, by algebra" (`conclusion/index.md:61-62`; `part7/conclusion.md:34-36`);
  - ✅ rows that are "worked out exactly" (`conclusion/index.md:51-52`; `part4/conclusion.md:36`);
  - "argued, not run" (`conclusion/index.md:53`);
  - Part 5's second-order rows, which come from computer algebra and quadrature with no player;
  - Wilson and Mathews' e₂, which is "taken from the literature";
  - the redshift row, which "agrees to 12 figures" (`part1/conclusion.md:43`, `conclusion/index.md:37`), though
    `part1/tests/redshift.md:66` says that its two columns are the same formula.
- The legend has no entry for algebra.

**7. Key points in the Interlude and the two-flow pages claim for the model what was shown only for general
relativity rewritten in the flow's time.** [read; log figures from the reviewers]

- The claims:
  - `seams/index.md:7`, a key point: "Moving it changes nothing that can be measured". The same is said at
    `seams/index.md:24-25`, `still-open.md:88-89`, `objectives.md:65`, `synopsis.md:82` and `about/reading.md:25`.
  - `rabbit-holes/superposition.md:4` and `:10`, key points: "light follows general relativity's path in either
    stream, and nothing that could be measured changes". The same at `:119-120`, `rabbit-holes/index.md:91`,
    `waves-or-seams.md:58-59` and `waves-streams.md:10`.
- What the runs show:
  - With general relativity rewritten in the flow's time, the paths agree to the step's error. That compares general
    relativity with itself, in two sets of coordinates.
  - With Part 2's model, closing the seam moves light by up to a kilometre in 1.4 million (`where.md:186-188`). The
    reviewer reads 28 km for the 10 to 1 pair in the seamUnitLapse log, where the page says only "by more".
  - One stream alone puts light up to 28 km out (`waves-streams.md:130-131`).
- The pages put this down to model 2.2's shortcut. With the corrected flow (model 2.3) one case is left: 42 m for the
  10 to 1 pair, which `where.md:240-247` calls "most likely the error of the grid".
  - It doesn't shrink as the step is halved; it grows from 27 to 42 m. Two other 10 to 1 cases in the log don't
    shrink either.
  - Only light was run with model 2.3, never masses.
  - Yet `waves-or-seams.md:32` and `:69-73`, and `waves-meaning.md:35-37` and `:94-96`, say that "With the flow
    corrected, it does not" matter.
- The key points should say which they mean: general relativity in the flow's time, where the claims hold by
  construction, or the model, where one case is open.

**8. "Stream" means space on some pages and matter, "not space", on others.** [read, blame 9 to 11 December]

- Streams of space:
  - `rabbit-holes/dense-space.md:17`: "let the streams of space pass through each other";
  - `crossing-streams.md:11`: the streams of Two Flows at Once, "given weight", close into a halo;
  - `objectives.md:111-112`: "If space is given weight and allowed to stream through itself, it makes a galaxy's
    halo".
- Streams of matter:
  - `crossing-streams.md:12`: "matter that moves through space, and not space itself";
  - `crossing-streams.md:204-205`: "The streams are matter ... They are not space";
  - `forming-halo.md:26` and `:313-314`;
  - `unified-fluid.md:13`.
- The Conclusion tells the reader that space streaming through itself makes a halo. The two pages it cites say that
  the halo's streams are not space.
- The two-flow pages also use "flow" and "stream" for one thing, for example `waves-wavelength.md:52-53`: "the Earth's
  stream alone ... the Sun's stream too, and the Sun's flow".

**9. The wave's curved space is credited to model 2.2.** [read, engine checked]

- The places:
  - `rabbit-holes/discarded-models.md:24`: "The same flow with space curved, as model 2.2 curves it";
  - `wave-flow.md:4`: "Curving space, as model 2.2 does, puts it right";
  - `wave-flow.md:46-49`;
  - `tools/models.md:111`: "space curved as in 2.2".
- The wave's space is γ = δ + a(nm + mn) + a²nn, curved "by how the flow changes along the wave" (`part5/index.md:96-98`
  and `:116-126`; `engine/metric.py`, WaveSpacetime 'flow'). Model 2.2's rule, (u²δ − uu)/c², gives only a²(δ − mm).
- So 2.2's rule has no first-order term and cannot fix 5.A's first-order error for light at an angle. The kept form of
  the wave has no step number of its own.

**10. The corrections of step 3.3 are said to be "shown" or "fixed" by the ball law, which From Outside marks argued.**
[read]

- `references/prior-work.md:45-46`, under What looks new: "with the flow's corrections shown to be the momentum
  constraint and Raychaudhuri's equation in this slicing".
- `step-by-step.md:100-101`: "Einstein's momentum constraint and Raychaudhuri's equation are what fix them."
- Against: `from-outside.md:128`: "Argued, not derived ... No study solves the ball law for them."

**11. "The flow drops out: waves are space alone."** [read, calc, blame 26 and 29 November]

- `step-by-step.md:128-129` (step 5.1): "the flow drops out of it: waves are space alone".
- Against, all in Part 5 or written from it:
  - Part 5's key point (`part5/index.md:4`): "A gravitational wave is a flow of space".
  - `part5/index.md:139`: only "The flow near the bodies drops out".
  - `part5/index.md:392-394` (12 December): half of the tail "comes from the flow carrying the wave along".
  - `step-by-step.md:139` and `conclusion/index.md:57`: "the tail from the flowing space".
- Part 5's own derivation box says it too, at `part5/index.md:170-171`: the flow "enters only as D_iu_j + D_ju_i,
  which is a gradient ... However the flow moves near the bodies, the waves see only space." With γ = δ + h, that
  term also holds u·∇h. It is first order in the wave, and it is the advection that `:392-394` credits with half the
  tail.

**12. Every Nordtvedt η on the site is twice the standard value.** [read, calc, rerun]

- The studies divide the pair's extra fall by its total binding energy on a circle, Gm²/2r
  (`studies/carried_bodies.py:126`, `studies/falling_pair.py:167`). Lunar laser ranging's η is defined with the
  gravitational self-energy, which for a pair is Gm₁m₂/r: twice as large.
- The stage-1 study shows it. Its control leaves out the three-body terms, so the pair's self-energy has no weight,
  which is η = 1 on the standard scale. It prints +1.98.
- Halved, model 4.A's η is −0.38 rather than −0.76, model 4.B's −0.78 rather than −1.56, and the split model's +49
  rather than +98.8.
- Every verdict stands, because each model misses the measurement by far more than a factor of two. But the figures
  are wrong wherever they are quoted:
  - the Part 4 pages (`each-body-in-the-others-flow.md:52`, `moving-with-its-own-space.md:157`,
    `part4/conclusion.md:37`);
  - the rabbit holes for 4.A, 4.B and the split model;
  - the Conclusion's scorecard.
- `bodies-in-each-others-flow.md:95`'s "thousands of times" would read "nearly a thousand times".

**13. The Synopsis leaves out Part 7.** [read]

- `synopsis.md:76-87`, the Part-by-Part table, ends at Part 6 and the Conclusion.
- `synopsis.md:114-117`, "The full journey", goes from Part 6 to the Conclusion.
- `model.md:12` and `about/reading.md:18-30` include Part 7. The landing page's list of tests (`index.html:102`) leaves
  out the expanding universe.

## Minor findings

**The Conclusion and the hub pages**

- `step-by-step.md:4`: "thirteen steps". The table has fifteen. [read]
- `still-open.md:54`: "Every simulation is in two dimensions." Part 5's wave grid is three-dimensional
  (`part5/index.md:324`, `:727`). [read]
- `still-open.md:55`: the heading "Waves beyond the first order" says the waves are right to the first order. The
  next bullet (`:59-66`) gives their flux at the second order. [read]
- `conclusion/index.md:33`: "Every test the kept models were run on". The table includes a row "argued to be 0, not
  run" (`:53`), and it leaves out run rows such as Part 7's horizon rate (`part7/conclusion.md:41`). [read]
- `conclusion/index.md:51`: "worked out exactly on any orbit", where `part4/moving-with-its-own-space.md:155` says
  "exactly for circles, and within 0.004% on eccentric orbits". [read]
- The caveat on step 4.1 is dropped in the summaries. `moving-with-its-own-space.md:69` and `part4/conclusion.md:51`
  say the working leaves out the other body's tide on the clock. `step-by-step.md:27` and `:109`, and
  `conclusion/index.md:51-52`, say "exactly" without it. [read]
- `conclusion/index.md:54` and `part4/conclusion.md:40`: "exact Kerr: 1", without "to the first order in the spin".
  [read]
- `from-outside.md:34-35` defines "Checked" as confirmed "with computer algebra". These rows are marked Checked but cite
  studies that use no sympy: `:124` (`constraints.py`), `:134` (`wave_field_reaction.py`, `wave_field_eccentric.py`)
  and `:135` (`second_order_feedback.py`). Also, `:132` says "Argued, and run", though "Argued" is defined as "no study
  tests". [read]
- "Swirl" has two senses.
  - Symbols and Terms: "Rotation in a flow: its curl".
  - `step-by-step.md:113` and `spinning-bodies.md:80`: the flow itself, 2GJ×x/c²r³.
  - Read in that second sense, `from-outside.md:122`, "In empty flat space the swirl must have no curl of its own", is
    false.
  - `explanatory-notes/reading-a-flow.md:8` and `:101` say there is no swirl "except round a spinning body". Moving
    bodies give swirl too (`from-outside.md:122`). [read]
- `objectives.md:22-25`: round one body "nothing else is needed" for "a spinning hole". Part 1's spin needs step
  1.3's twist. [read]
- `objectives.md:34-35`: "Eight models were tried and dropped before one worked". 4.A, 4.B and 5.A were dropped after.
  [read]
- `objectives.md:29-30`: "a laptop can follow ... two stars round their orbit". When this was written, no binary had
  been stepped through the flow. It now has been, by a study that no page cites (see stage 1). [read]

**Numbers**

- `part7/index.md:124`: "Each volume of space grows by 17% in a billion years." [calc]
  - The study prints 3H × 1 billion years (`studies/space_as_substance.py:345`). That is the rate, 17.1% a billion
    years.
  - Over a billion years the growth is e^(3Ht) − 1 = 18.7%.
- `part5/index.md:705`: "About 2.5 orbits too many", for space from the flow alone with no feedback. [read, rerun]
  - The rerun gives 2.576, which is 2.6 orbits. `still-open.md:61` gives the same as "about 5 of the waves' cycles",
    that is 5.2.
  - The row doesn't say that this figure keeps the field's part near the bodies in the waves' source. The body says
    so at `:494-496`.
  - Left out of both the motion and the waves' source, the page's own table (`:642`) gives 8,144.4 orbits against
    8,151.2: 6.7 too few, not 2.6 too many (rerun: −6.74).
- `part5/index.md:703`: ✅ for 11,052.4 orbits, which lies outside general relativity's 11,048.4 to 11,050.3. The text
  at `:424-427` explains that the two agree to "2 to 4 orbits in 11,000"; the scorecard row gives no tolerance.
  [read, log waveFieldChirp_2026-12-12_14-11-33]
- `part5/index.md:408-412` and `:702`, and `conclusion/index.md:57`: "−2.903x ... where general relativity gives
  −2.899x". The page understates the agreement. [calc]
  - −2.903 is a straight-line fit through the model's three points at x = 0.0005, 0.001 and 0.002, and those points
    curve.
  - A quadratic through the same points gives −2.8981 (log in `notes/review/scratch/wave_field_chirp.txt`).
  - The log's expected column, fitted either way, gives −2.8988, which is general relativity's.
  - So the difference of 0.004 that the page shows comes from the fit, not the model.
- `part5/index.md:620` and `:708`: "For equal masses the term is −0.104, as general relativity's". [read, calc]
  - The table's pieces are general relativity's own closed forms. The model's grid gives A₂ = −3.3570 and
    B₁ = 3.1774 (`:617-618`), and with them the term is −0.1053: 1% off.
  - The pieces cancel from 13 down to 0.1, so "2 parts in 10,000" holds for each piece but not for the total.
  - The design notes (`notes/second-order-waves.md:615-626`) give a cautious spread of 9 × 10⁻³ in A₂, which is ±0.018
    in the term.
- `explanatory-notes/orders.md:84-85`: the second order adds "roughly a millionth of a second of arc" a century to
  Mercury. (3/2)(18 + e²)π(GM/c²p)² an orbit, over 415 orbits, is 5.2 µas a century. [calc]
- `explanatory-notes/units.md:36-38`: two solar masses 200,000 km apart are "far closer than real stars of that mass
  could be". That is not so for white dwarfs or neutron stars, and Part 5 runs neutron stars 830 to 210 km apart.
  [read]
- Study counts:
  - `about/players.md:71` and `tools/running-your-own.md:37` say "about eighty" studies. `studies/` holds 131.
  - `running-your-own.md:14` says "Twelve" need sympy. 24 import it, and `AGENTS.md` also says twelve.
  - [counted]
- The regression tests take "about a minute" at `running-your-own.md:131`, but "about 20 seconds" at
  `tools/index.md:92`. [read]
- `running-your-own.md:128`, "The studies on this site run at two steps and take the result to zero step", and
  `checking-a-simulation.md:105`, "Each study's summary states the step", are not borne out.
  - The published `summary.log` files of redshift, blackHoles, whiteHoles and seams name no step or integrator.
  - binaryWaves, gravWave, kerrPaths and mercuryCentury have no `summary.log` at all.
  - [spot-checked; the reviewer counted 15 and 10]

**Terms and labels**

- `part5/index.md:516`: "beyond step C's circles". This is a design-notes label; letters are for dropped models.
  [read]
- "The flow model" has two extents. It means flat space at `rabbit-holes/clocks.md:6-7` and `tools/simulator.md:18`,
  but includes curved space at `part3/one-potential.md:100`. [read]
- "The carried flow" names 4.A, with tides, at `bodies-in-each-others-flow.md:23`. `one-time-or-many.md:7` and `:9`
  use it for "An earlier model" with no tides, no letter and no link. [read]
- "Carried" gains a new sense in step 5.2, "carried as a field". Every earlier use means moved at a body's velocity
  (3.1, 3.A, 3.3, 4.A), and Symbols and Terms has no entry for it. [read]
- `part7/round-a-star.md:103`: "which is the jump in time at the seam". On this seam's sphere the two times differ only
  by a constant, which can be set to zero, so the time has a crease there and not a jump. That is the Part 7 and
  Interlude reviewers' working, and I have not redone it. The Interlude's general statement, that the two times are
  equal on a seam (`seams/crossing.md:36-37`), is narrower than it reads: `seams/white-and-black.md:36-39` has a seam
  where they differ. [read]
- `dark-energy-galaxies.md:338-347` treats the space made at the seam as a definite supply. The Interlude says its
  amount changes when the seam is moved and is "in the flow's bookkeeping, not in the world" (`seams/meaning.md:27-29`,
  `:50`). The page frames it as a supposition, but does not say that the supposition goes against that result.
  [read]
- The Part names come in three sets: the menu, the Synopsis and `reading.md`, and the step table's headings. [read]
- The flow's time is defined by clocks "dropped from rest very far away"
  (`explanatory-notes/clocks-and-coordinates.md:50-52`). Part 7 uses it for clocks moving outward with space
  (`part7/round-a-star.md:92`). [read]
- `discarded-models.md:30`: "the eight pages say three things". The three bullets cover seven models, and 5.A fits
  none of them. `:41`, "Three more families", leaves out the fluid pages. [read]
- The waves' orders are counted from the quadrupole formula, and no page says so. [read]
  - `explanatory-notes/orders.md:76` puts the waves' loss of energy at two and a half orders beyond Newton.
  - Part 5 (`:381`: "At the first order beyond Newton, general relativity's waves gain three new pieces") and the
    Conclusion (`conclusion/index.md:57` and `:60`) call the waves' corrections the first and second orders beyond
    Newton.
  - That is the literature's usage, but the site's own note on orders doesn't explain it.
- `explanatory-notes/orders.md:119-121` and `seams/where.md:212-217` call an error "one step" and "one order" beyond
  what Part 2's model is built to. It falls from 1,040 m to 130 m when the masses are quartered. By the test the same
  note gives at `:116-118` (halve the masses and ε halves), a fall by 8 when the masses fall by 4 goes as ε to the
  power 1.5: half an order beyond, not one. [read, calc]

**Part 1**

- Mercury's 43.01″ a century was computed before the Sun's mass was corrected. [read, calc]
  - The figure appears at `part1/tests/precession.md:4`, `:34-40`, `:44` and `:48-49`; at `part1/conclusion.md:45`;
    at `conclusion/index.md:39`; and at `step-by-step.md:56`.
  - The run behind it, mercuryCentury, was committed on 25 November (67fdfab). Commit 0814675, on 27 November, changed
    the Sun's mass in `engine/constants.py` from 1.989 to 1.98841 × 10³⁰ kg, because the old value "made it 0.03%
    high".
  - The table's exact general relativity, 5.0208 × 10⁻⁷ rad an orbit, is on the old mass. The reviewer works out
    42.97″ a century with the current mass, from the study's own start, so the figure is about 0.1% high. The pages'
    "within 0.01% of exact general relativity" still holds, because the model and general relativity used the same
    mass.
  - The bending and Shapiro tables are also on the old mass, while the redshift, the clocks and the holes use the new
    one. So Part 1 now mixes two masses. My rerun of the bending part on the current mass gives 8.43829 × 10⁻⁶ rad for
    light passing 700,000 km from the Sun, against the page's 8.44079 × 10⁻⁶. The model still agrees with general
    relativity to 1.5 × 10⁻⁸. [rerun]
  - Settling the figure needs `four_tests.py mercury`, which took 43 minutes when the published run was made.
- `part1/tests/precession.md:75-76`, the strong orbit's caption: "exact general relativity gives 19.5° for those
  apsides". [calc]
  - The orbit starts with the Newtonian speed for a periapsis of 20 Schwarzschild radii, so its real periapsis is
    19.04 (`orbit_flow.csv`, as the reviewer read it).
  - My own integration gives 19.50° an orbit for apsides of 20 and 60, and 20.30° for 19.04 and 60. The model's orbit
    turns 20.30°.
  - So the caption makes an exact agreement look 4% off.
- The Shapiro scorecard rows (`part1/conclusion.md:46`, `conclusion/index.md:40`) give "5 parts in 10⁸" without its
  conditions. That figure holds at the Sun's edge and at the finer step only. At the stated step it is 5.2 × 10⁻⁷, and
  at 30 solar radii 2.4 × 10⁻⁴. [the reviewer's reading of the log]
- `part1/conclusion.md:82` and `shapiro.md:24` call Schwarzschild's t "the time of clocks held still". Clocks held
  still run at √(1 − r_s/r) of t. The t is the time of a clock held still far away. [read]
- The radar player (`shapiro.md:85-88`) takes its clock offset at the wrong point, and its echo is not a true echo.
  [not rechecked]
  - The page's 176 µs offset is worked out where the light would reach the mirror's distance unbent, 15 Schwarzschild
    radii off the axis (`part1_examples.py:310`). The bent light gets there 3.8 off the axis, where the offset is
    180 µs. That leaves 8 µs for the different paths, not 13.
  - The mirror reverses the light's velocity through space, w (`:304`), which in the flow is not the ray run
    backwards. The pulse comes back 19 Schwarzschild radii from where it left.
  - For a true echo, back along the outgoing path, exact general relativity gives 104 µs over flat space, not 113.
- `bending.md:126-127`: "2.8 at 30 Schwarzschild radii". [not rechecked]
  - The code measures the angle of v = u + w at 160 Schwarzschild radii, where the flow is still 0.08c.
  - Measured on w, the bend is 4.41° (exact general relativity 4.36°), which is 2.3 times Newton's.

**Part 2 and the Interlude**

- Model 2.2 is called general relativity for bodies at rest without saying that this holds for light and clocks only.
  [read]
  - The claim: `part2/conclusion.md:4`, a key point; `:57-58`; `part2/curved-space.md:6`. The derivation page's key
    point (`deriving-curved-space.md:4`) says "exactly", though the page leaves a term out (`:47-50`).
  - `part2/conclusion.md:57-58` says "it is general relativity, written as flowing space. It fails the last row,
    because a mass moving among several bodies needs one further small correction". `corrected-flow.md:39-40`: "A
    mass is affected at Part 2's own order."
  - The scorecard shows the difference: 9.0 km for model 2.2, against 94 m for model 2.3 and 92 m for general
    relativity in the flow's time.
- The Interlude calls two opposite seams the same one. [read, calc]
  - `seams/conditions.md:105-106`: "This is the same seam as the tail of a closed seam". `where.md:157-159`: "the
    other body's observers are exactly such observers".
  - For observers arriving from one side, `conditions.md:84-96` has them "come round the body above and below, and meet
    on a seam behind it". Their S, 2√(GM(r + n̂·x)), is a valley along that half-line, so the flow converges on it
    from both sides.
  - The tail's flow "leaves it on both sides" (`where.md:146-148`): its S has a ridge there.
  - So one seam is the other's time reverse. Also, `seams/meaning.md:31` says the one-sided seam has "space appearing
    on it", but space disappears there.
- `seams/crossing.md:5`, `:25`, `:27` and `:32`, and `seams/index.md:87`: "To first order that keeps its velocity".
  [not rechecked]
  - The flow-time velocity changes across the seam by about Δu·v/c², which is 1.5% for light at this seam.
  - The study's own variant that keeps v misses by 68.75 km, against the rule's 19.0 km for the 3,000 km/s particle
    (seamCrossing log).
- `part2/potential-flow.md:136-137` ("to the rounding of the arithmetic") and `:142` ("keeps them exactly"), and
  `part2/conclusion.md:22-23`. [not rechecked]
  - Model 2.1's −1.19 × 10⁻¹⁶ is a steady offset, not rounding.
  - It equals −[(Φ/c²)² + ψ/c⁴] = −1.185 × 10⁻¹⁶: the second-order clock terms that model 2.1 lacks.
- "A correction of a few parts in 100,000" (`corrected-flow.md:21`, `step-by-step.md:21`, `from-outside.md:110-111`) is
  measured against the escape-speed flow. Most of it is slowing that model 2.2 already has. Against 2.2's flow, step
  2.3 changes it by about 6 parts in 10⁶. [not rechecked]
- `conclusion/index.md:46` and `part2/conclusion.md:51`: Jupiter "0.35 µas, where general relativity gives 0.33".
  General relativity gives 0.329 at the study's step and 0.347 at half of it, so the gap is its own step error.
  [not rechecked]
- `conclusion/index.md:70` says the Part 2 rows "still pass with it". Model 2.3's three-body row was not run, and its
  falling row is "not settled" (`part2/conclusion.md:40`, `:43`). [read]
- `seams/white-and-black.md:82`: halving the step changes the paths "by a few metres". [not rechecked]
  - The row passing 20,000 km from each body changes by 34 to 39 m (log 2026-12-01_23-39-54).
  - The same three paths are 32, 3 and 81 m at `crossing.md:61-64`, but 23, 4 and 76 m at `white-and-black.md:76-78`.

**Parts 3, 4 and 6, the discarded models and the short rabbit holes**

- `part4/conclusion.md:19-20`: "a falling pair has Nordtvedt's η near 1". The Part's own scorecard gives −0.76, which
  has the opposite sign, and on the standard scale it is −0.38 (major finding 12). [read]
- `still-open.md:12-15` argues that because the model's bodies obey general relativity's two-body equations, a falling
  pair should show no Nordtvedt effect. It doesn't follow. The effect comes from the three-body terms, and the stage-1
  study's control shows it: leaving those terms out gives η of order 1. [read, rerun]
- `each-body-separately.md:22-23`: "a million times what lunar ranging allows". [read, in part]
  - That compares η = +98.8 with the log's own bound, (−0.2 ± 1.1) × 10⁻⁴.
  - Against the (4.4 ± 4.5) × 10⁻⁴ the site quotes elsewhere it is about 2 × 10⁵ times, and 10⁵ with finding 12.
  - The free-fall frames give η = −62,427, which the page doesn't mention.
- `part3/conclusion.md:5` and `:50` say one potential is the only model that "passes every test it was run on". Model
  3.1 also passes both of its tests. At `:32-33`, "one potential with its corrections" is wrong for the light rows,
  which were run without them. [not rechecked]
- `conclusion/index.md:49`: "✅ 0.1 µas" for light past a moving Jupiter. At 1 Jupiter radius, the test's own distance,
  `one-potential.md:139` gives 0.4 µas. The 0.1 µas is the figure at 10 radii. [read]
- "All three get worse as the masses become alike" (`bodies-in-each-others-flow.md:39` and `:111`,
  `each-body-in-the-others-flow.md:33`). The page's own table has the centre staying put at equal masses. This is
  an open finding of the earlier review, now on new lines. [not rechecked]
- `discarded-models.md:35`: "Curving space hides that from light and from nothing else". Its own page for 3.C has
  3.C failing light past a moving Jupiter, by 23.4 µas. [read, in part]
- `one-potential.md:139` and `one-time-or-many.md:24`: "0.4 µas" is not converged. Halving the step gives 4.04, 1.10,
  0.37 and 0.17, and the 2 AU figure of 13 µas comes from one step only. [not rechecked]
- Figures with no run behind them, or with studies missing from the footnote. [read, in part]
  - No log has model 3.C's Moon k = +0.48 with 0.28 m, or 4.A's +0.45. The saved tracks needed to refit them
    (`lapse_moon.py refit`) are not on this machine.
  - The footnotes at `carrying-the-flow.md:132` and `one-potential.md:169` leave out studies they use.
  - `curl_flows.py` writes no run folder, and the light_two_rays logs record no step.
- `rabbit-holes/clocks.md:18`: the row λ = 0, κ = 1 (2.35) was run without the lapse's Φ² term. `engine/metric.py:250`
  adds that term only when λ ≠ 0, but the footnote (`:24`) and formula (`:34`) say it is there. With the term the
  reviewer's algebra gives 5/3. Without it, 7/3 = 2.33 matches the run. [not rechecked]
- `two-checks.md:23`: "any frame rule ... under 1 part in 10¹¹". The flowGravity log has 0.9 to 2.6 × 10⁻⁸ for four
  of the rules. [read, in part]
- `turning-flow-curved.md:41` says 3.B at 1 Jupiter radius was "not run". It was run: −9.35 µas in
  lightTwoRays_2026-11-27_17-20-27. [read, in part]

**Part 5**

- That space from the flow alone gives Wilson and Mathews' dynamics is stated as a result: the key point (`:8`),
  `:476-477`, `still-open.md:59-60`, and `step-by-step.md:141-143`. Only later, at `:535-537`, does the page say
  it is "shown by an argument and checked in its pieces, not by solving for two bodies". The scorecard row and
  `from-outside.md:144-147` have it right. [read]
- `part5/index.md:532-533`: "A quarter of the flow's correction near a body in a tide comes that way", through the
  carried field. [not rechecked]
  - The reviewer finds that the quarter is the whole share of one term, X̂, of which only the TT part needs the
    field.
  - That part's share in a tide isn't known, and on the two-body grid it runs from 3/8 to 1.21.

**Part 7 and the dark-energy rabbit holes**

- The halo pages need a clock rate N that varies from place to place, which the model doesn't have. [read]
  - The model's N is 1: "In the flow model N = 1: those clocks fall freely", as N's hover and the "lapse" entry say.
  - `crossing-streams.md:44-46` says plainly that it "allows the model one more thing".
  - But `forming-halo.md:301-303` ("Flat space was enough"), `:313-315` ("The model describes the spacetime it makes")
    and `dark-energy-galaxies.md:162-163` present the result as the model's.
  - `still-open.md:67-69` has it right.
- `part7/light.md:118-119`: "Matter with dark energy fits to about the supernovae's own errors". A sum of 55.4 on 39
  degrees of freedom has a 4% chance. Also, `unified-fluid.md:98` says "about 39 would be a perfect fit": a perfect
  fit scores 0, and 39 is what a fit as good as the errors allow would score. [calc]
- `part7/light.md:200-202`. [rerun]
  - The footnote names a step of 0.002, and says the paths "agree with the paths at half that step to a part in a
    million".
  - The rerun has the step-0.002 reddening off by 1.6 to 3.4 parts in 10⁶ of z. The table's "better than 1 part in
    10⁶" holds only at the half step.
- `forming-halo.md:198-199`: the clock rates "shift by the same small amount, 1 part in 100 million". The reviewer
  reads 2 × 10⁻⁹ to 1.04 × 10⁻⁸ in the 10 December log. [not rechecked]

**The fluid and two-flow rabbit holes**

- `waves-streams.md:134-135`: with general relativity written exactly in the flow's time, the paths agree "to the
  accuracy of the arithmetic". [read]
  - The reference that the study calls exact (`flow_superposition.py:472`, `seam_smallest.Resliced`) builds its
    clocks from 1 − 2U + 2U² and leaves out the cross term, each body's potential lessened by the other's.
  - The seam studies' exact form, `ExactTime` in `seam_unit_lapse.py` (`:199`), has that term.
  - The reviewer finds that the 10 to 1 differences, 8 to 30 m, don't fall as the step is halved. With `ExactTime`
    they are 5.5, 11 and 4.6 m and fall four times a halving.
  - This is the cross term of the earlier review's open findings, now inside a reference the pages call exact.
- `crossing-streams.md:8` and `:46` call both results of the split "exact". The clock rule, "set by the mass outside",
  is the slow-matter limit. The study prints the exact relation, d ln N/dr = 4πG r(ρ + p_r/c²)/(c² − u²) (rerun,
  line 8). [read, rerun]
- `waves-wavelength.md:71-72`: 65 nanometres "is shorter than 14,000 km by a factor of about 10²⁰". It is
  1.4 × 10⁷ ÷ 6.5 × 10⁻⁸ = 2.2 × 10¹⁴. [calc]
- `waves-meaning.md:9`, a key point, and `:210-211`: "The model says empty space carries no energy". Model 7.1 gives
  space a density that doesn't thin, as the same page says at `:215-218`. [read]
- `waves-three-bodies.md:90-91`: "not quite fully dark anywhere on the simulation's seam". Densities were measured only
  at the two points where the pulls cancel. [not rechecked]
- `waves-meaning.md:83-84` and `:101-102` treat the intake in proportion to mass as a property of the picture.
  `waves-streams.md:57-58` calls it a rule chosen to set a free number. [not rechecked]
- `dense-space.md:293`: "The galaxy's own pull at the Sun is 2.1 × 10⁻¹⁰". That figure includes the halo. Elsewhere on
  the page "own pull" means stars and gas, which give 1.15 to 1.54 × 10⁻¹⁰. [not rechecked]
- `dense-space.md:529`: "a twentieth of what is needed". `:281` has 1/760, and the source has 1/500 for stars alone.
  [not rechecked]

**Symbols and Terms**

Every letter in an equation that the symbols table lists gets the table's hover text, on every page, unless the
table has a note for that page (`docs/javascripts/mathjax.js:16-29`). A letter with a subscript that has no entry of
its own falls back to the bare letter's text. A script listed each letter's uses against the pages' own definitions.
These hovers are wrong on the page where they appear [script, read]:

- κ reads "share in curved space" where it is the waves' constant: `waves-wavelength.md` (17 times),
  `waves-equation.md`, `incompressible-space.md`, `crossing-streams.md:170` and `waves-or-seams.md`. λ reads "share
  in the clocks" where it is a wavelength (`waves-wavelength.md:18`).
- ρ reads "The density of matter" where it is the density of space or of the unified fluid:
  `incompressible-space.md:133`, `waves-equation.md:26`, `waves-wavelength.md:14`, `unified-fluid.md:45` and
  `part7/index.md:43`.
- γ reads "space's metric" where it is the Lorentz factor, in `tools/simulator.md:83` and `tools/formats.md:39`.
- e₂, the energy's coefficient, reads "eccentricity" (`part5/index.md:479`, `conclusion/index.md:58`).
- On Part 5, M reads "the coordinate across a wave", but M is the total mass in about eight places there. N's note fires
  on the N of F_N.
- T reads "the flow's time" where it is a temperature (`part6/index.md:34`, `round-a-star.md:168`) or an orbit's
  period (`part1/tests/precession.md:55`). k_B falls back to k, "de Sitter fraction".
- Einstein's equation on `about/why.md:38`: G_μν reads "Newton's constant", T_μν "the flow's time" and the index ν "the
  mass ratio". R_μν on `from-outside.md:86` reads "radius".
- A reads "the binary's coefficient" where it is h̄⁰⁰ (`part5/index.md:358`), a constant of the fluid
  (`unified-fluid.md:47`) or a metric function (`part2/corrected-flow.md:59`).
- Further mismatches:
  - Q reads "quadrupole moment" where it is a volume a second (`incompressible-space.md:42`);
  - ω reads "turning rate" where it is the curl (`flows-with-curl.md:11`);
  - η reads "Nordtvedt's parameter" where it is a coordinate (`waves-streams.md:80`);
  - J reads "Jacobi's constant" for a Bessel function (`crossing-streams.md:169`) and for J_L on Part 5;
  - italic k reads "de Sitter fraction" where it is a wavenumber (`waves-equation.md:68`, `waves-streams.md:89`).
- Trivial: dΩ² in the metrics reads "turning rate". Index letters such as the k of Σ_k also get hovers.
- H, H_Λ and r₀ have no entries.
- "Reddening" and "redshift" are both used, and no page says they are one thing.

**Appendices and tools**

- `references/prior-work.md:3-6` says it compares each piece, but its table has no row for steps 2.3, 5.2 or 5.3, and
  7.1 appears only in a list. [read]
- `about/why.md:26` calls Part 6 "the last Part". Part 7 is now last. [read]
- `explanatory-notes/general-relativity.md:5` and `:38-40` state "more space near a mass" as a fact. The same note
  says space is flat for free-falling clocks (`:101-102`). [read]
- `explanatory-notes/energy-and-momentum.md:51`: "The total ... is always kept". This is not so in Part 7's expanding
  universe. [read]
- `explanatory-notes/units.md:107` says the players set the axis units. The explorer's View tab does
  (`about/players.md:47-49`). [read]
- `tools/running-your-own.md:102-110`: the model table stops at 4.1. [read]
- `tools/models.md`:
  - it has no row for model 1.1;
  - `:20` labels 1.2 with 1.1's feature;
  - several which-study rows leave studies out. [read, in part]
- `tools/results.md:86-95` files Part 7's runs under "Appendix C". [read]
- `conclusion/index.md:96` calls Results "every run behind the scorecard". It lists published runs only. [read]
- References:
  - there is no entry for Parikh's hep-th/0204107, cited at `part7/index.md:98` and `round-a-star.md:169`;
  - the Chernin entry omits its Part 7 uses;
  - Wilson and Mathews have no entry of their own.
  - [read]
- A study's labels are out of date (not a page).
  - `studies/second_order_timing.py:18`, `:20` and `:76-77` still call two of the seven flux pieces "not built (GR's)"
    and "not read (GR's)", and the rerun prints this.
  - Step W7 (4e35139, `second_order_odd_moments.py`) built both from the model, to 3 × 10⁻⁸ and 1.4 × 10⁻⁴
    (`notes/review/scratch/second_order_odd_moments.txt`).
  - Part 5's footnote and `from-outside.md:135` cite the timing study. [read, rerun]
- `part5/index.md:661` cites "Blanchet's review, eq. 483". The 2014 review's numbering may differ. [not checked
  against the source]

## Trivial findings

- `part1/black-holes.md:202-203`: "as long ... as the fall took, 1959 s". The fall took 1949.4 s (`:236`); 1959.2 s
  is the stay.
- `black-holes.md:159`: signals agree to "a ten-thousandth of a second". The log's largest difference is
  1.6 × 10⁻⁴ s. `:190` counts "1 of 12" rays ending further out, but that ray holds still.
- `rotating-black-holes.md:64` says "about 50°", and the caption at `:88` says 52°.
- The kerrPaths players date from 27 November, before the momentum step. The 11 December rerun was never published,
  though the difference is too small to see.
- `precession.md:40`: "takes about a hundredth off" should be "leaves about a hundredth".
- `four_tests.py:30` says that mercury takes about 10 minutes. The published run took 2,561 s.
- `waves-wavelength.md:44`: 505 nm rounds to 510. `dense-space.md:111` gives −1.99 for −1.985. `dense-space.md:444-445`
  says "γ of 2 to 3" where its table has 2.5 and 3.8. `incompressible-space.md:97-98` says "23 years" for 23.19 and
  22.53.
- `unified-fluid.md:127`: 3.3 Mpc is the small-α figure; the original gas gives 3.05. `unified-fluid.md:12` says
  "every size" where `:159-166` limits it to a clump of 1 Mpc.
- `waves-streams.md:97-99`: "within a degree or two ... 1% to 7% smaller". The log has 3.1° and +2.8% at (−2, 0.5).
  `:93-95`'s "4 parts in 100,000" is 11.8 at x = +0.40, and its "thirty-digit ... nineteen digits" appears in no study.
- `waves-equation.md:118-119`: "a whole number of wavelengths" should be whole multiples of 2πκ. `:56-57`'s "4 to 6
  parts in 100,000" is The Flow Corrected's figure for one case.
- `waves-meaning.md:188`: "about 27 times" comes to 30 from the page's own figures.
- `space-conservation.md:460-461`: the quickening's share "equal to u²/c²" is a decrease, and only 0.27 to 0.6 of u²/c²
  far out. `:351-355`: the right piece's density is not the start density ÷ (length × width²).
- `waves-streams.md` and `waves-equation.md` have no code footnote. The three-body figures are backed only by three
  run folders, `notes/review/scratch/three_run_check`, `three_run_places` and `three_run_tail`, which are untracked in
  the author's checkout and not in the repository. The figures match them.
- `part7/index.md:122`: "5.9 × 10⁻²⁷ kg/m³". 3H²Ω_Λ/8πG is 5.845 × 10⁻²⁷, which rounds to 5.8. [calc]
- `part7/index.md:54-55` gives Friedmann's equation without saying that it is the flat case.
- `dark-energy-galaxies.md:94`: "The study measured the turning". It was Newton's gravity plus the push, stepped
  directly, not the model in the simulator.
- `unified-fluid.md:197-198`: "within 40%", where 2.06 × 10⁻¹⁰ is 47% above 1.4 × 10⁻¹⁰.
- `round-a-star.md:6`: the seam rule "gives the right path". It was run for one radial throw.
- `part5/index.md:327`: "0.996" comes from the first experiment, which didn't carry ψ^xz and ψ^yz. With them it is
  about 0.995.
- `part5/index.md:150-151`: the far solution gives "the next corrections to it as well". `wave_source.py` checks how
  those corrections scale, (v/c)² and v/c (`:195-198`), not their values. Later sections do compare them.
- `part5/index.md:198` credits the octupole alone. The current quadrupole enters at the same order.
- `part5/index.md:644`: "about 18" of the waves' cycles is 18.5. `:554`'s "1 × 10⁻⁴" is 1.1 × 10⁻⁴ in the log.
- The −2.899x and −2.903x rows name no mass ratio.
- Part 5's Blanchet h^αβ (`:666`) has the opposite sign to the h at `:177`, and the page doesn't say so.
  [not rechecked]
- `seams/where.md:236` gives 11 m; the log has 12.01 m. `where.md:187`'s "about 8 parts in 10⁷" is 7.5.
- `seams/crossing.md:89` is headed "on average", but its first row says "at most". `crossing.md:116`'s "about as
  well" is 2 to 5 times further out.
- `step-by-step.md:19` words the crossing rule only for two bodies of the same kind.
- `conclusion/index.md:43` says "several bodies" for an Earth–Sun row.
- `corrected-flow.md:132` says "ends" where the table gives the furthest point.
- `turning-flow.md:48-59`: general relativity's "870.22 / 174.04 / 34.36 mas" are the simulation's own bending. The
  formula gives 875.4, 174.4 and 31.8. The "short by" column is unaffected.
- `bodies-moved-by-the-flow.md:43`: "to 1 part in 10⁴", where η = (4.4 ± 4.5) × 10⁻⁴ is about 1 in 2,000.
- "0.9997 at spin 0.5" (`step-by-step.md:117-123`) is the close orbit. The rerun gives 1.0000 for the far one.
- "The Moon's orbit turns half as fast" means the de Sitter part only.
- Part 6's footnote should also name `hawking_stretch.py`, which logs the power column. This corrects the earlier
  review, which said that no study computes it.

## Known and pending: stage 1 is on main but not on the pages

Commit e71f8ae (11 December) added `falling_pair.py`, `binary_through_flow.py`, `eccentric_light.py` and
`eccentric_moon.py`. No page cites them, and these lines still call the cases not run or argued:

- `part4/conclusion.md:37`, `:42`, `:45` and `:51`;
- `conclusion/index.md:53`;
- `step-by-step.md:172-173`;
- `still-open.md:12-18` and `:52-53`.

The results:

- `falling_pair.py` has two parts, and only the first tests the model. [read, rerun]
  - Part 1 takes one instant of a pair falling towards a third body. The rule's accelerations for the pair agree
    with Einstein, Infeld and Hoffmann's three-body equations (EIH) to 1.1 and 3.1 parts in 10⁴. General
    relativity's own harmonic metric, read the same way, agrees to 1.3 and 1.5 parts in 10⁴. So the model sits at the
    method's floor.
  - Part 2 steps EIH's equations, not the model. Its η = −4.70 × 10⁻⁵, where general relativity gives 0, is therefore
    general relativity's own result at the method's floor. The model's η rests on part 1.
  - The control, with no three-body terms, gives +1.98. That is η ≈ 1 on the standard scale (major finding 12).
- The stage-1 log of the binary stepped through the flow stays within 1.7 × 10⁻³ of EIH's first-order displacement
  over 3 orbits at e = 0.5. It was read in general relativity's time only.
- The eccentric Moon at e = 0.3 is 11.7 m off general relativity's 2,415 m at both steps, so this is not step error.
  At half the distance it is 0.26 m off. Eccentric light is within 1 µas. [the reviewer's reading of the logs]

## Checked and found sound

- Every figure on the Conclusion pages, the Synopsis and the scorecards of Parts 1 to 4 and 7 also appears on the page
  it comes from. [script]
- The Conclusion's scorecard rows for Parts 1 to 5 and 7 match the Part scorecards. [read]
- These figures agree wherever they appear [read]:
  - 43.01″ (but see Part 1 under Minor: it predates the corrected mass); 1.5 parts in 10⁸ for bending; 1.4272 s;
  - 12 cm; 9.0 km and 94 m; 26–52 m/s²; 9.6 mas;
  - k = −0.009; 2.7 cm and 0.5 mm;
  - 1.0000 ± 0.0001 and 1.00002; −2.903x against −2.899x (but see Numbers);
  - 4.A's 17%; −0.76 and −1.56 (but see major finding 12).
- Part 5's second order matches the logs and reruns:
  - e₂ = −2.784 and −2.112;
  - 1 part in 10⁴ and 1 part in 10⁷;
  - each of the seven flux pieces (but see Numbers on their sum);
  - 8151.17, 8141.92 and 8144.44 orbits;
  - "about 9 orbits".
  - The W7 log supports "about a tenth", 1 part in 100,000 and 1.4 parts in 10,000.
- Coefficients derived independently [calc]:
  - e₂(¼) = −2.7839;
  - f₂(¼) = −0.10407;
  - the first-order chirp term −2.8988.
- Part 7's figures [calc, rerun]:
  - 1.8 × 10⁻¹⁸ s⁻¹ (the density is 5.845 × 10⁻²⁷ kg/m³; see Trivial);
  - 17.5 billion light years;
  - 13.80 and 9.67 billion years; 7.7 billion years;
  - 111 pc, and 1.4 to 1.8 Mpc with 136 to 171 km/s;
  - the seam to better than 1 in 10⁷; the horizon rate to 4 parts in 10⁸; 2 × 10⁻³⁰ K;
  - reddening to better than 1 in 10⁶ (at the half step);
  - Pantheon 55 and 1,469, with a best share of 0.715.
  - The Part 7 reviewer also found these sound:
    - the spacetimes: flat Friedmann, de Sitter, and Schwarzschild–de Sitter both ways;
    - the seam needing no matter on it, and its proper time, 9.522671 against 9.522670;
    - every figure on Light Across the Universe: z = 1.588, 5.85 billion light years at 4.06 billion years, the
      horizons, and Pantheon's 49.7;
    - the Sun's stretch of 6 × 10⁻¹⁶;
    - the dark-energy rabbit holes' tables, apart from the shifts named above.
- Part 1, from the reviewer, spot-checked:
  - every table and caption figure against its summary.log or checks.log, apart from the cells named above: the apple,
    the orbit, the crossing, the seven clock rates, the redshift, bending, precession and Shapiro tables, and the
    black hole's signals and probe;
  - the black-hole and white-hole times, by calculation;
  - Kerr's 23.4°, 30.5°, 26.4°, 37° and 74°, the light's 1 part in 10⁵ from its finite start, and the orbits' error
    falling by 4 a halving;
  - the bending derivation, the conclusion's derivation box and the hypothesis's figures.
- Part 2 and the Interlude, from the reviewer, spot-checked:
  - every figure on Part 2's scorecard except Jupiter's;
  - the three-body, hollow-sphere, potential-flow, curved-space and corrected-flow figures against their logs;
  - the corrected flow's formulas;
  - every seam table, except the cells named above.
- Parts 3, 4 and 6, from the reviewer, spot-checked:
  - 2.10′ and 3.53 m a year; the A coefficients; the 3 − 8ν advance; frame dragging;
  - every Hawking temperature, peeling rate and power, and the Unruh argument;
  - the figures on the 2.A, 2.B, 3.A, 3.B, 4.B, split, one-time-or-many, step-and-geodesic and flows-with-curl pages.
- Part 5 before its second order, from the reviewer, spot-checked:
  - 5.A's figures;
  - the losses of energy and radius, Hulse–Taylor, the eccentric orbits, k, the field's balance and the tail;
  - the counts of orbits and the distances;
  - the wave equation, the quadrupole formula, the harmonics, and Peters and Mathews' rate.
- The fluid and two-flow rabbit holes, from the reviewer, spot-checked:
  - Incompressible Space; Added Flows' 74 m/s² and its 5.2 and 2.6 parts in 10⁹;
  - unified-fluid's and crossing-streams' figures against the reruns. J₁(z)/√r solves the wave equation exactly;
  - dense-space's halo formulas and tables, space-conservation's tables, and the two-flow logs and three-body tables;
  - `objectives.md:84` and `:107-110` and the rabbit-holes index, apart from major finding 7.
- The site builds with no warnings other than the expected viewer links. The two pages outside the menu are stubs for
  moved pages. [build]
- Appendix figures:
  - the Explanatory Notes' figures were recalculated;
  - every link in `results.md` resolves;
  - every class in `models.md` exists;
  - the Rabbit Holes ratings match their pages.
  - [reviewer, spot-checked]

## The reruns

Each study ran on 56008ac and wrote to the worktree's `logs/`.

| Study | Time | Against the pages |
| --- | --- | --- |
| ball_law | 1 s | all four checks exact; 3.2 × 10⁻¹⁷³ ✓ |
| constraints | 20 s | 13% and 82% ✓; curved space max 6.9 × 10⁻¹⁰, against the pages' 9 parts in 10¹⁰ (random points) ✓ |
| field_from_bodies | 17 s | −6 (−4, −2); 0.28 off ✓ |
| second_order_space, _field, _flow, _feedback, _quadrupole, _flux | 5–95 s | reproduce the published logs ✓ |
| second_order_energy | 281 s | −2.783854, −2.111979; Wilson and Mathews' e₂ formula ✓ |
| second_order_phasing | 1 s | 2.576 orbits (page: "about 2.5") |
| second_order_timing | 1 s | −0.1041; 9.26 and 6.74 orbits ✓; stale labels |
| wave_field_pn | 17 s | −4.44047, against general relativity's −4.44048 ✓ |
| universe_light | 19 s | reddening, Pantheon, ages and horizons ✓ |
| dark_energy_runs, _checks, _pair_runs | 8–66 s | seam, Local Group, horizon rate, 4,038 solar masses a year ✓ |
| falling_pair | 8 s | the rule within 1.1 and 3.1 × 10⁻⁴ of EIH; EIH stepped gives η = −4.70 × 10⁻⁵ (no page cites it) |
| kerr_momentum_step | 15 s | the error falls by 4 a halving, and by 2 for the velocity step ✓ |
| unified_fluid | 30 s | 71 kpc, 564 kpc, 3.3 Mpc, Pantheon 55.4 ✓ |
| crossing_streams | 24 s | 0.30 GeV/cm³; orbits to 1.5 × 10⁻⁵ ✓ |
| space_as_substance | 21 s | 17.1% (the rate); 4,038 solar masses a year ✓ |
| eccentric_bodies | 25 s | 1–3 × 10⁻⁸ of the body's speed at the nearest ring ✓ |
| three_dials | stopped at 300 s | its notes say "under a minute"; the first step matches the published run |
| binary_regularized | 63 s | without rule 5, a third of general relativity's turning ✓ |
| frame_dragging | 151 s | odd part / Kerr 1.0000 and 0.9997 ✓ |
| four_tests (bending, shapiro) | stopped at 600 s | bending at 700,000 km 8.43829 × 10⁻⁶ rad, where the page has the old mass's 8.44079 × 10⁻⁶; the model still agrees with general relativity to 1.5 × 10⁻⁸; Shapiro not reached |

## Not covered

- The literature was not checked against its sources. That includes Chernin and others' 1.3 to 1.6 million parsecs,
  Scolnic's 0.70 ± 0.02, the double pulsar's second-order advance, and Blanchet's equation numbers.
- These long studies were not rerun:
  - the second-order grid studies;
  - forming_halo, which was read from its 10 December log;
  - four_tests.py's century of Mercury, which needs about 43 minutes.
- The saved Moon tracks that `lapse_moon.py refit` needs are not on this machine. So model 3.C's +0.48 and 4.A's +0.45
  are unconfirmed.
- Findings marked [not rechecked] rest on a reviewer's reading of a log that I did not open. Most of those logs are in
  the author's `logs/` folder, not in the published runs.
- These were not reached:
  - Added Flows' lunar-ranging and Jupiter figures against their runs;
  - the holeMaps and whiteHoles logs line by line, which were checked by calculation only;
  - other uses of `Resliced` on `seams/where.md`;
  - the fall-from-rest figures in `part2/multiple-bodies.md`.

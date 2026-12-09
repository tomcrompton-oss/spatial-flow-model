# Prior Work

How much of the model has been done before? Its physics is general relativity, by construction, so the question is
which descriptions and constructions are already in the published literature. This page compares each piece,
numbered as in [The Model, Step by Step](../conclusion/step-by-step.md), with what a full search of the literature
found. [How far the search went](#how-far-the-search-went), at the end, says what was searched and what could not be
read. Where a piece is marked "not found", that means it was not found in that search, not that it cannot exist.

## Piece by piece

Each piece has one of three verdicts. **Published** means the piece, or something equivalent to it, is in the
literature. **Partly published** means the idea or the framework is there, but not in the form the model uses, or
not for several bodies. **Not found** means nothing equivalent turned up.

| Piece of the model | What is published | Verdict, and how new it is here |
| --- | --- | --- |
| One body: space flows in at the escape speed through flat space, and motion through it is special relativity (steps 1.1–1.2) | Painlevé (1921) and Gullstrand (1922); Hamilton and Lisle's [river model of black holes](https://arxiv.org/abs/gr-qc/0411060); Martel and Poisson, [Regular coordinate systems for Schwarzschild and other spherical spacetimes](https://arxiv.org/abs/gr-qc/0001069), a teaching paper in the *American Journal of Physics*; Braeck and Grøn, [A river model of space](https://arxiv.org/abs/1204.0419); Visser, [Heuristic approach to the Schwarzschild geometry](https://arxiv.org/abs/gr-qc/0309072), which builds the one-body flow from Newton's gravity and freely falling frames, much as Part 1 does; Czerniawski, [What is wrong with Schwarzschild's coordinates?](https://arxiv.org/abs/gr-qc/0201037), and Pössel, [Deriving the Schwarzschild solution from a local Newtonian limit](https://arxiv.org/abs/2009.03738), which derive the one-body metric in this form from Newton's free fall and the equivalence principle; Jaén and Molina, [Rigid motions and generalized Newtonian gravitation](https://arxiv.org/abs/1210.1137) and [On the meaning of Painlevé–Gullstrand synchronization](https://arxiv.org/abs/1505.01291). Hamilton's own animations, and his [paper on seeing inside a black hole](https://arxiv.org/abs/1012.4043), show the flow for one hole. | **Published.** Part 1's step-by-step simulation is a way to show it, not new physics. Visser warns that the flat flow is exact for one body but is only an approximation in general, and Kassner ([*European Journal of Physics*, 2015](https://doi.org/10.1088/0143-0807/36/6/065031)) is reported to point out that the route from Newton reaches the exact metric only because two errors cancel. Kassner's paper was not read beyond its abstract. |
| A spinning body's twist (step 1.3) | Hamilton and Lisle; Doran, [A new form of the Kerr solution](https://arxiv.org/abs/gr-qc/9910099); Natário, [Painlevé–Gullstrand coordinates for the Kerr solution](https://arxiv.org/abs/0805.0206). For Kerr, no flat or conformally flat slicing has been found, and theorems rule them out under stated assumptions: [Garat and Price (2000)](https://arxiv.org/abs/gr-qc/0002013) for slices that share the hole's symmetry about its axis and become Schwarzschild's when the spin goes to zero, [Valiente Kroon (2004)](https://arxiv.org/abs/gr-qc/0310048) for maximal slices that are not boosted, and [De Felice and others (2019)](https://arxiv.org/abs/1908.03456) order by order in the spin. [Visser and Liberati (2022)](https://arxiv.org/abs/2210.11057) show how close a form of Kerr with clocks keeping free-fall time can come. | **Published.** Kerr's obstruction comes from one body's spin. Step 2.2 finds that space can't stay flat for two bodies without spin, which is a separate result (see the row on flat space below). |
| A spinning body as a swirl in the flow, with flat space and clocks slowed only by their speed (step 4.2) | Baines, Berry, Simpson and Visser, [Painlevé–Gullstrand form of the Lense–Thirring spacetime](https://arxiv.org/abs/2006.14258), and their later papers on it, all for one body. For several bodies, the nearest is the spin term in the Bowen–York initial data for black-hole binaries, which has the same form as the swirl and can be added body by body ([Cook's review, section 3.1](https://arxiv.org/abs/gr-qc/0007085)). | **Published for one body; partly published for several.** The Bowen–York term is used only to start a numerical run. Its space is not flat but flat up to an overall scale, and its clocks are not slowed only by their speed. A swirl for several moving bodies, with flat space and free-fall clocks, used to move the bodies, wasn't found. Costa and Natário, [Frame-dragging: meaning, myths and misconceptions](https://arxiv.org/abs/2109.14641), warn that frame dragging is a turning of observers and of the compass of inertia, not a whirlpool that carries bodies round; the swirl here is the flow of the observers, which fits their account. |
| Flat space, clocks keeping the flow's time, and a flow that is the slope of a potential, which keeps Bernoulli's equation (steps 2.1, 3.1, 3.2) | Natário, [Newtonian limits of warp drive spacetimes](https://arxiv.org/abs/gr-qc/0408085) (2006): he calls a metric of exactly this form a "Newtonian spacetime". Its observers fall freely in a potential given by Bernoulli's equation, the same equation as step 3.2's, and he shows without approximation that this potential obeys Poisson's equation with the matter as its source. His examples are one body (Painlevé and Gullstrand's form), a flat expanding universe and a warp drive. Natário's earlier [Warp drive with zero expansion](https://arxiv.org/abs/gr-qc/0110086) allows any flow. Jaén and Molina (2015, above) set out a general family of flat, flowing metrics whose time is the action of free fall, but work out only one body. Sarieddine, [Newtonian and post-Newtonian aspects of mimetic gravity](https://arxiv.org/abs/2309.16367), meets the same Bernoulli equation for a free-fall time in a modified theory, at Newton's order. | **Partly published.** The framework, and the Bernoulli equation for the flow, are published. The model's use of it wasn't found: a flow solved for several point masses, with seams between their regions (step 2.1), and a moving body carrying its own space (step 3.1). The equation step 2.1 solves for bodies at rest is the one for orbits of zero energy about fixed centres, whose solution in Euler's problem of two fixed centres is known ([Biscani and Izzo, 2016](https://arxiv.org/abs/1510.07959)); its use as a flow of space, with seams, wasn't found. |
| Space can't stay flat for two bodies beyond Newton, and Einstein's Hamiltonian constraint fixes how it curves (step 2.2) | Flat slices are known to exist for one round body or any round distribution of matter, under conditions: [Guven and Ó Murchadha (1999)](https://arxiv.org/abs/gr-qc/9905014) and [Herrero and Morales-Lladosa (2010)](https://arxiv.org/abs/1006.3182). Bray, Hamm, Hirsch, Wheeler and Zhang, [Flatly foliated relativity](https://arxiv.org/abs/1911.00967), impose flat slices on general relativity and get a different theory, one without gravitational waves. Barzegar, Buchert and Vigneron ([2026](https://arxiv.org/abs/2602.16495)) prove that a flat flowing metric whose flow is the slope of a potential with no sources, and which is flat far away in their sense, is empty space. | **Not found for several bodies.** The flat form failing is expected from these results, but a test of it for two bodies, finding that it fails at the first order beyond Newton and by how much, wasn't found. |
| Clocks keep free-fall time, and time is the action of free fall from rest (steps 1.2, 2.1, 3.2) | Bini, Geralico and Jantzen, [Separable geodesic action slicing in stationary spacetimes](https://arxiv.org/abs/1408.5259): unit lapse, observers falling freely from rest far away, Painlevé–Gullstrand and Doran as cases. Only for stationary spacetimes whose geodesics separate. Natário 2006 and Jaén and Molina 2015, above. | **Partly published.** The idea is known. Using it for several moving bodies, one potential for the whole plane (step 3.2), wasn't found. |
| The same slicing at the first order beyond Newton (step 3.3) | For dust in cosmology, not for point masses: Matarrese and Terranova, [Post-Newtonian cosmological dynamics in Lagrangian coordinates](https://arxiv.org/abs/astro-ph/9511093), with coordinates moving with the matter and Raychaudhuri's equation central; Rampf and Wiegand, [Relativistic Lagrangian displacement field and tensor perturbations](https://arxiv.org/abs/1409.2688), who write the metric of dust with no vorticity in the flowing form with free-fall clocks; and Buchert, [Direct correspondence between Newtonian gravitation and general relativity](https://arxiv.org/abs/2306.12253). Two papers explain why the post-Newtonian literature does not reach this time: Clifton, Gallagher, Goldberg and Malik, [Viable gauge choices in cosmologies with nonlinear structures](https://arxiv.org/abs/2001.00394), say that the free-fall time differs from the usual post-Newtonian time by too much to be reached by the small changes of coordinates that post-Newtonian theory allows; and Hartong and Musaeus ([2024](https://arxiv.org/abs/2311.07546)) exclude it from their class of post-Newtonian gauges for the same reason. | **Not found for point masses.** The nearest work is for cosmological dust, where the free-falling observers are the matter itself. General relativity's first post-Newtonian metric for several point masses, written in the time of observers falling freely in empty space, wasn't found. The two papers on gauges support this page's own reading below: the free-fall time lies outside the changes of time that the post-Newtonian literature makes. |
| Gullstrand–Painlevé coordinates for the Solar System at the first order beyond Newton | Xie and Kopeikin, [Reference frames, gauge transformations and gravitomagnetism in the post-Newtonian theory of the lunar motion](https://arxiv.org/abs/0905.2424), and Kopeikin and Xie, [Post-Newtonian reference frames for advanced theory of the lunar motion](https://arxiv.org/abs/0902.2416): a family of gauges for the Sun, Earth and Moon, one case of which they call Gullstrand–Painlevé | **Not the same thing.** Their Gullstrand–Painlevé case is a choice of spatial coordinates within the usual slicing: their clocks are slowed by the potential, as in general relativity's usual form, and there is no flow of the size $\sqrt{2GM/r}$. They note that these coordinates had not been used in celestial mechanics. None of the papers citing them goes further. |
| Space from Einstein's Hamiltonian constraint (step 2.2); the flow's corrections from the momentum constraint and Raychaudhuri's equation (step 3.3) | The 3+1 (ADM) formalism; general relativity's first post-Newtonian metric (Einstein, Infeld and Hoffmann; Blanchet and Damour; Will's framework), whose vector potential is step 3.3's moving potentials | **Published** as equations. The many-body metric written out in this slicing wasn't found (see step 3.3 above). |
| Bodies moved with their own singular terms averaged away (step 4.1) | Hadamard's finite part; Blanchet and Faye, [Hadamard regularization](https://arxiv.org/abs/gr-qc/0004008) | **Published.** |
| The radiation reaction, entering through the flow (step 5.1) | The Burke–Thorne potential (Burke, 1971). Every gauge found puts the reaction in the rate of clocks or directly in the bodies' accelerations (Blanchet's [review](https://arxiv.org/abs/1310.1528); the Iyer–Will family of gauges). | **The potential is published. Putting it into the flow wasn't found.** In the model it is a change of the time coordinate at the fifth order in $1/c$, so it is general relativity's reaction written another way, not new physics. |
| Seams and folds ([Seams](../seams/index.md)) | Unit-lapse (geodesic) slicing is known in numerical relativity to fail, because the free-falling observers who carry the coordinates are drawn together and their paths cross after a finite time ([Baumgarte and Shapiro, 2003](https://arxiv.org/abs/gr-qc/0211028), after Smarr and York, 1978). The same failure is known for dust: in collapsing dust written in a generalized Painlevé–Gullstrand form, where the crossings are treated as shock waves ([Lasky, Lun and Burston, 2006](https://arxiv.org/abs/gr-qc/0606003)); in the relativistic Hamilton–Jacobi equation for cosmic dust, whose potential can have many values ([Stewart, Salopek and Croudace, 1994](https://arxiv.org/abs/astro-ph/9403053)); and in "mimetic" theories, whose extra field is a free-fall time and forms caustics ([Babichev and Ramazanov, 2017](https://arxiv.org/abs/1704.03367)). Faraoni and Vachon, [When Painlevé–Gullstrand coordinates fail](https://arxiv.org/abs/2006.10827), cover one body. | **Published.** The folds an eccentric binary's flow has are a property of the slicing, not of the flow picture. A seam that joins two bodies' regions of flow, and the rule for crossing it, weren't found for gravitating bodies. In mathematics, a solution of this kind of equation with several sources, kinked where the regions meet, is the standard "first arrival" solution (Runborg, 2000). |
| Both bodies' flows kept at once, as two streams or as two waves added ([Two Flows at Once](../rabbit-holes/superposition.md)) | The Schrödinger method in cosmology, for dust whose streams cross ([Widrow and Kaiser, 1993](https://doi.org/10.1086/187073); [Uhlemann, Kopp and Haugg, 2014](https://arxiv.org/abs/1403.5567)); Gough and Uhlemann, [Making (dark matter) waves](https://arxiv.org/abs/2206.11918), who write the wave as a sum of one wave for each stream, as the rabbit hole does, and link the focus to Berry's integrals; many-valued solutions of the ray equation (Runborg, 2000); Berry's wave at a focus on a line (1969). The tail behind a mass, where streams meet on a line, is published for a stream of dark matter passing the Sun: [Sikivie and Wick (2002)](https://arxiv.org/abs/astro-ph/0203448), and as a wave, [Kim and Lenoci (2022)](https://arxiv.org/abs/2112.05718). | **Published for dark matter; not found for a flow of space.** The construction is the cosmologists'. In their tail, the streams come from a uniform flow, where here they fall from rest far away, so the details differ. |
| Flowing space as a fluid, and Hawking's temperature from the flow (Part 6) | Unruh (1981) and Visser, [Acoustic black holes](https://arxiv.org/abs/gr-qc/9712010): the acoustic metric has the Painlevé–Gullstrand form, needs a flow with no curl, and its horizon's temperature is set by the flow's gradient; Visser, [Essential and inessential features of Hawking radiation](https://arxiv.org/abs/hep-th/0106111), who writes general relativity's round metrics in this flowing form and gets Hawking's temperature from the flow's gradient at the horizon, without Einstein's equations; Barceló, Liberati, Sonego and Visser, [Minimal conditions for the existence of a Hawking-like flux](https://arxiv.org/abs/1011.5593), who show that the temperature is set by how fast outgoing light peels away from the horizon, the quantity Part 6's run measures; Parikh and Wilczek, [Hawking radiation as tunneling](https://arxiv.org/abs/hep-th/9907001), in Painlevé's coordinates. Analogue "binaries" exist, but not as gravity: two fixed sinks whose flows are added ([Assumpcao and others, 2018](https://arxiv.org/abs/1806.07909)), and vortices in a fluid of light that attract by a force that is not Newton's ([Solnyshkov and others, 2024](https://arxiv.org/abs/2309.06269)). | **Published.** Part 6 restates it for this model's flow. |
| A gravitational wave as a flow through flat space (Part 5) | That free test masses in a wave move apart at a speed set by the rate of change of the strain is textbook ([Flanagan and Hughes, 2005](https://arxiv.org/abs/gr-qc/0501041)). The usual frame for a detector, though, has clocks slowed by the wave ([Rakhmanov, 2005](https://arxiv.org/abs/gr-qc/0406009)). Jaén and Molina, [Rigid covariance as a natural extension of Painlevé–Gullstrand space-times: gravitational waves](https://arxiv.org/abs/1611.08090) (2017), try to put a travelling plane wave into Painlevé and Gullstrand's form and find that flat space cannot hold it: they need an extra term in space's metric. Jaén, [Rigid covariance, equivalence principle and Fermi rigid coordinates](https://arxiv.org/abs/1807.06344) (2018), continues it. | **Partly published.** Jaén and Molina's obstruction is the one Part 5 meets for a wave travelling across the plane (model 5.A), reached by another route. The wave through the plane written as flat space with a shearing flow and clocks slowed only by their speed, and Part 5's curved space for the wave across it, weren't found. Both hold to first order in the wave's strain. |

## What looks new

The search changes one thing from this page's earlier version. The flat, flowing metric with a flow that is the
slope of a potential, and its Bernoulli equation, turn out to be published as a general framework (Natário, 2006).
So what looks new is narrower: not the framework, but what is built with it.

- **One free-falling flow for several moving bodies.** Natário's framework, Jaén and Molina's, and Bini, Geralico
  and Jantzen's all treat one body, a stationary spacetime, an expanding universe or a warp bubble. A flow for
  several point masses, solved as one potential with seams between the bodies' regions, wasn't found, and nor was
  the test that finds flat space failing between two bodies at the first order beyond Newton. The mathematics is
  standard; this use of it seems not to be.
- **General relativity's many-body first post-Newtonian metric with clocks slowed only by their speed through space
  and Einstein's curved space, written out**, with the flow's corrections shown to be the momentum constraint and
  Raychaudhuri's equation in this slicing. The nearest published work is for cosmological dust. Kopeikin and Xie's
  gauge family, the likeliest place for an equivalent, turns out not to be one. A second likely place was a
  post-Newtonian expansion of a theory in which clocks are forced to keep a single time (Lin, Mukohyama, Wang and
  Zhu, [2014](https://arxiv.org/abs/1310.6666)). It is not one either: it treats a fluid, not point masses, and its
  metric has the usual sizes. The reason may be the size of the change. The free-fall time gives the metric a term
  that mixes time and space and is as large as the flow's speed over $c$. The usual post-Newtonian forms keep that
  term at the cube of the bodies' speeds over $c$, so the free-fall time lies outside the changes of time that the
  post-Newtonian literature makes. Clifton and others (2020) and Hartong and Musaeus (2024) say the same in their own
  terms. This is new in presentation, not in physics.
- **The radiation reaction and several bodies' spins carried in the flow.** Both are general relativity's, written in
  this time. Neither was found written this way.
- **The catalogue of rules that fail.** Flows added as vectors, the flow along $g$, the potential flow with flat
  space, the flow's pattern taken along, the turning flow, flat and curved, and each body in the others' flow: each
  run against lunar ranging, Cassini, radio telescopes past Jupiter, binary pulsars and the Nordtvedt test, with what
  each failure says the flow needs. Each Part's conclusion has its scorecard
  ([Part 2](../part2/conclusion.md), [Part 3](../part3/conclusion.md), [Part 4](../part4/conclusion.md)). Single rules
  turn up elsewhere, used in passing: flows added as vectors in Cahill's theory and in an analogue of a binary, and a
  moving hole made by adding a steady flow to its own, which its authors note is not an exact solution
  ([Praveen and Kothawala, 2026](https://arxiv.org/abs/2608.28029)). Nothing like the catalogue, with each rule
  tested and the reason for each failure found, was found. It is the most distinctive part of this work.
- **The simulation.** Particles and light stepped through each version of the flow, and compared with exact general
  relativity, its post-Newtonian equations and measurement. The published visualisations of flowing space found are
  all for one body. Useful as a test bed; code, not a claim.

## What isn't new

- The physics: the model is general relativity.
- Each equation taken alone.
- The river picture of one body, spinning or not.
- The flat, flowing form of the metric for any flow, its constraint equations, and the Bernoulli equation for a flow
  that is the slope of a potential.
- A slowly spinning body as a swirl in a flat flow.
- Einstein's equations split into space and time, and general relativity's first post-Newtonian metric for several
  bodies.
- Point masses moved with their own singular terms averaged away.
- The Burke–Thorne potential for the radiation reaction.
- That free-fall time fails where the paths of free fall cross.
- Several streams of dust kept at once as a sum of waves, and the focus of a stream behind a mass.
- Hawking and Unruh radiation from a flow, and the analogy with sound in a moving fluid.
- The expanding universe, and a body in a universe with dark energy, written as a flow in flat space, and the
  secondary infall that builds a halo of cold dark matter.
- That flat space cannot hold a gravitational wave travelling across it in Painlevé and Gullstrand's form.

## Other flowing-space proposals

Other writers have described gravity as flowing space. What separates them from the model here is one question: does
the proposal predict anything that general relativity doesn't? The model here does not. Every version of it that
survives the tests is general relativity, described in the time of its free-falling observers.

**Cahill's "dynamical 3-space"** ([review](https://arxiv.org/abs/0705.4146)) gives space a velocity field with an
equation of its own, and uses the same flat, flowing metric for clocks and light. It is put forward as a replacement
for general relativity, and it is not accepted in mainstream physics. Its equation has an extra term with a new
constant, which Cahill identifies with the fine structure constant and uses to explain what is usually put down to
dark matter. Without that term, and for bodies at rest with a flow that has no swirl, his equation is the one that the
potential flow obeys in flat space (step 2.1). Part 2 finds that this flow fails lunar laser ranging and light past
Jupiter. General relativity mends the flow by curving space. Cahill's theory adds a term to the flow's equation
instead. Cahill has also proposed that the flows of several bodies add as vectors
([2004](https://arxiv.org/abs/physics/0407133)), the first rule that The Two Body Problem tries and rejects, and a
note by T. D. Martin ([2004](https://arxiv.org/abs/gr-qc/0407059)) criticises it.

**Martin's "spatial flows"** ([1998](https://arxiv.org/abs/gr-qc/9806033)) read the one-body solution as space
flowing at the speed of free fall from rest far away, as Part 1 does, and say that for one body this is general
relativity in other coordinates. For two bodies Martin proposes that the flow is still at the point between them
where their pulls cancel, so that a clock there is not slowed at all. He proposes sending a clock on a satellite
through that point for the Earth and the Sun, where the difference from general relativity's usual answer would be
1 part in 10⁸. For two equal bodies, a flow that is still at that point is what adding the two flows as vectors
gives, which is the first rule that The Two Body Problem tries and rejects. The model here goes the other way: at that point its space still moves fast
([The Two Body Problem](../part2/two-body-problem.md)), its clocks keep general relativity's rates, and nothing that
can be measured differs.

**Flatly foliated relativity** ([Bray and others, 2019](https://arxiv.org/abs/1911.00967)) keeps space flat by
rule and lets that change the theory. It is a mathematical study, not a claim about nature, and it has no
gravitational waves. The model here makes the opposite choice: where flat space fails, it lets space curve as
general relativity says.

Ellis's ["Ether flow through a drainhole"](https://doi.org/10.1063/1.1666161) (1973) is an earlier reading of a
different solution as a flow; it is for one object. Other proposals found were not published in journals and treat one body.

## How far the search went

The search was made in December 2026 and covered the published literature in English that is indexed by the main
physics databases. It went as follows.

- **Sources.** INSPIRE, the physics literature database, was the main tool: its search by keyword and by the full
  text of papers, and its lists of the papers that cite a given paper. Semantic Scholar's citation lists were used
  where they could be reached, and arXiv's own pages for abstracts and full texts. NASA ADS, and the teaching
  journals (the *American Journal of Physics* and the *European Journal of Physics*), were reached through web
  searches, not searched directly. arXiv's search service refused requests for much of the time, so keyword searches
  went through INSPIRE, which covers less of mathematics and of physics teaching.
- **Citations followed forward.** Every paper citing these was listed and its title read, and the abstracts of the
  likely ones were read: Hamilton and Lisle (137 on INSPIRE, 164 on Semantic Scholar); Martel and Poisson (212);
  Visser's *Acoustic black holes* (746); the review *Analogue gravity* by Barceló, Liberati and Visser (1,554);
  Parikh and Wilczek (1,982); Baines, Berry, Simpson and Visser (43); Natário's warp drive (84); Lin, Mukohyama, Wang
  and Zhu (58); Kopeikin and Xie (about 20); and the papers by Visser, Czerniawski, Braeck and Grøn, Jaén and Molina,
  Bini, Geralico and Jantzen, and Matarrese and Terranova.
- **Citations followed back.** The reference lists of the closest papers were read, and the likely references
  followed. This is how Natário's 2006 paper, cited only nine times, was found.
- **What was read.** About 270 papers were considered, each by title, abstract or full text. The full texts of the
  closest were read, among them Natário 2006, Jaén and Molina 2015 and 2017, Clifton and others, Costa and Natário,
  Kim and Lenoci, the relevant sections of Baumgarte and Shapiro and of Cook's review, and the 2011 version of the
  *Analogue gravity* review.
- **What could not be read.** Papers with no free copy: Unruh (1981), Burke (1971) and Burke and Thorne, Bowen and
  York (1980), Smarr and York (1978), Iyer and Will, Widrow and Kaiser (1993), Nurowski, Schücking and Trautman
  (1999), Kassner (2015, abstract only), and the books by Kopeikin, Efroimsky and Kaplan, by Taylor, Wheeler and
  Bertschinger (*Exploring Black Holes*, with its "rain" coordinates), and by Novello, Visser and Volovik
  (*Artificial Black Holes*). These are cited from what other papers say of them.
- **What was not searched.** Books in general, theses (except one), conference talks, the literature on
  gravitational-wave detectors beyond the papers named above, and work not in English.

The paper-by-paper working list, with how each paper was found and what was read, is kept outside the website, in
the project's `notes/review/scratch/prior-work-review/` folder.

## In short

| | How new |
| --- | --- |
| Physics | Nothing: it is general relativity |
| Formalism | Little: the flat, flowing, free-fall framework is published. Its solution for several moving bodies, with seams, and the many-body first post-Newtonian metric in this time were not found |
| Presentation and computation | Moderately: the step-by-step construction, the catalogue of failing rules, and the tests run in the flow picture |

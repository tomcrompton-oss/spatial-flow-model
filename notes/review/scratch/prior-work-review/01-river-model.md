# 01 — Gullstrand–Painlevé coordinates, the river model, and teaching accounts

Searcher's slice: everything citing the river-model papers already on the Prior Work page, teaching papers (AJP,
EJP, Phys. Teacher, Phys. Educ.), books and online explainers, simulations and visualisations of the flow, and other
"space flows" proposals. Searched 9 December 2026.

## 1. Summary

**Bottom line: nothing found extends the river or Painlevé–Gullstrand flowing-space picture to two or more separate
bodies, to binaries, or to the post-Newtonian solar system.** Every citing paper (about 140 for Hamilton–Lisle and 210
for Martel–Poisson, all titles scanned) and every teaching paper found treats one spherical or one rotating body, or a
cosmology, or a body inside a cosmology. The nearest things are listed below.

- **Several flows combined in one PG flow (nearest to 2.1), but only concentric ones.** In Schwarzschild–de Sitter
  the PG flow speed obeys v² = 2M/r + H²r², so the *squares* of the two flows add, not the vectors
  ([Volovik 2023, 2209.02698](https://arxiv.org/abs/2209.02698); [Braeck & Grøn 2013, 1204.0419](https://arxiv.org/abs/1204.0419)).
  Nandra, Lasenby & Hobson ([1104.4447](https://arxiv.org/abs/1104.4447)) put a point mass inside an expanding
  universe in "physical" non-comoving coordinates of PG type. Both are spherically symmetric: one centre, not several
  bodies.
- **A moving black hole made by adding a flow as a vector (relevant to the catalogue of failing rules).** Praveen &
  Kothawala 2026 ([2608.28029](https://arxiv.org/abs/2608.28029)) move a PG black hole by adding a uniform velocity
  to the river flow (v = −√(2M/r) r̂ − v₀ ẑ). They say plainly that the result is not a vacuum solution and has a
  non-zero Einstein tensor. That is the "flows added as vectors" rule, used here as a stand-in metric for
  dynamical-friction numerics. It is a single body.
- **A general framework for flat slices with a velocity field and a Hamilton–Jacobi potential (closest to 3.2 as
  formalism).** Jaén & Molina ([1505.01291](https://arxiv.org/abs/1505.01291), building on
  [1210.1137](https://arxiv.org/abs/1210.1137)) write a family of metrics with flat slices, a geodesic velocity
  field v_g and a scalar potential τ_g. The scalar potential is the proper time and is identified with the
  Hamilton–Jacobi action. The framework assumes no symmetry and allows time dependence, but the only worked example
  is Schwarzschild, and it contains no many-body solution and no post-Newtonian check. The Prior Work page's
  description ("work the case of one spherical body") is fair. It could add that their framework is general and ties
  the clock time to the Hamilton–Jacobi action.
- **Flat slices imposed as a theory (relevant to 2.2).** Bray, Hamm, Hirsch & Wheeler, "Flatly Foliated Relativity"
  ([1911.00967](https://arxiv.org/abs/1911.00967)), restrict general relativity's action to metrics with flat
  spatial slices. The result is a *different* theory ("gravity without gravitational waves"), which still contains
  Schwarzschild. This fits step 2.2's finding that space can't stay flat for several bodies in general relativity, and
  it is the mathematicians' version of a flat-space flow theory. It is not on the page and should be.
- **Heuristic derivations of the one-body flow** (pieces 1.1–1.2) are numerous and published: Visser, Czerniawski
  (2002, 2006), Kassner (EJP 2015, arXiv 1602.08309), Pössel ([2009.03738](https://arxiv.org/abs/2009.03738)),
  Guendelman et al., Morchio & Christillin, and Berkahn–Chappell–Abbott (EJP 2020). **Kassner points out that the
  Newtonian heuristic gives the exact Schwarzschild metric only by "a cancellation of two errors."** This is a known
  caution that matches Visser's own warning, and the page could cite it.
- **Simulations and visualisations of the flow, all for one body:** Hamilton's waterfall/river animations and
  flight simulator (JILA website), Rosquist's moving-medium optics, Brannen's Java "GravSim" (Newton vs Schwarzschild
  vs GP orbits), Kukar 2026 (a high-school journal paper comparing GPS clock rates in the river form for the Earth
  alone), and Dehkordi–Richartz–Saa ("wind-Finslerian" pictures of light in the river). **No interactive simulator of
  particles and light in a flow for several bodies was found.**

Verdicts for the pieces in this area:

| Piece | Verdict | Reason |
| --- | --- | --- |
| 1.1–1.2 one body, flat space, special relativity in the flow | Already published | Painlevé, Gullstrand; Hamilton–Lisle; Visser; Czerniawski; Kassner; Pössel; Taylor–Wheeler–Bertschinger's "rain" coordinates; many teaching papers |
| 1.3 spinning body as a twisting flow | Already published | Hamilton–Lisle (river field, a bivector giving velocity and twist); Natário; Baines et al. |
| 2.1 several bodies at rest, \|grad S\|² = Σ 2GM_i/d_i, with seams | Not found | Only concentric cases (Schwarzschild–de Sitter, mass in FLRW) combine flows. There the squares add, as in 2.1, but there are no separate centres and no seams |
| 2.2 space can't stay flat (Hamiltonian constraint) | Partly (in spirit) | Flatly Foliated Relativity shows that imposing flat slices gives a different theory. Herrero & Morales-Lladosa find where PG slicing exists in spherical symmetry. Visser says the flat flow is only an approximation in general |
| 3.1 moving body carries its flow | Not found as such | Praveen–Kothawala add a uniform flow to PG to move a hole: the vector-sum rule, not vacuum |
| 3.2 one potential, Bernoulli/Hamilton–Jacobi, unit lapse | Partly | Jaén–Molina's general flat-slice framework identifies clock time with the Hamilton–Jacobi action, with no many-body solution. Bini et al. (already on the page) cover stationary spacetimes |
| Interactive simulator | Not found for several bodies | Single-body visualisations only |
| Other flowing-space proposals | Cahill, Martin (already on page); add Bray et al. FFR (a theory), Ellis's "ether flow" drainhole (1973), and fringe items (Lindner, Kritov, Wang, Naik) | See table |

## 2. Papers considered

How found: **cites HL** = cites Hamilton & Lisle gr-qc/0411060; **cites MP** = cites Martel & Poisson gr-qc/0001069;
**cites V / C / BG / JM** = cites Visser gr-qc/0309072 / Czerniawski gr-qc/0201037 / Braeck–Grøn 1204.0419 /
Jaén–Molina 1210.1137 or 1505.01291; **kw** = keyword or full-text search; **web** = web search.

| Authors | Year | Title | Link | How found | Read | Relevance | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Hamilton, Lisle | 2008 | The river model of black holes (AJP 76, 519) | https://arxiv.org/abs/gr-qc/0411060 | seed | abstract (on page already) | River for Schwarzschild, RN, Kerr–Newman; river field = velocity + twist | same as 1.1–1.3 |
| Martel, Poisson | 2001 | Regular coordinate systems for Schwarzschild and other spherical spacetimes (AJP 69, 476) | https://arxiv.org/abs/gr-qc/0001069 | seed | title/abstract | Teaching paper: PG and families of regular coordinates, one body | background (1.1) |
| Braeck, Grøn | 2013 | A river model of space (EPJ Plus) | https://arxiv.org/abs/1204.0419 | seed | abstract | River for Schwarzschild–de Sitter: flow inward inside a surface, outward outside it | background; nearest concentric "two sources" case |
| Volovik | 2023 | Painlevé–Gullstrand coordinates for Schwarzschild–de Sitter spacetime | https://arxiv.org/abs/2209.02698 | cites HL, MP, V | abstract | PG for SdS through ADM; the shift (velocity) changes sign at r₀ | close to 2.1 only as concentric superposition (v² terms add) |
| Nandra, Lasenby, Hobson | 2012 | The effect of a massive object on an expanding universe (MNRAS) | https://arxiv.org/abs/1104.4447 | kw | abstract | Point mass in FLRW with tetrad method, non-comoving "physical" coordinates; force = 1/r² + cosmological term | background; a concentric combination |
| Jaén, Molina | 2013 | Rigid motions and generalized Newtonian gravitation (GRG 45) | https://arxiv.org/abs/1210.1137 | seed | abstract | Newtonian gravity with a vector potential (velocity field) unifying inertia and gravity | background (1.1) |
| Jaén, Molina | 2015 | On the meaning of Painlevé–Gullstrand synchronization (GRG 47) | https://arxiv.org/abs/1505.01291 | seed | full text (HTML) | General flat-slice metric family; τ_g = proper time = HJ action; time-dependent, no symmetry assumed; only Schwarzschild worked; no many-body or PN | partly 3.2 (formalism only) |
| Jaén, Molina | 2014 | Homothetic motions and Newtonian cosmology (GRG) | https://arxiv.org/abs/1312.4297 | cites JM | abstract | Same programme for FLRW (conformally flat slices) | background |
| Jaén, Molina | 2017 | Rigid covariance as a natural extension of PG space-times: gravitational waves | https://arxiv.org/abs/1611.08090 | cites JM | abstract | GW cross mode in rigid (PG-extended) coordinates | background to Part 5 (page cites the 2018 sequel) |
| Jaén, Talavera | 2021 | New design of gravitational wave detectors (CQG) | https://arxiv.org/abs/1912.01304 | cites JM | abstract | Detector design from the rigid-coordinates view | irrelevant to pieces |
| Visser | 2005 | Heuristic approach to the Schwarzschild geometry (IJMPD) | https://arxiv.org/abs/gr-qc/0309072 | seed | abstract | Newton + local frames + Galilean transformations gives PG Schwarzschild; "not truly generic" | same as 1.1–1.2 (on page) |
| Czerniawski | 2006 | What is wrong with Schwarzschild's coordinates? (Concepts Phys.) | https://arxiv.org/abs/gr-qc/0201037 | seed | abstract | Derivation of PG from free fall and the equivalence principle | same as 1.1–1.2 (on page) |
| Czerniawski | 2006 | The possibility of a simple derivation of the Schwarzschild metric | https://arxiv.org/abs/gr-qc/0611104 | cites V, HL | abstract | Answers "impossibility proofs" of such derivations | same as 1.1 |
| Kassner | 2015 | Classroom reconstruction of the Schwarzschild metric (EJP 36, 065031) | https://doi.org/10.1088/0143-0807/36/6/065031 | web | abstract (Crossref) | Weak-field Schwarzschild from minimal assumptions; field-equation route set up to give PG; notes the Newtonian heuristic works by a cancellation of two errors | background; useful caution for 1.1 |
| Kassner | 2017 | A physics-first approach to the Schwarzschild metric (Adv. Stud. Theor. Phys.) | https://arxiv.org/abs/1602.08309 | web | abstract (search snippet) | Schwarzschild from two postulates without field equations | background |
| Pössel | 2020 | Deriving the Schwarzschild solution from a local Newtonian limit | https://arxiv.org/abs/2009.03738 | S2 cites HL, MP, V | abstract | Undergraduate derivation in infalling coordinates via Baez–Bunn form of Einstein's equations | same as 1.1–1.2 (teaching) |
| Pössel | 2018 | Relatively complicated? Using models to teach GR at different levels | https://arxiv.org/abs/1812.11589 | cites HL | abstract | Review of teaching models including the river model | background |
| Pössel | 2026 | "It's getting away from us!" Black hole horizons and relative speed (Phys. Teacher) | https://doi.org/10.1119/5.0252414 | cites HL, BG | abstract | Horizon explained through relative speed of the flow, for general-science courses | background (1.1) |
| Guendelman, Banik, Granit, Ygael | 2015 | Schwarzschild and FLRW metrics from Newtonian gravitational collapse | https://arxiv.org/abs/1501.06762 | cites V | abstract | g_rr from matching a Newtonian dust ball | background |
| Guendelman, Rabinowitz, Banik | 2018 | Finding Schwarzschild g_rr and FLRW's k without solving Einstein's equation (Bulg. J. Phys.) | https://arxiv.org/abs/1708.05739 | cites V | abstract | Same programme | background |
| Morchio, Christillin | 2023 | Relativistic Newtonian gravitation | https://arxiv.org/abs/1707.05187 | cites V, C | abstract | GR effects for a static central field from EP, local SR, Newton's law | background |
| Ma, Chen, Ma | 2026 | A post-Newtonian diagnostic of a local-equivalence metric ansatz for the Schwarzschild field (J. Phys. Commun.) | https://doi.org/10.1088/2399-6528/ae968f | cites V | abstract | Shows a naive equivalence-principle ansatz gives β = 3/2, 5/6 of Mercury's perihelion shift | background; analogous to the page's catalogue of failing rules (one body) |
| Berkahn, Chappell, Abbott | 2020 | Hilbert's forgotten equation, the equivalence principle and velocity dependence of free fall (EJP) | https://doi.org/10.1088/1361-6404/ab782f | kw | abstract | Velocity dependence of coordinate acceleration, removed in PG coordinates | background |
| Brannen | 2009 | The force of gravity in Schwarzschild and Gullstrand–Painlevé coordinates (IJMPD) | https://arxiv.org/abs/0907.0660 | cites HL | abstract | F = ma form of geodesics in GP; speculative graviton-flux reading | background; author also wrote GravSim applet |
| Brannen | — | GravSim (Java applet, Newton/Schwarzschild/GP orbits) | https://www.brannenworks.com/Gravity/index.html | web | page title/snippet only | One-body orbit integrator; Java, likely not runnable | background (simulator, one body) |
| Toporensky, Zaslavskii | 2021 | Flow and peculiar velocities for generic motion in spherically symmetric black holes | https://arxiv.org/abs/2011.08048 | cites HL | abstract | Splits velocity into flow + peculiar velocity (as the model does) for nonradial motion | background (1.2) |
| Toporensky, Zaslavskii | 2019 | Zero-momentum trajectories inside a black hole … (JCAP) | https://arxiv.org/abs/1808.05254 | cites HL; kw | abstract | River-model redshift = gravitational × Doppler factor | background (1.2) |
| Toporensky, Zaslavskii, Popov | 2018 | Unified approach to redshift in cosmological/black hole spacetimes (EJP) | https://arxiv.org/abs/1704.08308 | cites HL, MP | abstract | Synchronous (PG/Lemaître-type) frames unify redshifts; for courses | background |
| Toporensky, Zaslavskii | 2020, 2022 | Strategies of motion under the horizon; Regular frames revisited | https://arxiv.org/abs/1905.02150 , https://arxiv.org/abs/2111.09530 | cites HL, MP | abstract (2111.09530); title (1905.02150) | One-body frames | background |
| Finch | 2015 | Coordinate families for Schwarzschild based on radial timelike geodesics (GRG) | https://arxiv.org/abs/1211.4337 | cites HL, MP | abstract | PG, Lake–Martel–Poisson, Gautreau–Hoffmann families | background |
| MacLaurin | 2019 | Schwarzschild spacetime under generalised GP slicing | https://arxiv.org/abs/1911.05988 | cites MP | abstract | Foliations by radially falling observers; conceptual | background |
| Herrero, Morales-Lladosa | 2010 | PG synchronizations in spherical symmetry (CQG) | https://arxiv.org/abs/1006.3182 | cites HL, MP, V | abstract | Flat slicing exists only where Misner–Sharp energy ≥ 0 | background to 2.2 (spherical only) |
| Husain, Qadir, Siddiqui | 2002 | Note on flat foliations of spherically symmetric spacetimes (PRD) | https://arxiv.org/abs/gr-qc/0110068 | cites MP | abstract | Flat slices from the Hamiltonian constraint, spherical case | background to 2.2 (same method, one centre) |
| Husain, Winkler | 2005 | Flat slice Hamiltonian formalism for dynamical black holes (PRD) | https://arxiv.org/abs/gr-qc/0503031 | cites MP | abstract | PG-adapted Hamiltonian for spherical collapse | background |
| Bray, Hamm, Hirsch, Wheeler | 2019 | Flatly Foliated Relativity (Pure Appl. Math. Q.) | https://arxiv.org/abs/1911.00967 | kw (full text "Gullstrand" + "N-body") | abstract | GR action restricted to flat-sliced metrics gives a new theory without GWs; contains Schwarzschild | close to 2.2 (as a contrasting theory); add to page |
| Faraoni, Vachon, et al.; Faraoni | 2022; 2025 | FLRW through gravitoelectromagnetism (PG gauge natural); From Newton to Hawking and back (Phil. Trans. A) | https://arxiv.org/abs/2201.05287 , https://doi.org/10.1098/rsta.2023.0288 | cites HL; S2 cites MP | abstract | Newtonian analogies in spherical GR | background |
| Faraoni, Vachon | 2020 | When Painlevé–Gullstrand coordinates fail | https://arxiv.org/abs/2006.10827 | cites HL, MP, V | title | Limits of PG slicing | background (seams/folds, one body) |
| Gaur, Visser | 2022 | Cosmology in Painlevé–Gullstrand coordinates (JCAP) | https://arxiv.org/abs/2207.08375 | cites HL, MP, V | abstract | Flat FLRW with non-expanding space and flowing galaxies | background |
| Roldan | 2018 | CMB in the river frame and gauge invariance at second order (JCAP) | https://arxiv.org/abs/1708.00441 | cites HL; kw | title | Cosmological perturbations in a "river frame" | background |
| Chakrabarti | 2024 | The river model of gravitational collapse (EPJC) | https://arxiv.org/abs/2307.01631 | cites HL | abstract | Time-dependent PGL form, collapse and bounce | background |
| Praveen, Kothawala | 2026 | Dynamical friction on black holes in scalar field environment | https://arxiv.org/abs/2608.28029 | cites HL | full text (HTML, construction section) | Moving BH = PG flow + uniform flow added as a vector; explicitly non-vacuum | close to 3.1 / catalogue (vector-sum rule, one body) |
| Baines, Berry, Simpson, Visser | 2021–22 | PG form of Lense–Thirring; unit-lapse Kerr; geodesics; Darboux; Killing tensor | https://arxiv.org/abs/2006.14258 (and 2008.03817, 2112.05228, 2202.09010, 2110.01814, 2009.01397) | cites HL, MP | titles (2006.14258 abstract on page) | One spinning body | background (already on page for 4.2) |
| Baines, Visser | 2022 | Physically motivated ansatz for the Kerr spacetime (CQG) | https://arxiv.org/abs/2207.09034 | cites HL, V | title | Kerr from river-like ansatz | background (1.3) |
| Visser, Liberati, Natário, others | various | Kerr/PG papers | https://arxiv.org/abs/2210.11057 , https://arxiv.org/abs/0805.0206 | cites HL | title | Already on page | background |
| Hamilton, Polhemus | 2010 | Stereoscopic visualization in curved spacetime: seeing deep inside a black hole (NJP) | https://arxiv.org/abs/1012.4043 | cites HL | abstract | Visualisation of one black hole's interior | background (simulator, one body) |
| Hamilton | — | Waterfall / river pages, JILA website; course handouts | https://jila.colorado.edu/~ajsh/insidebh/waterfall.html , https://jila.colorado.edu/~ajsh/courses/astr2030_06/penrose/trajr.html | web | full page | Animated GIFs of space falling into Schwarzschild, RN, Kerr; no binaries | background (popular, one body) |
| Rosquist | 2004 | A moving medium simulation of Schwarzschild black hole optics (GRG) | https://arxiv.org/abs/gr-qc/0309104 | cites MP | abstract | Inflowing medium with constant refractive index reproduces Schwarzschild optics (Gordon form) | background (analogue, one body) |
| Dehkordi, Richartz, Saa | 2025 | Wind-Finslerian structure of black holes (PRD) | https://arxiv.org/abs/2501.09536 | cites HL; kw | abstract | Zermelo navigation; "new insights into the river model" with pictures of null geodesics | background (visualisation, one body) |
| Kukar | 2026 | The river model of black holes: PG visualizations and a GPS clock-rate equivalence check (NHSJS) | https://nhsjs.com/2026/the-river-model-of-black-holes-painleve-gullstrand-visualizations-and-a-gps-clock-rate-equivalence-check/ | web | full page | Static PG plots; GPS clock rates in the river form for the Earth alone, agree to 1e-12 | background (one body; no Sun/Moon) |
| Kassner | 2017 | Why ghosts don't touch (EJP) | https://arxiv.org/abs/1608.07511 | cites HL | abstract | Two observers falling in, Kruskal coordinates | irrelevant |
| Piesnack, Kassner | 2021 | The Vaidya metric (AJP) | https://arxiv.org/abs/2103.08340 | cites HL | title | Evaporating hole | irrelevant |
| Adler, Bjorken, Chen, Liu | 2005 | Simple analytic models of gravitational collapse (AJP) | https://arxiv.org/abs/gr-qc/0502040 | kw (AJP + Gullstrand) | title | Collapse in PG-type coordinates | background |
| Francis, Kosowsky | 2004 | Geodesics in the generalized Schwarzschild solution (AJP) | https://arxiv.org/abs/gr-qc/0311038 | cites MP | title | PG-type geodesics, geometric algebra | background |
| Galiautdinov | 2026 | Modified Fronsdal coordinates (AJP) | https://arxiv.org/abs/2510.07287 | cites MP | title | Coordinates | irrelevant |
| Zenginoğlu | 2024, 2025 | Hyperbolic times in Minkowski space (AJP); Bridging time across null horizons | https://arxiv.org/abs/2404.01528 , https://arxiv.org/abs/2502.08581 | cites HL | abstract / title | Time functions | irrelevant |
| Borotschnig | 2026 | From material reference frames to programmable coordinates in relativity (EJP) | https://doi.org/10.1088/1361-6404/aea9dc | cites HL | abstract | Teaching: clock lattices, PG vs Schwarzschild outputs | background |
| Pereira | 2026 | The equivalence principle and kinematical structure in the ADM framework | https://arxiv.org/abs/2604.25793 | cites HL, MP | abstract | Shift vector read as a physical kinematic quantity; one-body examples | background (interpretive cousin of 1.2) |
| Benique, Jiménez | 2026 | Does gravity modify the EOS inside neutron stars? (PG local-observer calculation) | https://arxiv.org/abs/2612.10188 | cites MP | abstract | Flat-space PG for a static star | irrelevant |
| Grøn | 2016 | Celebrating the centenary of the Schwarzschild solutions (AJP) | https://doi.org/10.1119/1.4944031 | S2 cites HL | abstract | Review of interpretations | background |
| Kersting | 2022 | A case for conceptual approaches in GR education (AEJ); Why can't you escape a black hole? (Frontiers Young Minds) | https://doi.org/10.32374/aej.2022.2.1.040op | S2 cites HL | abstract | Popular/teaching | background |
| Paulišić | 2026 | Diagrammatic approaches to teaching SR and GR (Phys. Educ.) | https://doi.org/10.1088/1361-6552/ae8499 | S2 cites MP, V | abstract | Light-cone tilting diagrams | background |
| Taylor, Wheeler, Bertschinger | 2nd ed. draft | Exploring Black Holes, ch. 7 "Global rain coordinates" | https://www.eftaylor.com/exploringblackholes/Ch07InsideTheBlackHole200331v1.pdf | web | search snippet only (not opened) | Rain frame = PG; one body | background (1.1) |
| Volovik | 2005–2025 | Superfluid horizons, hydraulic jump as white hole, etc. | https://arxiv.org/abs/gr-qc/0603093 , https://arxiv.org/abs/physics/0508215 | cites HL | titles | Analogue gravity | background (Part 6) |
| Bini, Bittencourt, Geralico, Jantzen | 2015 | Slicing black hole spacetimes | https://arxiv.org/abs/1509.04875 | cites HL, V; kw | abstract | Catalogue of stationary slicings | background |
| Ellis, H. G. | 1973 | Ether flow through a drainhole (J. Math. Phys.) | https://doi.org/10.1063/1.1666161 | kw (title "ether flow") | title | Gravity as ether flow (wormhole model) | other flowing-space proposal |
| Martin, T. D. | 2004 | Comments on Cahill's quantum foam inflow theory of gravity | https://arxiv.org/abs/gr-qc/0407059 | web | search snippet | Martin argues Cahill's flow contradicts Einstein's equations | other proposals (page has Cahill & Martin) |
| Cahill | 2003–2008 | Quantum foam in-flow papers | https://arxiv.org/abs/physics/0405147 | kw | titles | Already on page | other proposals |
| Wang, X.-S. | 2005 | Derivation of Newton's law from a fluid-mechanical sink-flow model of particles | https://arxiv.org/abs/physics/0506062 | web | abstract | Aether sink flows; fringe | other (fringe) |
| Lindner | 2011–12 | Beyond Newton and Einstein to flowing space (Phys. Essays) | https://doi.org/10.4006/0836-1398-25.4.500 | S2 cites HL | title | Fringe flowing-space theory | other (fringe), not read |
| Kritov | 2019–20 | Fluid model of the spherically symmetric field; Unified 2D spacetime for the river model of gravity and cosmology | (no link retrieved) | S2 cites HL, C | title only | Fringe/preprints | other (fringe), not read |
| Naik | 2025 | Gravity as spatial flow … modified agile river model (Zenodo) | https://zenodo.org/records/17855193 | web | abstract | Modified river theory with capped flow; no multi-body | other (fringe) |
| Zloshchastiev | 2020 | Scale-dependent gravity in superfluid vacuum theory (Universe) | https://arxiv.org/abs/2011.12565 | kw | title | Superfluid vacuum; not PG-flow based | other, irrelevant |
| Unzicker | 2000–2015 | Continuum mechanics, Mach, VSL papers | https://arxiv.org/abs/gr-qc/0011064 | kw (author) | titles | No flowing-space proposal found | irrelevant |
| Jacobson, Parentani | 2007 | Black hole entanglement entropy regularized in a freely falling frame | https://arxiv.org/abs/hep-th/0703233 | cites MP | abstract | Free-fall (PG) frame cutoff; one body | background (Part 6) |
| Barceló, Liberati, Visser | 2005 | Analogue gravity (Living Rev.) | https://arxiv.org/abs/gr-qc/0505065 | cites HL, MP, V, C | title | Analogue gravity review | background (on page via Visser 1998) |

About 330 further citing titles (analogue condensed-matter, quantum black holes, regular black holes, collapse, LQG,
numerical-relativity stability, Hawking tunnelling, warp drives, higher dimensions) were scanned and judged
irrelevant by title.

## 3. What was searched

**Citation lists (INSPIRE `refersto:recid`, all titles scanned):**
- Hamilton & Lisle gr-qc/0411060: 137 citing records on INSPIRE. Semantic Scholar: 164, of which about 60 were not on
  INSPIRE (teaching, fringe and Physics-Essays-type items).
- Martel & Poisson gr-qc/0001069: 212 INSPIRE; 204 Semantic Scholar (about 40 extra).
- Visser gr-qc/0309072: 30 INSPIRE; 31 S2.
- Czerniawski gr-qc/0201037: 6 INSPIRE; 9 S2.
- Braeck & Grøn 1204.0419: 4 INSPIRE. The S2 request was rate-limited (429) twice and not completed.
- Jaén & Molina 1210.1137: 4 INSPIRE; 6 S2. 1505.01291: 3 INSPIRE; S2 rate-limited.

**INSPIRE keyword and full-text searches:** abstracts with "river model", "river frame", "flowing space", "space
flows"; Painlevé/Gullstrand combined with binary, post-Newtonian, two-body, many-body, N-body, "two black holes",
superposition; full text "river model" with "binary black hole", "two bodies", "post-Newtonian",
"Einstein-Infeld-Hoffmann", simulation/visualization; full text "Gullstrand" with "Einstein-Infeld-Hoffmann",
"binary pulsar", "N-body", "multi-black-hole", "Majumdar-Papapetrou"; journal-restricted "Gullstrand" in Am. J.
Phys. (6 hits), Eur. J. Phys. (3), Phys. Teacher (1); titles with "ether/aether flow"; authors Unzicker and Cahill;
"superfluid vacuum".

**Web searches:** river/flowing space with binaries, simulations and visualisations; AJP/EJP Newtonian derivations;
Taylor–Wheeler–Bertschinger rain coordinates; Kassner; Hamilton's website and textbook; aether/inflow theories;
Kritov; "binary merger" with "spatial fluid".

**Could not access:**
- The arXiv API (export.arxiv.org) returned HTTP 429 for the whole session, so abstracts came from INSPIRE and
  arxiv.org pages.
- Semantic Scholar was rate-limited for 1204.0419 and 1505.01291.
- PDFs could not be rendered locally (no poppler), so full text was read only through arxiv.org/html.
- The Exploring Black Holes chapter PDF and Kassner's own website (DNS failure) were not opened.
- Kritov's and Lindner's papers were not opened.
- A ResearchGate-hosted claim that binary mergers are a "fusion of spatial fluid drains" under PG, which appeared in
  a search summary, could not be traced to a source and is not listed.

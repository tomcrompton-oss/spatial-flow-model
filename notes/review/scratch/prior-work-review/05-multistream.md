# 05 Multi-stream flows, caustics, the Schrödinger method, and flows for several bodies

Searcher's slice: flows for several bodies (the 2.1 seam), multi-stream flows and caustics, the Schrödinger method,
many-valued Hamilton–Jacobi / eikonal solutions, and GR treatments of several bodies' free-fall flows.

## 1. Summary

The closest papers, and the verdicts for the pieces in this area:

- **2.1 seams (one potential S with |∇S|² = Σ 2GM_i/d_i, a seam where the flow jumps).** *Not found for gravitating
  bodies as a flow of space.* Three neighbouring bodies of mathematics are each published, none applied this way:
  (a) the equation is the zero-energy Hamilton–Jacobi equation of Euler's two-fixed-centres problem, which separates
  in elliptic coordinates (classical; Biscani & Izzo 2015 give explicit solutions at all energies), so the exact
  two-body S is standard mechanics; (b) a kinked solution of an eikonal equation with several sources is the
  "first-arrival" viscosity solution, whose kinks are geodesic-Voronoi boundaries (Runborg 2000/2007; Engquist &
  Runborg 2003; Kimmel & Sethian); with n² = Σ2GM/d this is a Voronoi diagram in the zero-energy Jacobi metric;
  (c) global viscosity ("weak KAM") solutions of exactly this zero-energy Hamilton–Jacobi equation for the Newtonian
  N-body problem, calibrated by parabolic (zero-energy) motions, are a live topic in mathematics (Maderna 2011/2013;
  Percino & Sánchez-Morgado 2014; Maderna & Venturelli 2020 at h>0). That literature studies the N-body
  configuration space, not a test particle round fixed centres, and never reads S as a flow of space or a time.
  The seam as a place where *space* flows two ways was not found anywhere.
- **Two Flows at Once (both streams kept; streams as waves added).** *Partly published, in cosmology only.* The
  construction is the Schrödinger method (Widrow & Kaiser 1993; Davies & Widrow 1996; Uhlemann, Kopp & Haugg 2014;
  Uhlemann & Kopp 2014; Kopp, Vattis & Skordis 2017; Garny & Konstandin 2017; Mocz et al. 2018). The closest single
  paper to the rabbit hole is **Gough & Uhlemann 2022**, "Making (dark matter) waves" (2206.11918): it writes the
  multi-stream wave as a sum of single-stream wavefunctions, one per classical stream, explains the fringes as
  interference between streams, and links the caustics to Berry's diffraction-catastrophe integrals. That is the
  "two streams as two waves added, fringes between them, uniform approximation at the focus" construction, for
  dark matter. A first relativistic (1PF) extension appeared in 2026 (Deng-Huang, Bertacca & Matarrese,
  2606.16521). No use for a flow of space was found.
- **The stream's tail (a stream crossing itself on the line behind the other body) and the wave there.** *Published
  for dark-matter streams past the Sun.* Sikivie & Wick 2002 derive the exact cold flow past a point mass, with a
  line caustic on the downstream axis; Kim & Lenoci 2021 solve the same flow as a wave (the Coulomb scattering
  wavefunction) and find that the wave caps the axis density at a value set by the de Broglie wavelength. This is
  the same mathematics as the site's tail and its finite wave. (The site's streams arrive at zero energy and are not
  uniform at the other body, so the details differ.) Neither paper is cited on the site.
- **Seams and folds: free-fall time fails where free-fall paths cross.** *Known* (already on the page via Baumgarte
  & Shapiro). Further known instances: the relativistic Hamilton–Jacobi treatment of dust, where the velocity
  potential "may be a multi-valued function" after caustics (Croudace, Salopek, Stewart 1994, astro-ph/9403053);
  mimetic gravity, whose scalar is exactly free-fall proper time and which forms caustics (Babichev & Ramazanov
  2017; Gorji et al. 2020 "Mimetic black holes"); Umeh 2023 on vorticity generated at the boundary between
  expanding and collapsing regions, set by jumps in gradients there.
- **Several black holes' PG / river flows superposed in GR.** *Not found.* INSPIRE full-text and web searches find
  no binary in Painlevé–Gullstrand / river form. Binary metrics in GR are built by superposing **Kerr–Schild**
  forms (Matzner, Huq & Shoemaker 1999, already on the page; Bonning et al. 2003; Rácz 2016; Combi & Ressler 2024),
  never PG flows. The "flows added as vectors" rule (2.A) has a published counterpart in Cahill's "velocity
  superposition" (physics/0407133) and a published critique of it by T. D. Martin (gr-qc/0407059), the same Martin
  whose 1998 spatial-flows paper is on the page. Analogue-gravity double sinks (Assumpção et al. 2018) are two
  sinks whose velocity potentials add linearly, i.e. 2.A, not 2.1.

**Bottom line for the caller.** The 2.1 seam and the two-flows construction are not published for gravitating
bodies or as a flow of space. Each ingredient is: zero-energy two-centre HJ (classical mechanics), kinked
viscosity solutions / geodesic Voronoi seams (numerical eikonal methods; weak KAM for the N-body problem),
multi-stream wavefunctions and interference fringes (cosmology, especially Gough & Uhlemann 2022), and the
downstream line caustic and its wave cap (Sikivie & Wick 2002; Kim & Lenoci 2021). Suggested additions to the
Prior Work page: Gough & Uhlemann 2022; Sikivie & Wick 2002 and Kim & Lenoci 2021 (tail); Maderna's weak KAM
papers (seam mathematics); Croudace–Salopek–Stewart 1994 (relativistic HJ dust, multivalued potential); T. D.
Martin 2004 (critique of vector superposition).

## 2. Papers considered

| Authors | Year | Title | Link | How found | Read | Relevance | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Widrow, Kaiser | 1993 | Using the Schrödinger equation to simulate collisionless matter | https://doi.org/10.1086/187073 | brief; web search | abstract (via search) | founds the Schrödinger method | close (two-waves construction's origin) |
| Davies, Widrow | 1996 | Test-bed simulations of collisionless, self-gravitating systems using the Schrödinger method | https://arxiv.org/abs/astro-ph/9607133 | INSPIRE title "Schrodinger method" | title (already read for site) | streams as superposed plane waves | close (already cited on site) |
| Uhlemann, Kopp, Haugg | 2014 | Schrödinger method as N-body double and UV completion of dust | https://arxiv.org/abs/1403.5567 | brief | title (already on site) | phase = velocity potential, amplitude = density | close (already cited) |
| Uhlemann, Kopp | 2014 | Beyond single-stream with the Schrödinger method | https://arxiv.org/abs/1409.7694 | cites 1403.5567 | abstract | multi-streaming captured by one wavefunction | background |
| Kopp, Vattis, Skordis | 2017 | Solving the Vlasov equation in two spatial dimensions with the Schrödinger method | https://arxiv.org/abs/1711.00140 | cites 1403.5567 | abstract | 2D tests; vorticity from wavefunction zeros | background |
| Garny, Konstandin | 2017 | Gravitational collapse in the Schrödinger-Poisson system | https://arxiv.org/abs/1710.04846 | cites 1403.5567 | abstract | SP samples phase space, not dust+quantum pressure | background |
| Mocz et al. | 2018 | Schrödinger-Poisson–Vlasov-Poisson correspondence | https://arxiv.org/abs/1801.03507 | brief; INSPIRE | abstract | density shows order-unity interference as ħ/m→0 but potential converges as (ħ/m)²: fringes are unphysical noise, the dynamics converge | background (supports site's "nothing measurable changes") |
| Uhlemann, Rampf, Gosenca, Hahn | 2018 | Semiclassical path to cosmic large-scale structure | https://arxiv.org/abs/1812.05633 | cites 1403.5567 | abstract | propagator; ħ softens shell-crossing | background |
| **Gough, Uhlemann** | 2022 | Making (dark matter) waves: untangling wave interference for multi-streaming dark matter | https://arxiv.org/abs/2206.11918 | cites 1403.5567 | abstract | wave = sum of single-stream wavefunctions; interference between streams; caustics as Berry diffraction catastrophes | **closest to Two Flows at Once** (same construction, for dark matter) |
| Gough, Uhlemann | 2024 | When to interfere with dark matter? The impact of wave dynamics on statistics | https://arxiv.org/abs/2405.15852 | cites 1403.5567 | title | follow-up | background |
| Rampf, Uhlemann, Hahn | 2020 | Cosmological perturbations for two cold fluids in ΛCDM | https://arxiv.org/abs/2008.09123 | cites 1403.5567; web search | abstract | one wavefunction per fluid | background |
| Deng-Huang, Bertacca, Matarrese | 2026 | A first post-Friedmann extension of the Schrödinger approach to cosmic structure formation | https://arxiv.org/abs/2606.16521 | cites 1403.5567 | abstract | relativistic Schrödinger method; transverse 1PF velocity needs a vector potential (frame dragging) | close in spirit to applying the method beyond Newton; not a flow of space |
| Babichev, Ramazanov | 2017 | Caustic free completion of pressureless perfect fluid and k-essence | https://arxiv.org/abs/1704.03367 | cites 1403.5567 | abstract | relativistic dust/k-essence caustics cured by a complex scalar (Schrödinger-like); mentions mimetic matter | background (seams/folds; waves) |
| Gorji, Allahyari, Khodadi, Firouzjahi | 2020 | Mimetic black holes | https://arxiv.org/abs/1912.04636 | web search | abstract | mimetic scalar (= free-fall time) forms caustics round a black hole | background (seams and folds) |
| Gorji | 2025 | Imperfect dark matter with higher derivatives | https://arxiv.org/abs/2510.23838 | web search | search snippet | dust geodesics focus; caustics of the mimetic field | background |
| Stewart, Salopek, Croudace | 1994 | The Zeldovich approximation and the relativistic Hamilton-Jacobi equation | https://arxiv.org/abs/astro-ph/9403053 | web search | abstract | irrotational collisionless matter in GR; velocity potential from HJ, "may be a multi-valued function" | close to 3.2/seams in GR, cosmology only |
| Parry, Salopek, Stewart | 1994 | Solving the Hamilton-Jacobi equation for general relativity | https://arxiv.org/abs/gr-qc/9310020 | web search | title | GR HJ with dust | background |
| Umeh | 2023 | Vorticity generation in cosmology and the role of shell crossing | https://arxiv.org/abs/2303.08782 | web search | abstract | vorticity generated at boundary between expanding and collapsing regions, by jumps in gradients | background (a seam-like boundary in cosmology) |
| Arnold, Shandarin, Zeldovich | 1982 | The large scale structure of the universe I. General properties. One- and two-dimensional models | Geophys. Astrophys. Fluid Dyn. 20, 111–130 (record: https://xray.sai.msu.ru/~mystery/html/Z/biblio/82.8.html) | brief; web search | not read (citation confirmed) | classification of caustics in potential (dust) flows | background |
| Sikivie, Wick | 2002 | Solar wakes of dark matter flows | https://arxiv.org/abs/astro-ph/0203448 | web search | abstract | exact cold flow past a point mass; line caustic downstream on the axis; cone caustic | **same as the site's "tail"** (for a uniform stream) |
| Kim, Lenoci | 2021 | Gravitational focusing of wave dark matter | https://arxiv.org/abs/2112.05718 | INSPIRE title | full text, Sections III.1–III.4 | wave past the Sun = Coulomb scattering wavefunction (Eq. 11); downstream density "saturates to a constant value" instead of the particle growth | **same as the site's wave at the tail** (for a uniform stream) |
| Kryemadhi et al. | 2022 | Gravitational focusing effects on streaming dark matter as a new detection concept | https://arxiv.org/abs/2210.07367 | web search | abstract | Sun + Earth focusing of streams | background |
| Berry | 1969 | Uniform approximations for glory scattering and diffraction peaks | https://doi.org/10.1088/0022-3700/2/3/308 | brief | not read (citation confirmed; site read it) | wave at a focus on a line | already cited |
| Runborg | 2000 | Some new results in multiphase geometrical optics | https://www.csc.kth.se/~olofr/Publications/mgo2.pdf | brief | not re-read (site read it) | many-valued eikonal solutions; viscosity solution keeps first arrival | already cited |
| Runborg | 2007 | Mathematical models and numerical methods for high frequency waves | https://ojs.global-sci.org/index.php/cicp/article/view/5481 | web search | search snippet + 2005 survey slides https://archive.cscamm.umd.edu/programs/hfw05/runborg_survey_hfw05.pdf | eikonal: no superposition; viscosity solution = minimum of the phases, with kinks | background (the seam is such a kink) |
| Engquist, Runborg | 2003 | Computational high frequency wave propagation | https://doi.org/10.1017/S0962492902000119 | web search | abstract (search) | review of multiphase methods | background |
| Kimmel, Sethian | 1999? | Voronoi diagrams and offsets on triangulated surfaces by fast marching (exact title and year not checked) | https://www.cs.technion.ac.il/wp-content/ron-kimmel/papers/voronoi_malo99.pdf | web search | search snippet | multi-source eikonal; geodesic Voronoi boundaries | background (seam = geodesic Voronoi edge in Jacobi metric) |
| Biscani, Izzo | 2015 | A complete and explicit solution to the three-dimensional problem of two fixed centres | https://arxiv.org/abs/1510.07959 | web search | abstract | explicit solution, all energies incl. unbounded orbits | background (2.1's exact two-body flow is this problem at E=0) |
| Martynchuk et al. (co-authors not checked) | 2018 | Scattering invariants in Euler's two-center problem | https://arxiv.org/abs/1801.09613 | web search | search snippet | scattering orbits of two centres | background |
| Kim | 2016 | Homoclinic orbits in the Euler problem of two fixed centers | https://arxiv.org/abs/1606.05622 | arXiv keyword | title | two-centre dynamics | irrelevant |
| **Maderna** | 2011 (PAMS 2013) | Translation invariance of weak KAM solutions of the Newtonian N-body problem | https://arxiv.org/abs/1105.4484 | web search | abstract | global viscosity solutions of the critical (zero-energy) HJ equation for Newtonian gravity | **close to 2.1's mathematics** (N-body configuration space, not a flow of space) |
| Maderna | 2012 | On weak KAM theory for N-body problems | https://www.cimat.mx/~ezequiel.maderna/archivos/PDF/matematica/2012%20-%20Maderna%20-%20On%20weak%20KAM%20theory%20for%20n-body%20problems.pdf | web search | search snippet | Lax–Oleinik fixed points = global viscosity solutions | close (as above) |
| Percino, Sánchez-Morgado | 2014 | Busemann functions for the N-body problem | https://arxiv.org/abs/1308.5428 | web search | search snippet | Busemann function of a parabolic homothetic motion is a viscosity solution of the HJ equation | close (as above) |
| Maderna, Venturelli | 2020 | Viscosity solutions and hyperbolic motions: a new PDE method for the N-body problem | https://arxiv.org/abs/1908.09252 | web search | abstract | h>0 viscosity solutions; existence of hyperbolic motions | background |
| Cook | 2000 | Initial data for numerical relativity | https://arxiv.org/abs/gr-qc/0007085 | web search | abstract + search snippet | reviews PG (unit lapse) slicing for one hole; binaries built conformally flat or superposed Kerr–Schild | background |
| Bonning, Marronetti, Neilsen, Matzner | 2003 | Physics and initial data for multiple black hole space-times | https://arxiv.org/abs/gr-qc/0305071 | INSPIRE abstract search | abstract | superposed Kerr–Schild; Newtonian binding energy already in the superposed background | background (GR's superposition is Kerr–Schild, not PG) |
| Rácz | 2016 | Can we prescribe the physical parameters of multiple black holes? | https://arxiv.org/abs/1608.02283 | INSPIRE | abstract | superposed Kerr–Schild for many holes | background |
| Combi, Ressler | 2024 | Binary black hole metric approximation from inspiral to merger | https://arxiv.org/abs/2403.13308 | Semantic Scholar | abstract | boosted Kerr–Schild superposition on PN trajectories | background |
| Praveen, Kothawala | 2026 | Dynamical friction on black holes in scalar field environment | https://arxiv.org/abs/2608.28029 | INSPIRE full text (river model + binary) | abstract | PG metric plus a divergence- and vorticity-free velocity field to mimic a moving hole | close to 3.1 for one hole; not several bodies |
| Assumpção, Cardoso, Ishibashi, Richartz, Zilhão | 2018 | Black hole binaries: ergoregions, photon surfaces, wave scattering, and quasinormal modes | https://arxiv.org/abs/1806.07909 | web search | abstract | double-sink acoustic "binary" (linear superposition of sinks) | background (counterpart of 2.A, not 2.1) |
| Solnyshkov, Septembre et al. | 2023 | Towards analogue black hole merger | https://arxiv.org/abs/2309.06269 | web search | abstract | pairs of polariton vortices as analogue binary | background |
| Kluitenberg, Roest, Seri | 2022 | Chaotic light scattering around extremal black holes | https://arxiv.org/abs/2211.06880 | INSPIRE full text | abstract | light round N Majumdar–Papapetrou holes as scattering in a classical potential | irrelevant/background |
| Cahill | 2004 | The dynamical velocity superposition effect in the quantum-foam in-flow theory of gravity | https://arxiv.org/abs/physics/0407133 | web search | abstract | in-flows add approximately as vectors | same as rule 2.A (in a non-GR theory) |
| T. D. Martin | 2004 | Comments on Cahill's quantum foam inflow theory of gravity | https://arxiv.org/abs/gr-qc/0407059 | web search | abstract | criticises vector superposition of flows; generalized PG in Einstein's equations "leads to absurd results" | close to the site's rejection of 2.A |
| Hamilton, Lisle | 2008 | The river model of black holes | https://arxiv.org/abs/gr-qc/0411060 | brief | (already cited) | one body | already cited; all 137 INSPIRE citers scanned |
| Faraoni, Vachon | 2020 | When Painlevé–Gullstrand coordinates fail | https://arxiv.org/abs/2006.10827 | cites river model | title | where PG fails for one body | background |

## 3. What was searched

- **INSPIRE citation lists:** all 137 citers of Hamilton & Lisle (gr-qc/0411060) scanned by title: none treats two
  or more bodies' flows (analogue-gravity, Kerr PG, collapse and interiors only). All 92 citers of Uhlemann, Kopp &
  Haugg (1403.5567) scanned by title; relevant ones above.
- **INSPIRE full-text queries:** "Painleve-Gullstrand" + "binary black hole" (23 hits, none a PG binary);
  "river model" + "binary black hole" (8, none); "Gullstrand-Painleve" + "two black holes" (1, irrelevant);
  "Painleve-Gullstrand" + "Majumdar-Papapetrou" (0); "Lemaitre coordinates" + "two black holes" (2, irrelevant);
  "zero-energy" + "two fixed centers" (8, SUSY QM / scattering, irrelevant); "Schrodinger method" + "Painleve" or
  "Gullstrand" (0); "Painleve-Gullstrand" + "shell crossing" + "binary" (0); "flows add" + "Painleve" (0).
  Abstract searches: "Kerr-Schild" + superposed + binary (11); "geodesic slicing" (4).
- **INSPIRE titles:** "river model" (3), "Painleve" + "binary" (1, Painlevé-II transcendents, irrelevant),
  "Schrodinger method" (5).
- **arXiv API:** worked for a few queries ("Painleve-Gullstrand" 56 abstracts; "two fixed centers" 20) and then
  returned HTTP 429 for the rest of the session; abstracts were taken from INSPIRE or arxiv.org pages instead.
- **Semantic Scholar:** one search ("Painleve-Gullstrand binary black hole superposition", 289 hits, top 20
  scanned, nothing relevant beyond Combi & Ressler); further queries rate-limited (429).
- **Web searches:** Euler two-fixed-centres zero-energy HJ / Landau–Lifshitz §48 problem (could not open the book;
  the separation in elliptic coordinates is confirmed by several sources, the zero-energy complete integral itself
  was not found written out); PG / river model for two black holes (nothing); dark-matter streams past the Sun;
  Runborg multiphase optics; HJ for cold dust round several point masses (nothing direct); mimetic gravity
  caustics; Widrow & Kaiser; Arnold–Shandarin–Zeldovich; geodesic Voronoi diagrams; analogue binary black holes;
  Cahill's superposition; Maderna weak KAM; Engquist–Runborg; Berry 1969.
- **Not accessed:** Widrow & Kaiser 1993 full text (ApJ letter; abstract via search only); Arnold–Shandarin–Zeldovich
  1982 (paywalled); Landau & Lifshitz *Mechanics*; Engquist & Runborg 2003 full text; the weak KAM papers beyond
  abstracts. Whether the model's S (with its seam through the saddle point) is itself a weak KAM / viscosity
  solution in Maderna's sense, and whether the seam is a geodesic Voronoi edge of the zero-energy Jacobi metric
  with a constant offset, was not checked; both look true from the structure (flow lines leave the seam, as
  characteristics leave the singular set of a forward solution) but would need working out before being stated.

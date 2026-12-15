# References

The sources the model, the results it is checked against, the measurements and the numerical methods rest on. Each
entry says where on the site or in the code it is used.

## The model: space as a flowing river

**A. J. S. Hamilton and J. P. Lisle, "The river model of black holes", *American Journal of Physics* 76, 519–532
(2008).** [arXiv:gr-qc/0411060](https://arxiv.org/abs/gr-qc/0411060) ·
[doi:10.1119/1.2830526](https://doi.org/10.1119/1.2830526)
The picture this site simulates: space flows through a flat background like a river, and objects move through the
river by the rules of special relativity. For a rotating hole the river also twists, a rotation as well as a boost;
`engine/kerr.py` follows the paper's equations for that, including its equation 77.
[Black Holes](../part1/black-holes.md), [Rotating Black Holes](../part1/rotating-black-holes.md).

**P. Painlevé, "La mécanique classique et la théorie de la relativité", *Comptes Rendus de l'Académie des Sciences* 173, 677–680 (1921)** · **A. Gullstrand, "Allgemeine Lösung des statischen Einkörperproblems in der Einsteinschen Gravitationstheorie", *Arkiv för Matematik, Astronomi och Fysik* 16(8), 1–15 (1922).**
**Gullstrand–Painlevé coordinates.**
[Overview](https://en.wikipedia.org/wiki/Gullstrand%E2%80%93Painlev%C3%A9_coordinates)
The form of the Schwarzschild metric, $ds^2 = -c^2dt^2 + |d\mathbf x - \mathbf u\,dt|^2$ with
$|\mathbf u| = \sqrt{2GM/r}$, that makes space flat and flowing. The one-body model is this metric, and the time the
simulation runs on is its time. Part 1 throughout.

**A. J. S. Hamilton, *Inside Black Holes*.** [jila.colorado.edu/~ajsh/insidebh](https://jila.colorado.edu/~ajsh/insidebh/)
General-relativistic black hole visualizations and explanations, by one of the river model's two authors.

## Rotating holes

**C. Doran, "A new form of the Kerr solution", *Physical Review D* 61, 067503 (2000).**
[arXiv:gr-qc/9910099](https://arxiv.org/abs/gr-qc/9910099) · [doi:10.1103/PhysRevD.61.067503](https://doi.org/10.1103/PhysRevD.61.067503)
The Kerr metric in coordinates where space flows in, the rotating counterpart of Gullstrand–Painlevé, on which the
river model of a rotating hole is built. `engine/kerr.py` uses its radius $r = \sqrt{R^2 - a^2}$ from the flat
distance $R$. [Rotating Black Holes](../part1/rotating-black-holes.md).

**J. Baines, T. Berry, A. Simpson and M. Visser, "Painlevé–Gullstrand form of the Lense–Thirring spacetime",
*Universe* 7, 105 (2021).** [arXiv:2006.14258](https://arxiv.org/abs/2006.14258)
A slowly spinning body as a swirl in the flow, with flat space and clocks slowed only by their speed. It is the flow
step 4.2 uses for one body. [Spinning Bodies](../part4/spinning-bodies.md).

**R. H. Boyer and R. W. Lindquist, "Maximal analytic extension of the Kerr metric", *Journal of Mathematical
Physics* 8, 265–281 (1967).** [doi:10.1063/1.1705193](https://doi.org/10.1063/1.1705193) ·
[overview of the coordinates](https://en.wikipedia.org/wiki/Boyer%E2%80%93Lindquist_coordinates)
The standard coordinates for the Kerr metric; their $r$ is Doran's, which is how the exact Kerr results in
`engine/exact.py` are compared with the simulation.

**S. Chandrasekhar, *The Mathematical Theory of Black Holes* (Oxford University Press, 1983; Oxford Classic Texts,
1998).** [Publisher](https://academic.oup.com/book/52805)
Geodesics in the Kerr metric: the equations of motion for light and particles in the equatorial plane that
`engine/exact.py` integrates for exact Kerr light bending and orbital precession.

**J. M. Bardeen, W. H. Press and S. A. Teukolsky, "Rotating black holes: locally nonrotating frames, energy
extraction, and scalar synchrotron radiation", *The Astrophysical Journal* 178, 347–369 (1972).**
[doi:10.1086/151796](https://doi.org/10.1086/151796)
Formulae for orbits round a Kerr hole, including the innermost stable circular orbit and the circular photon orbit
that the viewer draws, and that a regression test checks.

**R. P. Kerr, "Gravitational field of a spinning mass as an example of algebraically special metrics", *Physical Review Letters* 11, 237–238 (1963).** [doi:10.1103/PhysRevLett.11.237](https://doi.org/10.1103/PhysRevLett.11.237)
**The Kerr metric.** [Overview](https://en.wikipedia.org/wiki/Kerr_metric)
Background on the rotating-hole solution: horizons, the ergosphere and the ring singularity that the viewer marks.

**J. Lense and H. Thirring, "Über den Einfluss der Eigenrotation der Zentralkörper auf die Bewegung der Planeten und Monde nach der Einsteinschen Gravitationstheorie", *Physikalische Zeitschrift* 19, 156–163 (1918).** 
The turning of an orbit round a slowly spinning body, to the first order in the spin. [Spinning Bodies](../part4/spinning-bodies.md).

## One body: the exact results it is checked against

**Schwarzschild geodesics.** [Overview](https://en.wikipedia.org/wiki/Schwarzschild_geodesics)
The orbit equation in $u = 1/r$, from which come the exact light deflection,
$\alpha = 2\int_0^{u_0} du/\sqrt{1/b^2 - u^2 + r_s u^3} - \pi$, and the exact periapsis precession of a bound orbit
from its apsides, both in `engine/exact.py`, and the leading-order precession $6\pi GM/c^2a(1-e^2)$.
[The Bending of Light](../part1/tests/bending.md), [The Precession of Mercury](../part1/tests/precession.md).

**I. I. Shapiro, "Fourth test of general relativity", *Physical Review Letters* 13, 789–791 (1964).**
[doi:10.1103/PhysRevLett.13.789](https://doi.org/10.1103/PhysRevLett.13.789)
The delay of radar echoes passing the Sun, and the formula the simulation's round trips are compared with.
[The Shapiro Time Delay](../part1/tests/shapiro.md).

**I. I. Shapiro and others, "Fourth test of general relativity: preliminary results", *Physical Review Letters* 20, 1265–1269 (1968).** [doi:10.1103/PhysRevLett.20.1265](https://doi.org/10.1103/PhysRevLett.20.1265)
The delay first measured, with radar echoes from Mercury and Venus. [The Shapiro Time Delay](../part1/tests/shapiro.md).

## Several bodies, and bodies moving

**The Hamilton–Jacobi equation.** [Overview](https://en.wikipedia.org/wiki/Hamilton%E2%80%93Jacobi_equation)
At zero energy it is the eikonal equation $|\nabla S|^2 = \sum 2GM_i/d_i$ that the potential flow solves: a flow
$\mathbf u = -\nabla S$ has no curl, its lines are the paths of things falling from rest far away, and space moving
with it falls at exactly $g$. With the bodies moving, it becomes Bernoulli's equation.
[Potential Flow](../part2/potential-flow.md), [One Potential](../part3/one-potential.md).

**Euler's problem of two fixed centres.** [Overview](https://en.wikipedia.org/wiki/Euler%27s_three-body_problem)
Motion under two fixed Newtonian centres is integrable: its Hamilton–Jacobi equation separates in elliptic
coordinates. That separation is what lets `engine/two_centre.py` find the exact two-body flow with no tables.

**The Poincaré–Hopf theorem.** [Overview](https://en.wikipedia.org/wiki/Poincar%C3%A9%E2%80%93Hopf_theorem)
Why the flow round two bodies must have a seam: a smooth flow that never stops can't run into two points and out to
infinity. [Potential Flow](../part2/potential-flow.md).

**The cut locus.** [Overview](https://en.wikipedia.org/wiki/Cut_locus)
The places that two different shortest routes from one point reach at the same distance. Each body's $S$ is a
distance from that body, measured with the flow's speed, and the tail behind an enclosed body is the cut locus of
the other body. [Where a Seam Can Be](../seams/where.md#the-tail).

**Weighted Voronoi diagrams.** [Overview](https://en.wikipedia.org/wiki/Weighted_Voronoi_diagram)
A Voronoi diagram divides space into the regions nearest each of several points. Adding a constant to one point's
distances moves the boundaries, and a region vanishes once its constant exceeds the distance between the points.
The seam is such a boundary, and moving it by a constant is this construction.
[Where a Seam Can Be](../seams/where.md#how-far-can-it-be-moved).

**M. G. Crandall and P.-L. Lions, "Viscosity solutions of Hamilton–Jacobi equations", *Transactions of the American Mathematical Society* 277, 1–42 (1983).** [doi:10.1090/S0002-9947-1983-0690039-8](https://doi.org/10.1090/S0002-9947-1983-0690039-8) · [Overview](https://en.wikipedia.org/wiki/Viscosity_solution)
The standard way to pick one solution of an equation like the flow's where its paths cross. For the flow it is the
rule the model uses: take the smaller $S$. [Seams](../seams/index.md#why-there-is-a-seam).

**M. Castelpietra and L. Rifford, "Regularity properties of the distance functions to conjugate and cut loci for viscosity solutions of Hamilton–Jacobi equations and applications in Riemannian geometry", *ESAIM: Control, Optimisation and Calculus of Variations* (2010).** [arXiv:0812.4107](https://arxiv.org/abs/0812.4107)
Where a solution of that kind has its creases, and how regular they are.

**The restricted three-body problem and Jacobi's constant.**
[Overview](https://en.wikipedia.org/wiki/Jacobi_integral)
Paths in the frame turning with two bodies on circles keep one constant, Jacobi's. The turning flow's paths are
these, all with one value of it. [Carrying the Flow](../part3/carrying-the-flow.md),
[Carrying the Flow](../part3/carrying-the-flow.md) and [Turning Flow](../rabbit-holes/turning-flow.md).

**R. Arnowitt, S. Deser and C. W. Misner, "The dynamics of general relativity", in *Gravitation: An Introduction to
Current Research*, ed. L. Witten (Wiley, 1962), chapter 7, pages 227–265.** [arXiv:gr-qc/0405109](https://arxiv.org/abs/gr-qc/0405109) · [doi:10.1007/s10714-008-0661-1](https://doi.org/10.1007/s10714-008-0661-1) (reprinted 2008)
The 3+1 (ADM) form of general relativity, $ds^2 = -N^2c^2dt^2 + \gamma_{ij}(dx^i - u^i dt)(dx^j - u^j dt)$: the lapse,
the flow (general relativity's shift, with the sign changed) and the metric of space, with Einstein's equations as
constraints and evolution. [Deriving Curved Space](../part2/deriving-curved-space.md),
[Where Relativity Changes Clocks](../rabbit-holes/changing-clocks.md), `engine/metric.py`.

## Changing clocks and potentials

Places outside the model where a description is changed in the way that a seam changes it.

**P. A. M. Dirac, "Quantised singularities in the electromagnetic field", *Proceedings of the Royal Society of London
A* 133, 60–72 (1931).** [doi:10.1098/rspa.1931.0130](https://doi.org/10.1098/rspa.1931.0130)
The magnetic monopole, and the string along which any single potential for it misbehaves.
[Where Relativity Changes Clocks](../rabbit-holes/changing-clocks.md).

**T. T. Wu and C. N. Yang, "Concept of nonintegrable phase factors and global formulation of gauge fields",
*Physical Review D* 12, 3845–3857 (1975).** [doi:10.1103/PhysRevD.12.3845](https://doi.org/10.1103/PhysRevD.12.3845)
Two potentials for the monopole, one for each half of space, which differ by a gauge transformation where they
overlap. [Where Relativity Changes Clocks](../rabbit-holes/changing-clocks.md).

**C. W. Misner, "The flatter regions of Newman, Unti, and Tamburino's generalized Schwarzschild space", *Journal of
Mathematical Physics* 4, 924–937 (1963).** [doi:10.1063/1.1704019](https://doi.org/10.1063/1.1704019)
The Taub–NUT spacetime described with two times, one for each half of space, which differ by an amount that depends
on the angle round the axis. [Where Relativity Changes Clocks](../rabbit-holes/changing-clocks.md).

**T. Damour, M. Soffel and C. Xu, "General-relativistic celestial mechanics. I. Method and definition of reference
systems", *Physical Review D* 43, 3273–3307 (1991).** [doi:10.1103/PhysRevD.43.3273](https://doi.org/10.1103/PhysRevD.43.3273)
A frame and a time for each body of a system, each tied to the system's own time by a conversion.
[Where Relativity Changes Clocks](../rabbit-holes/changing-clocks.md).

**M. Soffel and others, "The IAU 2000 resolutions for astrometry, celestial mechanics, and metrology in the
relativistic framework: explanatory supplement", *The Astronomical Journal* 126, 2687–2706 (2003).**
[arXiv:astro-ph/0303376](https://arxiv.org/abs/astro-ph/0303376) · [doi:10.1086/378162](https://doi.org/10.1086/378162)
The solar system's time and the Earth's. The conversion between them has a difference in rate of about
1.48 × 10⁻⁸, which is about half a second a year, and an offset that depends on place.
[Where Relativity Changes Clocks](../rabbit-holes/changing-clocks.md).

## General relativity beyond Newton: the references the models are checked against

**C. M. Will, *Theory and Experiment in Gravitational Physics* (Cambridge University Press, 2nd edition 2018).**
[Publisher](https://doi.org/10.1017/9781316338612)
The framework for testing general relativity at the first order beyond Newton, and its metric for several bodies in the standard post-Newtonian gauge. [Deriving Curved Space](../part2/deriving-curved-space.md), Parts 2 and 3.

**E. Poisson and C. M. Will, *Gravity: Newtonian, Post-Newtonian, Relativistic* (Cambridge University Press, 2014).** [doi:10.1017/CBO9781139507486](https://doi.org/10.1017/CBO9781139507486)
General relativity's first post-Newtonian metric of moving point bodies in harmonic coordinates (chapters 7 to 9), which `engine/metric.py`'s `PostNewtonian` is. Parts 2 to 4.

**C. M. Will, "The confrontation between general relativity and experiment", *Living Reviews in Relativity* 17, 4
(2014).** [arXiv:1403.7377](https://arxiv.org/abs/1403.7377) ·
[doi:10.12942/lrr-2014-4](https://doi.org/10.12942/lrr-2014-4)
The measurements the site's tests quote, and their precision: Cassini, lunar laser ranging, binary pulsars.
[Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).

**A. Einstein, L. Infeld and B. Hoffmann, "The gravitational equations and the problem of motion", *Annals of
Mathematics* 39, 65–100 (1938).** [doi:10.2307/1968714](https://doi.org/10.2307/1968714)
General relativity's equations of motion for several bodies to the first order beyond Newton (EIH): what the Moon's
orbit is fitted with, and what a binary of comparable masses is compared with.
[One Potential](../part3/one-potential.md), [Part 4](../part4/bodies-moved-by-the-flow.md).

**H. P. Robertson, "Note on the preceding paper: the two body problem in general relativity", *Annals of Mathematics* 39, 101–104 (1938).** [doi:10.2307/1968715](https://doi.org/10.2307/1968715)
The turning of a binary's orbit from the Einstein, Infeld and Hoffmann equations: the same for any two masses with the same total. [Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).

**L. Blanchet, "Gravitational radiation from post-Newtonian sources and inspiralling compact binaries", *Living
Reviews in Relativity* 17, 2 (2014).** [arXiv:1310.1528](https://arxiv.org/abs/1310.1528) ·
[doi:10.12942/lrr-2014-2](https://doi.org/10.12942/lrr-2014-2) (the 2014 article; the arXiv listing now opens its 2024 revision)
How point masses are moved in post-Newtonian theory, with Hadamard's finite part averaging away each body's own
field, and the radiation that follows. [Moving With Its Own Space](../part4/moving-with-its-own-space.md),
[Part 5](../part5/index.md).

## Measurements

**R. V. Pound and G. A. Rebka, "Apparent weight of photons", *Physical Review Letters* 4, 337–341 (1960).**
[doi:10.1103/PhysRevLett.4.337](https://doi.org/10.1103/PhysRevLett.4.337)
The gravitational redshift measured over 22.5 m of height. [The Gravitational Redshift](../part1/tests/redshift.md).

**N. Ashby, "Relativity in the Global Positioning System", *Living Reviews in Relativity* 6, 1 (2003).** [doi:10.12942/lrr-2003-1](https://doi.org/10.12942/lrr-2003-1)
The relativistic corrections to GPS clocks, and the timing GPS needs. [Potential Flow](../part2/potential-flow.md).

**B. Bertotti, L. Iess and P. Tortora, "A test of general relativity using radio links with the Cassini
spacecraft", *Nature* 425, 374–376 (2003).** [doi:10.1038/nature01997](https://doi.org/10.1038/nature01997)
Light's bending and delay past the Sun, to 2 parts in 10⁵. [Carrying the Flow](../part3/carrying-the-flow.md) and [Turning Flow](../rabbit-holes/turning-flow.md).

**J. G. Williams, S. G. Turyshev and D. H. Boggs, "Progress in lunar laser ranging tests of relativistic gravity",
*Physical Review Letters* 93, 261101 (2004).** [arXiv:gr-qc/0411113](https://arxiv.org/abs/gr-qc/0411113) · [doi:10.1103/PhysRevLett.93.261101](https://doi.org/10.1103/PhysRevLett.93.261101)
De Sitter's precession of the Moon's orbit, the Nordtvedt effect, and the lunar range terms the site's tests compare
with. [Curved Space](../part2/curved-space.md), [One Potential](../part3/one-potential.md),
[Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).

**T. W. Murphy and others, "APOLLO: millimeter lunar laser ranging", *Classical and Quantum Gravity* 29, 184005 (2012).** [doi:10.1088/0264-9381/29/18/184005](https://doi.org/10.1088/0264-9381/29/18/184005)
Ranging to the Moon to millimetres. [Curved Space](../part2/curved-space.md).

**E. B. Fomalont and S. M. Kopeikin, "The measurement of the light deflection from Jupiter: experimental results",
*The Astrophysical Journal* 598, 704–711 (2003).** [arXiv:astro-ph/0302294](https://arxiv.org/abs/astro-ph/0302294) · [doi:10.1086/378785](https://doi.org/10.1086/378785)
Jupiter passing a quasar on 8 September 2002: the bending's part that comes from Jupiter's motion.
[One Potential](../part3/one-potential.md), [Curved Space](../part2/curved-space.md).

**W. de Sitter, "On Einstein's theory of gravitation and its astronomical consequences. Second paper", *Monthly Notices of the
Royal Astronomical Society* 77, 155–184 (1916).** [doi:10.1093/mnras/77.2.155](https://doi.org/10.1093/mnras/77.2.155)
The precession of a gyroscope, or an orbit, carried round the Sun. [One Potential](../part3/one-potential.md).

**K. Nordtvedt, "Equivalence principle for massive bodies. II. Theory", *Physical Review* 169, 1017–1025 (1968).**
[doi:10.1103/PhysRev.169.1017](https://doi.org/10.1103/PhysRev.169.1017)
Whether a body bound by its own gravity falls as a single body of its mass does: 0 in general relativity.
[Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).

**K. Nordtvedt, "Testing relativity with laser ranging to the Moon", *Physical Review* 170, 1186–1187 (1968).** [doi:10.1103/PhysRev.170.1186](https://doi.org/10.1103/PhysRev.170.1186)
The proposal to test it with the Moon's orbit.

**R. A. Hulse and J. H. Taylor, "Discovery of a pulsar in a binary system", *The Astrophysical Journal* 195,
L51–L53 (1975).** [doi:10.1086/181708](https://doi.org/10.1086/181708) ·
**J. M. Weisberg and Y. Huang, "Relativistic measurements from timing the binary pulsar PSR B1913+16",
*The Astrophysical Journal* 829, 55 (2016).** [arXiv:1606.02744](https://arxiv.org/abs/1606.02744) · [doi:10.3847/0004-637X/829/1/55](https://doi.org/10.3847/0004-637X/829/1/55)
The binary pulsar, and the shrinking of its orbit as it loses energy to gravitational waves. [Part 5](../part5/index.md), [Part 4's conclusion](../part4/conclusion.md).

**M. Kramer et al., "Strong-field gravity tests with the double pulsar", *Physical Review X* 11, 041050 (2021).**
[arXiv:2112.06795](https://arxiv.org/abs/2112.06795) · [doi:10.1103/PhysRevX.11.041050](https://doi.org/10.1103/PhysRevX.11.041050)
Two pulsars of nearly equal mass: their orbit's turning and decay, and general relativity's other timing effects.
[Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).

**I. Ciufolini and E. C. Pavlis, "A confirmation of the general relativistic prediction of the Lense–Thirring effect", *Nature* 431, 958–960 (2004).** [doi:10.1038/nature03007](https://doi.org/10.1038/nature03007)
Frame dragging tilting the orbits of the LAGEOS satellites. [Spinning Bodies](../part4/spinning-bodies.md).

**C. W. F. Everitt and others, "Gravity Probe B: final results of a space experiment to test general relativity", *Physical Review Letters* 106, 221101 (2011).** [doi:10.1103/PhysRevLett.106.221101](https://doi.org/10.1103/PhysRevLett.106.221101)
Frame dragging and de Sitter's precession turning gyroscopes in orbit round the Earth. [Spinning Bodies](../part4/spinning-bodies.md).

## Gravitational waves

**M. Maggiore, *Gravitational Waves, Volume 1: Theory and Experiments* (Oxford University Press, 2007).**
[Publisher](https://global.oup.com/academic/product/gravitational-waves-9780198570745)
The transverse-traceless (TT) gauge, the proper detector frame and geodesic deviation: the general relativity results
the wave studies check against, and the change to proper distance that turns a wave through the plane into a flow of
space. [Part 5](../part5/a-wave-is-a-flow-of-space.md).

**P. C. Peters and J. Mathews, "Gravitational radiation from point masses in a Keplerian orbit", *Physical Review*
131, 435–440 (1963)** · **P. C. Peters, "Gravitational radiation and the motion of two point masses", *Physical
Review* 136, B1224–B1232 (1964).** [doi:10.1103/PhysRev.131.435](https://doi.org/10.1103/PhysRev.131.435) ·
[doi:10.1103/PhysRev.136.B1224](https://doi.org/10.1103/PhysRev.136.B1224)
The energy and angular momentum a binary loses to waves, and how fast its orbit shrinks. [Part 5](../part5/losing-energy-through-the-flow.md).

**W. L. Burke, "Gravitational radiation damping of slowly moving systems calculated using matched asymptotic
expansions", *Journal of Mathematical Physics* 12, 401–418 (1971).** [doi:10.1063/1.1665603](https://doi.org/10.1063/1.1665603)
The radiation-reaction potential (Burke–Thorne) that the model puts into its flow. [Part 5](../part5/losing-energy-through-the-flow.md).

**K. S. Thorne, "Nonradial pulsation of general-relativistic stellar models. IV. The weak-field limit", *The Astrophysical Journal* 158, 997 (1969).** [doi:10.1086/150259](https://doi.org/10.1086/150259)
The other half of the Burke–Thorne potential's name. [Part 5](../part5/losing-energy-through-the-flow.md).

**J. Isenberg, "Waveless approximation theories of gravity" (1978 preprint; [arXiv:gr-qc/0702113](https://arxiv.org/abs/gr-qc/0702113)).**
The approximation in which space is kept a rescaled flat space, later used by Wilson and Mathews for binary stars. It
agrees with general relativity to the first order beyond Newton and not beyond. [Part 5](../part5/the-second-order.md).

**T. Damour, P. Jaranowski and G. Schäfer, "Dynamical invariants for general relativistic two-body systems at the
third post-Newtonian approximation", *Physical Review D* 62, 044024 (2000).** [arXiv:gr-qc/9912092](https://arxiv.org/abs/gr-qc/9912092)
Its equation 57 is Wilson and Mathews' two-body Hamiltonian at the second order beyond Newton, which the model's
energy without the carried field's near zone matches term by term. [Part 5](../part5/the-second-order.md).

## Hawking and Unruh radiation

**S. W. Hawking, "Black hole explosions?", *Nature* 248, 30–31 (1974).** [doi:10.1038/248030a0](https://doi.org/10.1038/248030a0)
The first announcement that black holes glow. [Part 6](../part6/index.md).

**S. W. Hawking, "Particle creation by black holes", *Communications in Mathematical Physics* 43, 199–220
(1975).** [doi:10.1007/BF02345020](https://doi.org/10.1007/BF02345020)
A black hole glows, at a temperature set by its surface gravity. [Part 6](../part6/index.md).

**W. G. Unruh, "Notes on black-hole evaporation", *Physical Review D* 14, 870–892 (1976)** ·
**W. G. Unruh, "Experimental black-hole evaporation?", *Physical Review Letters* 46, 1351–1353 (1981).**
[doi:10.1103/PhysRevD.14.870](https://doi.org/10.1103/PhysRevD.14.870) ·
[doi:10.1103/PhysRevLett.46.1351](https://doi.org/10.1103/PhysRevLett.46.1351)
An accelerating observer sees empty space as warm; and a fluid flowing faster than sound should give off sound the
same way a hole gives off light. [Part 6](../part6/index.md).

**M. Visser, "Acoustic black holes: horizons, ergospheres and Hawking radiation", *Classical and Quantum Gravity*
15, 1767–1791 (1998).** [arXiv:gr-qc/9712010](https://arxiv.org/abs/gr-qc/9712010) · [doi:10.1088/0264-9381/15/6/024](https://doi.org/10.1088/0264-9381/15/6/024)
Sound in a moving fluid sees a metric of the Gullstrand–Painlevé form, and its horizon's temperature is set by the
flow's gradient there. [Part 6](../part6/index.md).

**J. R. Muñoz de Nova, K. Golubkov, V. I. Kolobov and J. Steinhauer, "Observation of thermal Hawking radiation and its temperature in an analogue black hole", *Nature* 569, 688–691 (2019).** [doi:10.1038/s41586-019-1241-0](https://doi.org/10.1038/s41586-019-1241-0)
Thermal sound from a sonic horizon in an ultracold gas. [Part 6](../part6/index.md).

## White holes and inner horizons

**D. M. Eardley, "Death of white holes in the early universe", *Physical Review Letters* 33, 442–444 (1974).**
[doi:10.1103/PhysRevLett.33.442](https://doi.org/10.1103/PhysRevLett.33.442)
Matter falling towards a white hole piles up at its horizon and turns it into a black hole.
[A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**C. Barrabès, P. R. Brady and E. Poisson, "Death of white holes", *Physical Review D* 47, 2383–2387 (1993).**
[doi:10.1103/PhysRevD.47.2383](https://doi.org/10.1103/PhysRevD.47.2383)
Eardley's result revisited: the white hole dies by the gravity of the matter that falls towards it, rather than by
the blueshift alone. [A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**Ya. B. Zel'dovich, I. D. Novikov and A. A. Starobinskii, "Quantum effects in white holes", *Soviet Physics JETP*
39, 933–939 (1974).** [JETP](http://www.jetp.ras.ru/cgi-bin/e/index/e/39/6/p933?a=list)
The energy of quantum fields grows without limit at a white hole's horizon.
[A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**R. M. Wald and S. Ramaswamy, "Particle production by white holes", *Physical Review D* 21, 2736–2741 (1980).**
[doi:10.1103/PhysRevD.21.2736](https://doi.org/10.1103/PhysRevD.21.2736)
A white hole whose horizon comes to an end sends an infinite flux of particles to great distances.
[A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**S. W. Hawking, "Black holes and thermodynamics", *Physical Review D* 13, 191–197 (1976).**
[doi:10.1103/PhysRevD.13.191](https://doi.org/10.1103/PhysRevD.13.191)
A black hole in a box with its own radiation, and why, in that balance, a black hole and a white hole cannot be told
apart. [A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**S. Weinfurtner, E. W. Tedford, M. C. J. Penrice, W. G. Unruh and G. A. Lawrence, "Measurement of stimulated
Hawking emission in an analogue system", *Physical Review Letters* 106, 021302 (2011)** ·
**L.-P. Euvé, F. Michel, R. Parentani, T. G. Philbin and G. Rousseaux, "Observation of noise correlated by the
Hawking effect in a water tank", *Physical Review Letters* 117, 121301 (2016).**
[doi:10.1103/PhysRevLett.106.021302](https://doi.org/10.1103/PhysRevLett.106.021302) ·
[arXiv:1511.08145](https://arxiv.org/abs/1511.08145)
Water flowing against waves in a tank makes a white hole's horizon for them. The waves are converted into pairs at a
rate set by the flow's gradient there. [A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**R. Penrose, "Structure of space-time", in *Battelle Rencontres: 1967 Lectures in Mathematics and Physics*, edited
by C. M. DeWitt and J. A. Wheeler (W. A. Benjamin, New York, 1968), pp. 121–235** ·
**M. Simpson and R. Penrose, "Internal instability in a Reissner–Nordström black hole", *International Journal of
Theoretical Physics* 7, 183–197 (1973).** [INSPIRE](https://inspirehep.net/literature/54001) ·
[doi:10.1007/BF00792069](https://doi.org/10.1007/BF00792069)
Light falling into a black hole with an inner horizon is squeezed without limit as it reaches that horizon, which
should make the horizon unstable (Penrose, p. 222). Simpson and Penrose worked this through for a charged hole.
[A White Hole's Horizon](../rabbit-holes/white-horizon.md).

**E. Poisson and W. Israel, "Internal structure of black holes", *Physical Review D* 41, 1796–1809 (1990).**
[doi:10.1103/PhysRevD.41.1796](https://doi.org/10.1103/PhysRevD.41.1796)
Mass inflation: what falls into a spinning or charged black hole piles up at its inner horizon, where its energy
grows without limit. [A White Hole's Horizon](../rabbit-holes/white-horizon.md).

## Where the model's rules come from

**J. C. Baez and E. F. Bunn, "The meaning of Einstein's equation", *American Journal of Physics* 73, 644–652
(2005).** [arXiv:gr-qc/0103044](https://arxiv.org/abs/gr-qc/0103044) · [doi:10.1119/1.1852541](https://doi.org/10.1119/1.1852541)
Einstein's equation as a statement about small balls of freely falling particles: the "ball law" of
[What Comes From Outside](../conclusion/from-outside.md).

**T. Jacobson, "Thermodynamics of spacetime: the Einstein equation of state", *Physical Review Letters* 75,
1260–1263 (1995).** [arXiv:gr-qc/9504004](https://arxiv.org/abs/gr-qc/9504004) · [doi:10.1103/PhysRevLett.75.1260](https://doi.org/10.1103/PhysRevLett.75.1260)
Einstein's equation derived from light rays converging and the thermodynamics of horizons.
[What Comes From Outside](../conclusion/from-outside.md).

## Prior work

The papers that [Prior Work](prior-work.md) compares the model with, apart from those already listed above.

**M. Visser, "Heuristic approach to the Schwarzschild geometry", *International Journal of Modern Physics D* 14, 2051 (2005).** [arXiv:gr-qc/0309072](https://arxiv.org/abs/gr-qc/0309072)
The one-body flow built from Newton's gravity and freely falling frames.

**X. Jaén and A. Molina, "Rigid motions and generalized Newtonian gravitation", *General Relativity and Gravitation* 45, 1531 (2013).** [arXiv:1210.1137](https://arxiv.org/abs/1210.1137) · "On the meaning of Painlevé–Gullstrand synchronization", [arXiv:1505.01291](https://arxiv.org/abs/1505.01291)
Newton's gravity rewritten as a velocity field in the flat, flowing form.

**S. Braeck and Ø. Grøn, "A river model of space", *European Physical Journal Plus* 128, 24 (2013).** [arXiv:1204.0419](https://arxiv.org/abs/1204.0419)
The river picture for one body and for an expanding universe.

**J. Natário, "Warp drive with zero expansion", *Classical and Quantum Gravity* 19, 1157–1166 (2002).** [arXiv:gr-qc/0110086](https://arxiv.org/abs/gr-qc/0110086)
Flat space with clocks keeping the flow's time, for a flow that can be any vector field.

**J. Natário, "Painlevé–Gullstrand coordinates for the Kerr solution", *General Relativity and Gravitation* 41, 2579–2586 (2009).** [arXiv:0805.0206](https://arxiv.org/abs/0805.0206)
A flowing form of the rotating hole.

**A. Garat and R. H. Price, "Nonexistence of conformally flat slices of the Kerr spacetime", *Physical Review D* 61, 124011 (2000).** [arXiv:gr-qc/0002013](https://arxiv.org/abs/gr-qc/0002013)
No conformally flat slices of Kerr among those that share its symmetry about the axis and become Schwarzschild's when the spin goes to zero.

**J. A. Valiente Kroon, "On the nonexistence of conformally flat slices in the Kerr and other stationary spacetimes", *Physical Review Letters* 92, 041101 (2004).** [arXiv:gr-qc/0310048](https://arxiv.org/abs/gr-qc/0310048)
The same for maximal slices that are not boosted, in any stationary vacuum spacetime with angular momentum.

**A. De Felice, F. Larrouturou, S. Mukohyama and M. Oliosi, "On the absence of conformally flat slicings of the Kerr spacetime", *Physical Review D* 100, 124044 (2019).** [arXiv:1908.03456](https://arxiv.org/abs/1908.03456)
The same question worked order by order in the spin.

**M. Visser and S. Liberati, "Painlevé–Gullstrand coordinates versus Kerr spacetime geometry", *General Relativity and Gravitation* (2022).** [arXiv:2210.11057](https://arxiv.org/abs/2210.11057) · [doi:10.1007/s10714-022-03025-z](https://doi.org/10.1007/s10714-022-03025-z)
How close a form of Kerr with clocks keeping free-fall time can come.

**R. A. Matzner, M. F. Huq and D. Shoemaker, "Initial data and coordinates for multiple black hole systems".** [arXiv:gr-qc/9805023](https://arxiv.org/abs/gr-qc/9805023)
Single-hole solutions added together as a starting point for a binary, before the constraints are solved.

**D. Bini, A. Geralico and R. T. Jantzen, "Separable geodesic action slicing in stationary spacetimes", *General Relativity and Gravitation* 44, 603 (2012).** [arXiv:1408.5259](https://arxiv.org/abs/1408.5259)
Slicing by observers falling freely from rest far away, for stationary spacetimes whose geodesics separate.

**S. Matarrese and D. Terranova, "Post-Newtonian cosmological dynamics in Lagrangian coordinates", *Monthly Notices of the Royal Astronomical Society* 283, 400–418 (1996).** [arXiv:astro-ph/9511093](https://arxiv.org/abs/astro-ph/9511093)
The first order beyond Newton for dust with no vorticity, in coordinates moving with the matter.

**S. M. Kopeikin and Y. Xie, "Post-Newtonian reference frames for advanced theory of the lunar motion and a new generation of lunar laser ranging", *Acta Physica Slovaca* 60, 393–495 (2010).** [arXiv:0902.2416](https://arxiv.org/abs/0902.2416) · Y. Xie and S. M. Kopeikin, "Reference frames, gauge transformations and gravitomagnetism in the post-Newtonian theory of the lunar motion", [arXiv:0905.2424](https://arxiv.org/abs/0905.2424)
A family of gauges for the Sun, Earth and Moon, one case of which they call Gullstrand–Painlevé.

**V. Sahni and P. Coles, "Approximation methods for non-linear gravitational clustering", *Physics Reports* 262, 1–135 (1995).** [arXiv:astro-ph/9505005](https://arxiv.org/abs/astro-ph/9505005)
In cosmology, matter moved by a flow with a potential runs into the same difficulty as the model's flow: its
streams cross. This review covers the Zel'dovich approximation, where that happens, and the adhesion model, which
repairs it.

**J. Hidding, R. van de Weygaert, G. Vegter and B. J. T. Jones, "Adhesion and the geometry of the cosmic web" (2012).** [arXiv:1211.5385](https://arxiv.org/abs/1211.5385)
The adhesion model's solution written as a weighted Voronoi diagram, the same geometry as a seam moved by a
constant.

**L. M. Widrow and N. Kaiser, "Using the Schrödinger equation to simulate collisionless matter", *The Astrophysical Journal* 416, L71–L74 (1993).** [doi:10.1086/187073](https://doi.org/10.1086/187073)
**G. Davies and L. M. Widrow, "Test-bed simulations of collisionless, self-gravitating systems using the Schrödinger method" (1996).** [arXiv:astro-ph/9607133](https://arxiv.org/abs/astro-ph/9607133)
Dust that moves with a flow that has a potential, replaced by a wave. Several streams at one place are a sum of
waves, one for each. The 1993 letter could not be obtained and is known here through the 1996 paper.
[Where This Has Been Seen Before](../rabbit-holes/waves-seen-before.md) does the same for the flow of space.

**C. Uhlemann, M. Kopp and T. Haugg, "Schrödinger method as N-body double and UV completion of dust" (2014).** [arXiv:1403.5567](https://arxiv.org/abs/1403.5567)
The wave reproduces the dust before streams cross and keeps the density finite after. Its constant is a free
parameter that sets the finest detail it can describe.

**P. Coles and K. Spencer, "A wave-mechanical approach to cosmic structure formation" (2003).** [arXiv:astro-ph/0212433](https://arxiv.org/abs/astro-ph/0212433)
**C. J. Short and P. Coles, "Wave mechanics and the adhesion approximation" (2006).** [arXiv:astro-ph/0605013](https://arxiv.org/abs/astro-ph/0605013)
How a flow with a potential and a density becomes a wave, and the term left over, the quantum pressure. The second
paper uses a single wave as an alternative to the adhesion model, which keeps one stream at each place as the flow
model's seam does.

**O. Runborg, "Some new results in multiphase geometrical optics", *Mathematical Modelling and Numerical Analysis* 34, 1203–1231 (2000).**
The equation for a wave's travel time has no superposition principle, and its standard solution keeps only the
first arrival at each place. This paper sets out equations that keep several arrivals, for which a sum of solutions
is a solution.

**M. V. Berry, "Uniform approximations for glory scattering and diffraction peaks", *Journal of Physics B* 2, 381–392 (1969).** [doi:10.1088/0022-3700/2/3/308](https://doi.org/10.1088/0022-3700/2/3/308)
The wave that stays finite where rays meet on a line, built from Bessel functions of the difference of the two
paths' actions. It is the form used for the tail of a stream in
[The Streams as Waves](../rabbit-holes/waves-equation.md#the-wave-at-the-tail).

**R. Takahashi and T. Nakamura, "Wave effects in gravitational lensing of gravitational waves from chirping binaries" (2003).** [arXiv:astro-ph/0305055](https://arxiv.org/abs/astro-ph/0305055)
**T. T. Nakamura and S. Deguchi, "Wave optics in gravitational lensing", *Progress of Theoretical Physics Supplement* 133, 137–153 (1999).**
A point mass focusing waves onto the line behind it: two images away from the line, and on it a brightness limited
to about the mass divided by the wavelength. The first was read. Only the abstract of the second could be obtained.

**K. Chang and S. Refsdal, "Star disturbances in gravitational lens galaxies", *Astronomy and Astrophysics* 132, 168–178 (1984).**
A point mass with a second, steady pull across the line behind it: the focus on the line opens into a tube whose
section is a star with four points, with four images inside it and two outside. It is the lensing counterpart of
the tail with three bodies in [Three Bodies](../rabbit-holes/waves-three-bodies.md#the-tail-opens-into-a-tube). Not
read: it is cited from general knowledge of lensing.

**N. P. Pitjev and E. V. Pitjeva, "Constraints on dark matter in the Solar system", *Astronomy Letters* 39, 141–149 (2013).** [arXiv:1306.5534](https://arxiv.org/abs/1306.5534)
The planets' measured motions limit unseen matter inside Saturn's orbit to less than 1.7 × 10⁻¹⁰ of the Sun's mass.
It is the limit used in [What the Waves Mean](../rabbit-holes/waves-meaning.md#dark-matter). Only the abstract was
read.

**J. Christian, "Why the quantum must yield to gravity" (1998).** [arXiv:gr-qc/9810078](https://arxiv.org/abs/gr-qc/9810078)
**R. Penrose, "On gravity's role in quantum state reduction", *General Relativity and Gravitation* 28, 581–600 (1996).** [doi:10.1007/BF02105068](https://doi.org/10.1007/BF02105068)
**F. Giacomini and Č. Brukner, "Einstein's equivalence principle for superpositions of gravitational fields and quantum reference frames" (2020).** [arXiv:2012.13754](https://arxiv.org/abs/2012.13754)
Views of a mass in two places at once, and so of two spacetimes at once. Christian gives Penrose's argument that
such a state cannot last, and notes that it does not apply where the two differ only by a change of coordinates.
Penrose's own paper was not obtained.

**C.-Y. Lin and C. Soo, "Generalized Painlevé–Gullstrand metrics" (2008).** [arXiv:0810.2161](https://arxiv.org/abs/0810.2161)
Flowing-space coordinates for one round body when flat space cannot be kept. Like the rest of the river-model
literature it treats a single body, so it has no seam.

**T. W. Baumgarte and S. L. Shapiro, "Numerical relativity and compact binaries", *Physics Reports* 376, 41–131 (2003).** [arXiv:gr-qc/0211028](https://arxiv.org/abs/gr-qc/0211028)
A review of numerical relativity, cited for the failure of free-fall slicing where paths cross.

**M. K. Parikh and F. Wilczek, "Hawking radiation as tunneling", *Physical Review Letters* 85, 5042–5045 (2000).** [arXiv:hep-th/9907001](https://arxiv.org/abs/hep-th/9907001)
Hawking's radiation derived in Painlevé's coordinates.

**R. T. Cahill, "Dynamical 3-space: a review", in *Ether Space-time and Cosmology*, eds. M. C. Duffy and J. Levy (Apeiron, 2009), 135–200.** [arXiv:0705.4146](https://arxiv.org/abs/0705.4146)
A different flowing-space theory, an alternative to general relativity.

**T. Martin, "Testing the boundary conditions of general relativity near the Earth-Sun saddle point" (1998).** [arXiv:gr-qc/9806033](https://arxiv.org/abs/gr-qc/9806033)
Space flowing at the speed of free fall, with a proposed clock test at the point between the Earth and the Sun where their pulls cancel.

**J. Czerniawski, "What is wrong with Schwarzschild's coordinates?" (2002).** [arXiv:gr-qc/0201037](https://arxiv.org/abs/gr-qc/0201037)
The one-body metric in Painlevé and Gullstrand's form, derived from Newton's law of free fall and the equivalence principle.

**P. Nurowski, E. Schücking and A. Trautman, "Relativistic gravitational fields with close Newtonian analogs", in *On Einstein's Path*, ed. A. Harvey (Springer, 1999).**
Metrics with flat space, as Visser describes the paper. It could not be opened for this page.

**X. Jaén, "Rigid covariance, equivalence principle and Fermi rigid coordinates: gravitational waves" (2018).** [arXiv:1807.06344](https://arxiv.org/abs/1807.06344)
A plane gravitational wave in coordinates with a velocity field.

**K. Lin, S. Mukohyama, A. Wang and T. Zhu, "Post-Newtonian approximations in the Hořava-Lifshitz gravity with extra U(1) symmetry" (2014).** [arXiv:1310.6666](https://arxiv.org/abs/1310.6666)
A post-Newtonian expansion in a theory whose clocks keep a single time.

**J. Natário, "Newtonian limits of warp drive spacetimes", *General Relativity and Gravitation* 38, 475 (2006).** [arXiv:gr-qc/0408085](https://arxiv.org/abs/gr-qc/0408085) · [doi:10.1007/s10714-006-0234-0](https://doi.org/10.1007/s10714-006-0234-0)
Flat space, free-fall clocks and a flow that is the slope of a potential, with its Bernoulli equation: the framework
behind steps 2.1 and 3.2, worked for one body, a flat expanding universe and a warp drive.

**K. Martel and E. Poisson, "Regular coordinate systems for Schwarzschild and other spherical spacetimes", *American Journal of Physics* 69, 476 (2001).** [arXiv:gr-qc/0001069](https://arxiv.org/abs/gr-qc/0001069)
A teaching account of Painlevé and Gullstrand's coordinates among others.

**M. Pössel, "Deriving the Schwarzschild solution from a local Newtonian limit" (2020).** [arXiv:2009.03738](https://arxiv.org/abs/2009.03738)
The one-body metric in the flowing form from Newton's free fall.

**K. Kassner, "Classroom reconstruction of the Schwarzschild metric", *European Journal of Physics* 36, 065031 (2015).** [doi:10.1088/0143-0807/36/6/065031](https://doi.org/10.1088/0143-0807/36/6/065031)
A teaching derivation of the one-body metric. Only the abstract was read.

**G. B. Cook, "Initial data for numerical relativity", *Living Reviews in Relativity* 3, 5 (2000).** [arXiv:gr-qc/0007085](https://arxiv.org/abs/gr-qc/0007085)
Includes the Bowen–York data for spinning, moving black holes, whose spin terms add body by body.

**L. F. O. Costa and J. Natário, "Frame-dragging: meaning, myths, and misconceptions", *Universe* 7, 388 (2021).** [arXiv:2109.14641](https://arxiv.org/abs/2109.14641)
What frame dragging turns, and what it does not.

**J. Guven and N. Ó Murchadha, "Flat foliations of spherically symmetric geometries", *Physical Review D* 60, 104015 (1999).** [arXiv:gr-qc/9905014](https://arxiv.org/abs/gr-qc/9905014)
**A. Herrero and J. A. Morales-Lladosa, "Painlevé–Gullstrand synchronizations in spherical symmetry", *Classical and Quantum Gravity* 27, 175007 (2010).** [arXiv:1006.3182](https://arxiv.org/abs/1006.3182)
When round spacetimes have flat slices.

**H. Bray, B. Hamm, S. Hirsch, J. Wheeler and Y. Zhang, "Flatly foliated relativity", *Pure and Applied Mathematics Quarterly* 15, 707 (2019).** [arXiv:1911.00967](https://arxiv.org/abs/1911.00967)
General relativity with flat slices imposed, which makes a different theory.

**H. Barzegar, T. Buchert and Q. Vigneron, "General formalism, classification, and demystification of the current warp-drive spacetimes" (2026).** [arXiv:2602.16495](https://arxiv.org/abs/2602.16495)
Flat, flowing metrics classified, with a theorem on flows that are the slope of a potential.

**C. Rampf and A. Wiegand, "Relativistic Lagrangian displacement field and tensor perturbations", *Physical Review D* 90, 123503 (2014).** [arXiv:1409.2688](https://arxiv.org/abs/1409.2688)
**T. Buchert, "Direct correspondence between Newtonian gravitation and general relativity", *Physical Review D* 108, L101502 (2023).** [arXiv:2306.12253](https://arxiv.org/abs/2306.12253)
Dust with no vorticity, in the time of observers moving with it.

**T. Clifton, C. S. Gallagher, S. Goldberg and K. A. Malik, "Viable gauge choices in cosmologies with nonlinear structures", *Physical Review D* 101, 063530 (2020).** [arXiv:2001.00394](https://arxiv.org/abs/2001.00394)
**J. Hartong and J. Musaeus, "Toward a covariant framework for post-Newtonian expansions for radiative sources", *Physical Review D* 109, 124058 (2024).** [arXiv:2311.07546](https://arxiv.org/abs/2311.07546)
Why the time of free-falling observers is not among the post-Newtonian gauges.

**L. Sarieddine, "Newtonian and post-Newtonian aspects of mimetic gravity" (2023).** [arXiv:2309.16367](https://arxiv.org/abs/2309.16367)
A free-fall time expanded beyond Newton, in a modified theory.

**L. Blanchet and G. Faye, "Hadamard regularization", *Journal of Mathematical Physics* 41, 7675 (2000).** [arXiv:gr-qc/0004008](https://arxiv.org/abs/gr-qc/0004008)
The averaging rule of step 4.1.

**P. D. Lasky, A. W. C. Lun and R. B. Burston, "Initial value formalism for dust collapse" (2006).** [arXiv:gr-qc/0606003](https://arxiv.org/abs/gr-qc/0606003)
**J. M. Stewart, D. S. Salopek and K. M. Croudace, "The Zeldovich approximation and the relativistic Hamilton–Jacobi equation", *Monthly Notices of the Royal Astronomical Society* 271, 1005 (1994).** [arXiv:astro-ph/9403053](https://arxiv.org/abs/astro-ph/9403053)
**E. Babichev and S. Ramazanov, "Caustic free completion of pressureless perfect fluid and k-essence", *Journal of High Energy Physics* 08, 040 (2017).** [arXiv:1704.03367](https://arxiv.org/abs/1704.03367)
**V. Faraoni and G. Vachon, "When Painlevé–Gullstrand coordinates fail", *European Physical Journal C* 80, 771 (2020).** [arXiv:2006.10827](https://arxiv.org/abs/2006.10827)
Free-fall time failing where the paths of free fall cross, in dust and in modified theories, and for one body.

**F. Biscani and D. Izzo, "A complete and explicit solution to the three-dimensional problem of two fixed centres", *Monthly Notices of the Royal Astronomical Society* (2016).** [arXiv:1510.07959](https://arxiv.org/abs/1510.07959)
Orbits about two fixed centres, the problem whose zero-energy case step 2.1's flow solves.

**A. Gough and C. Uhlemann, "Making (dark matter) waves: untangling wave interference for multi-streaming dark matter", *Open Journal of Astrophysics* 5 (2022).** [arXiv:2206.11918](https://arxiv.org/abs/2206.11918)
Several streams of dark matter as a sum of waves, one for each.

**P. Sikivie and S. Wick, "Solar wakes of dark matter flows", *Physical Review D* 66, 023504 (2002).** [arXiv:astro-ph/0203448](https://arxiv.org/abs/astro-ph/0203448)
**H. Kim and A. Lenoci, "Gravitational focusing of wave dark matter", *Physical Review D* 105, 063032 (2022).** [arXiv:2112.05718](https://arxiv.org/abs/2112.05718)
A stream focused onto the line behind the Sun, as particles and as a wave.

**M. Visser, "Essential and inessential features of Hawking radiation", *International Journal of Modern Physics D* 12, 649 (2003).** [arXiv:hep-th/0106111](https://arxiv.org/abs/hep-th/0106111)
**C. Barceló, S. Liberati, S. Sonego and M. Visser, "Minimal conditions for the existence of a Hawking-like flux", *Physical Review D* 83, 041501 (2011).** [arXiv:1011.5593](https://arxiv.org/abs/1011.5593)
Hawking's temperature from the flow's gradient at the horizon, and from how fast light peels away from it.

**T. Assumpcao, V. Cardoso, A. Ishibashi, M. Richartz and M. Zilhão, "Black hole binaries: ergoregions, photon surfaces, wave scattering, and quasinormal modes", *Physical Review D* 98, 064036 (2018).** [arXiv:1806.07909](https://arxiv.org/abs/1806.07909)
**D. Solnyshkov and others, "Towards analogue black hole merger", *Comptes Rendus Physique* 25 (2024).** [arXiv:2309.06269](https://arxiv.org/abs/2309.06269)
Analogues of two black holes in fluids, which are not gravity.

**É. É. Flanagan and S. A. Hughes, "The basics of gravitational wave theory", *New Journal of Physics* 7, 204 (2005).** [arXiv:gr-qc/0501041](https://arxiv.org/abs/gr-qc/0501041)
**M. Rakhmanov, "Response of test masses to gravitational waves in the local Lorentz gauge", *Physical Review D* 71, 084003 (2005).** [arXiv:gr-qc/0406009](https://arxiv.org/abs/gr-qc/0406009)
How free masses move in a wave, in the frame of a detector.

**X. Jaén and A. Molina, "Rigid covariance as a natural extension of Painlevé–Gullstrand space-times: gravitational waves", *General Relativity and Gravitation* 49, 108 (2017).** [arXiv:1611.08090](https://arxiv.org/abs/1611.08090)
A travelling wave in Painlevé and Gullstrand's form needs more than flat space.

**R. T. Cahill, "The dynamical velocity superposition effect in the quantum-foam in-flow theory of gravity" (2004).** [arXiv:physics/0407133](https://arxiv.org/abs/physics/0407133) · T. D. Martin, "Comments on Cahill's quantum foam inflow theory of gravity" (2004), [arXiv:gr-qc/0407059](https://arxiv.org/abs/gr-qc/0407059)
Flows of several bodies added as vectors, and a criticism of it.

**A. Praveen and D. Kothawala, "Dynamical friction on black holes in scalar field environment" (2026).** [arXiv:2608.28029](https://arxiv.org/abs/2608.28029)
A moving hole made by adding a steady flow to its own.

**H. G. Ellis, "Ether flow through a drainhole: a particle model in general relativity", *Journal of Mathematical Physics* 14, 104–118 (1973).** [doi:10.1063/1.1666161](https://doi.org/10.1063/1.1666161)
An early reading of a solution as a flow.

## The expanding universe, dark energy and dark matter

The sources behind [Part 7](../part7/index.md) and the rabbit holes
[Other Flows in Dark Energy](../rabbit-holes/dark-energy-space.md),
[Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md),
[A Halo That Forms](../rabbit-holes/forming-halo.md) and
[If Space Were Both](../rabbit-holes/unified-fluid.md).

**A. Einstein and E. G. Straus, "The influence of the expansion of space on the gravitation fields surrounding the individual stars", *Reviews of Modern Physics* 17, 120–124 (1945).** [doi:10.1103/RevModPhys.17.120](https://doi.org/10.1103/RevModPhys.17.120)
A star in an empty hole in an expanding universe. [Other Flows in Dark Energy](../rabbit-holes/dark-energy-space.md).

**G. E. Volovik, "Painlevé–Gullstrand coordinates for Schwarzschild–de Sitter spacetime" (2022).** [arXiv:2209.02698](https://arxiv.org/abs/2209.02698)
The flow round a body with dark energy, its change of direction, and the flow that starts from rest. [Round a Star](../part7/round-a-star.md) and [Other Flows in Dark Energy](../rabbit-holes/dark-energy-space.md).

**G. W. Gibbons and S. W. Hawking, "Cosmological event horizons, thermodynamics, and particle creation", *Physical Review D* 15, 2738–2751 (1977).** [doi:10.1103/PhysRevD.15.2738](https://doi.org/10.1103/PhysRevD.15.2738)
The temperature of the universe's horizon. [Round a Star](../part7/round-a-star.md).

**R. Bousso and S. W. Hawking, "Pair creation of black holes during inflation", *Physical Review D* 54, 6312–6322 (1996).** [arXiv:gr-qc/9606052](https://arxiv.org/abs/gr-qc/9606052)
The temperatures of a hole's two horizons in dark energy, and the clock they are measured against. [Other Flows in Dark Energy](../rabbit-holes/dark-energy-space.md).

**A. G. Riess and others, "Observational evidence from supernovae for an accelerating universe and a cosmological constant", *The Astronomical Journal* 116, 1009–1038 (1998).** [arXiv:astro-ph/9805201](https://arxiv.org/abs/astro-ph/9805201) ·
**S. Perlmutter and others, "Measurements of Ω and Λ from 42 high-redshift supernovae", *The Astrophysical Journal* 517, 565–586 (1999).** [arXiv:astro-ph/9812133](https://arxiv.org/abs/astro-ph/9812133)
The two measurements of far supernovae from which dark energy was found. [Light Across the Universe](../part7/light.md).

**D. M. Scolnic and others, "The complete light-curve sample of spectroscopically confirmed SNe Ia from Pan-STARRS1 and cosmological constraints from the combined Pantheon sample", *The Astrophysical Journal* 859, 101 (2018).** [arXiv:1710.00845](https://arxiv.org/abs/1710.00845)
The 1,048 supernovae, in 40 bins, that the flow of the expanding universe is set against. [Light Across the Universe](../part7/light.md).

**Planck Collaboration, "Planck 2018 results. VI. Cosmological parameters", *Astronomy & Astrophysics* 641, A6 (2020).** [arXiv:1807.06209](https://arxiv.org/abs/1807.06209)
The rate of expansion and dark energy's share of the density used on these pages.

**T. M. Davis and C. H. Lineweaver, "Expanding confusion: common misconceptions of cosmological horizons and the superluminal expansion of the universe", *Publications of the Astronomical Society of Australia* 21, 97–109 (2004).** [arXiv:astro-ph/0310808](https://arxiv.org/abs/astro-ph/0310808)
The horizons of the expanding universe, and light from places that recede faster than light. [Light Across the Universe](../part7/light.md).

**A. W. Kerr, J. C. Hauck and B. Mashhoon, "Standard clocks, orbital precession and the cosmological constant", *Classical and Quantum Gravity* 20, 2727 (2003).** [arXiv:gr-qc/0301057](https://arxiv.org/abs/gr-qc/0301057)
The turning of an orbit by dark energy. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md).

**P. Boonserm, T. Ngampitipan, A. Simpson and M. Visser, "ISCOs and OSCOs in the presence of positive cosmological constant", *Physical Review D* 101, 024050 (2020).** [arXiv:1909.06755](https://arxiv.org/abs/1909.06755)
The outermost steady circular orbit round a body in dark energy. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md).

**I. D. Karachentsev, O. G. Kashibadze, D. I. Makarov and R. B. Tully, "The Hubble flow around the Local Group", *Monthly Notices of the Royal Astronomical Society* 393, 1265–1274 (2009).** [arXiv:0811.4610](https://arxiv.org/abs/0811.4610) · [doi:10.1111/j.1365-2966.2008.14300.x](https://doi.org/10.1111/j.1365-2966.2008.14300.x)
The speeds and distances of 30 galaxies round the Local Group, and the Group's mass from where they are at rest. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md), [A Halo That Forms](../rabbit-holes/forming-halo.md).

**A. D. Chernin, P. Teerikorpi, M. J. Valtonen, G. G. Byrd, V. P. Dolgachev and L. M. Domozhilova, "Dark energy and the mass of the Local Group" (2009).** [arXiv:0902.3871](https://arxiv.org/abs/0902.3871)
The zero-gravity radius of the Local Group. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md).

**A. W. McConnachie, "The observed properties of dwarf galaxies in and around the Local Group", *The Astronomical Journal* 144, 4 (2012).** [arXiv:1204.1562](https://arxiv.org/abs/1204.1562)
The distance of the Andromeda galaxy. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md).

**R. P. van der Marel and others, "The M31 velocity vector. II. Radial orbit towards the Milky Way and implied Local Group mass", *The Astrophysical Journal* 753, 8 (2012).** [arXiv:1205.6864](https://arxiv.org/abs/1205.6864)
The speed at which the Milky Way and Andromeda are closing, and the Local Group's mass from it. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md).

**F. D. Kahn and L. Woltjer, "Intergalactic matter and the Galaxy", *The Astrophysical Journal* 130, 705–717 (1959).**
The timing argument: the mass of the Milky Way and Andromeda from their motion since the Big Bang. [Dark Energy Round a Galaxy](../rabbit-holes/dark-energy-galaxies.md).

**P. J. McMillan, "The mass distribution and gravitational potential of the Milky Way", *Monthly Notices of the Royal Astronomical Society* 465, 76–94 (2017).** [arXiv:1608.00971](https://arxiv.org/abs/1608.00971)
The Milky Way's mass and the density of dark matter at the Sun. [If Space Piled Up](../rabbit-holes/dense-space.md), [A Halo That Forms](../rabbit-holes/forming-halo.md).

**J. E. Gunn and J. R. Gott, "On the infall of matter into clusters of galaxies and some effects on their evolution", *The Astrophysical Journal* 176, 1–19 (1972).** ·
**J. A. Fillmore and P. Goldreich, "Self-similar gravitational collapse in an expanding universe", *The Astrophysical Journal* 281, 1–8 (1984).** [doi:10.1086/162070](https://doi.org/10.1086/162070) ·
**E. Bertschinger, "Self-similar secondary infall and accretion in an Einstein–de Sitter universe", *The Astrophysical Journal Supplement Series* 58, 39 (1985).**
Secondary infall: a halo built by shell after shell of matter that stops, falls back and passes through the centre. [A Halo That Forms](../rabbit-holes/forming-halo.md).

**A. Yu. Kamenshchik, U. Moschella and V. Pasquier, "An alternative to quintessence", *Physics Letters B* 511, 265–268 (2001).** [arXiv:gr-qc/0103004](https://arxiv.org/abs/gr-qc/0103004) ·
**M. C. Bento, O. Bertolami and A. A. Sen, "Generalized Chaplygin gas, accelerated expansion and dark energy–matter unification", *Physical Review D* 66, 043507 (2002).** [arXiv:gr-qc/0202064](https://arxiv.org/abs/gr-qc/0202064)
The Chaplygin gas and its generalised form: one fluid that behaves as dust when dense and as dark energy when thin. [If Space Were Both](../rabbit-holes/unified-fluid.md).

**N. Bilić, G. B. Tupper and R. D. Viollier, "Unification of dark matter and dark energy: the inhomogeneous Chaplygin gas", *Physics Letters B* 535, 17–21 (2002).** [arXiv:astro-ph/0111325](https://arxiv.org/abs/astro-ph/0111325)
The fluid gathered into clumps, where it behaves as dark matter. [If Space Were Both](../rabbit-holes/unified-fluid.md).

**H. B. Sandvik, M. Tegmark, M. Zaldarriaga and I. Waga, "The end of unified dark matter?", *Physical Review D* 69, 123524 (2004).** [arXiv:astro-ph/0212114](https://arxiv.org/abs/astro-ph/0212114)
How the fluid's pressure stops clumps from growing, and the limit this puts on it from the pattern of galaxies. [If Space Were Both](../rabbit-holes/unified-fluid.md).

**V. F. Mukhanov, H. A. Feldman and R. H. Brandenberger, "Theory of cosmological perturbations", *Physics Reports* 215, 203–333 (1992).**
The equation for how a clump grows in a universe of one fluid with pressure. [If Space Were Both](../rabbit-holes/unified-fluid.md).

**D. Clowe and others, "A direct empirical proof of the existence of dark matter", *The Astrophysical Journal* 648, L109–L113 (2006).** [arXiv:astro-ph/0608407](https://arxiv.org/abs/astro-ph/0608407)
The Bullet Cluster: two clusters of galaxies whose dark matter passed through each other while their gas did not. [If Space Were Both](../rabbit-holes/unified-fluid.md).

**L. Berezhiani and J. Khoury, "Theory of dark matter superfluidity", *Physical Review D* 92, 103510 (2015).** [arXiv:1507.01019](https://arxiv.org/abs/1507.01019) ·
**E. P. Verlinde, "Emergent gravity and the dark universe", *SciPost Physics* 2, 016 (2017).** [arXiv:1611.02269](https://arxiv.org/abs/1611.02269)
Two proposals that tie the acceleration at which galaxies' halos start to count to a fluid inside galaxies, or to dark energy. [If Space Piled Up](../rabbit-holes/dense-space.md), [If Space Were Both](../rabbit-holes/unified-fluid.md).

## Numerical methods

**B. C. Carlson, "Numerical computation of real or complex elliptic integrals", *Numerical Algorithms* 10, 13–26
(1995).** [arXiv:math/9409227](https://arxiv.org/abs/math/9409227) ·
[doi:10.1007/BF02198293](https://doi.org/10.1007/BF02198293)
The duplication algorithms for the symmetric integrals $R_F$ and $R_D$ that `engine/two_centre.py` uses for the
incomplete elliptic integrals.

**NIST Digital Library of Mathematical Functions, chapters 19 and 22.**
[Elliptic integrals](https://dlmf.nist.gov/19) · [Jacobi elliptic functions](https://dlmf.nist.gov/22)
Elliptic integrals in Carlson's symmetric form, and the Jacobi functions sn, cn, dn and the amplitude, computed in
`engine/two_centre.py` by the arithmetic–geometric mean.

## Tools

**Material for MkDocs.** [squidfunk.github.io/mkdocs-material](https://squidfunk.github.io/mkdocs-material/)
The theme this site is built with, from the Markdown pages in `docs/`.

**GitHub Pages.** [Documentation](https://docs.github.com/en/pages)
Where the site is hosted; `.github/workflows/pages.yml` builds and publishes it on every push.

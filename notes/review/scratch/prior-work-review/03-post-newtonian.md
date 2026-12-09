# 03 — Post-Newtonian theory in free-fall, synchronous and unit-lapse gauges

Slice: post-Newtonian (PN) theory for several bodies in Gullstrand–Painlevé-like, synchronous, unit-lapse, free-fall
or comoving gauges; the radiation reaction in such a gauge; Hadamard regularization references. Pieces covered:
3.2 (Bernoulli / Hamilton–Jacobi for the free-fall time), 3.3 (many-body 1PN metric in unit-lapse free-fall slicing),
4.1 (Hadamard finite part), 5.1 (Burke–Thorne reaction put into the flow).

## 1. Summary

No paper was found that writes general relativity's many-body 1PN metric with unit lapse, in the time of observers
falling freely from rest (clocks slowed only by their speed through a flow of size $\sqrt{2GM/r}$). Two published
papers state, from different directions, why the PN literature does not contain it:

- **Clifton, Gallagher, Goldberg and Malik (2020), [Viable gauge choices in cosmologies with nonlinear
  structures](https://arxiv.org/abs/2001.00394)**, full text read: synchronous gauge "cannot be achieved in
  post-Newtonian theory" because the Newtonian potential in $g_{00}$ is gauge-invariant at leading order; the
  difference between synchronous time and the usual PN time "is large, in the sense defined by the perturbative
  expansion, and is therefore unattainable by gauge transformations". They add that synchronous coordinates still
  exist (always, for dust), only not as an infinitesimal gauge change. This is the published form of the argument
  that Prior Work already gives in its own words (the free-fall time lies outside the PN gauge changes).
- **Hartong and Musaeus (2024), [Toward a covariant framework for post-Newtonian expansions for radiative
  sources](https://arxiv.org/abs/2311.07546)**, source grepped: their "post-Newtonian class of gauges" excludes
  synchronous gauge "because it does not allow for a Newtonian regime".

Closest works by piece:

- **3.3 (many-body 1PN metric, unit lapse, free fall): not found.** Kopeikin–Xie's "Gullstrand–Painlevé" case is a
  spatial gauge ($\nu=0,\lambda=2$) with time shifted only at $1/c^4$, confirmed in both sources; the usual slicing.
  The cosmological synchronous-comoving line (Matarrese–Terranova 1996; Takada–Futamase; Kasai; Rampf; Villa–Rampf;
  Rampf–Wiegand) does use unit lapse with the matter as the free-falling congruence, and Rampf and Wiegand (2014)
  write the non-perturbative Eulerian form with unit lapse and shift equal to minus the dust velocity, which is
  the river form. That is dust cosmology, though, not point masses in vacuum, and it is not a PN N-body metric.
  The verdict stays "not found; may be new as presentation".
- **3.2 (Bernoulli / Hamilton–Jacobi equation for the free-fall time in a PN expansion): partly published.**
  Sarieddine (2023), [Newtonian and post-Newtonian aspects of mimetic gravity](https://arxiv.org/abs/2309.16367),
  expands the mimetic field $\phi$, whose gradient is a unit timelike geodesic field (a free-fall time function), as
  $\phi = t + \phi^{(1)} + \phi^{(3)}+\dots$ with $\partial_i\phi = O(v)$. At second order he gets
  $\partial_0\phi^{(2)} = -\tfrac12 g^{(2)}_{00} + \tfrac12|\nabla\phi^{(1)}|^2$, which is the model's
  $u^2/2 - \partial S/\partial t = \Phi$. He works in standard PN gauge, at Newtonian order, and does not use $\phi$
  as the time coordinate. Matarrese–Terranova give a "Lagrangian version of the Bernoulli equation" for the dust's
  velocity potential.
- **Hořava, khronometric and mimetic theories:** none writes GR's 1PN N-body metric with unit lapse. Lin–Mukohyama–Wang–Zhu
  (1310.6666, with 58 citing papers scanned) and Lin–Wang (1212.6794) are static or fluid PPN in the usual sizes.
  Projectable Hořava has $N=N(t)$, but no N-body PN work in that gauge was found.
- **4.1 (Hadamard finite part): confirmed as known.** Blanchet and Faye, [Hadamard
  regularization](https://arxiv.org/abs/gr-qc/0004008) (J. Math. Phys. 41, 2000) and [Lorentzian
  regularization](https://arxiv.org/abs/gr-qc/0006100) (J. Math. Phys. 42, 2001); Blanchet's [Living
  Review](https://arxiv.org/abs/1310.1528).
- **5.1 (reaction put into the flow): not found.** Every gauge found keeps the leading 2.5PN reaction in $g_{00}$
  (Burke–Thorne; Blanchet 1997 and Blanchet–Damour–Schäfer), in a gauge-parameter family of the acceleration (Iyer–Will 1993/95;
  Gopakumar–Iyer–Iyer 1997; Bini–Geralico–Rufrano Aliberti 2026), or in $h^{TT}_{ij}$ coupled to $p_ip_j$ (ADM,
  Schäfer). None puts it into a gradient shift by a free-fall-time change. Rezzolla et al. (1999) use a gauge
  vector to move the mass-current reaction to lower time derivatives, which is the nearest in spirit. In standard
  terms the model's $\delta S$ (with $\partial_t\delta S + \mathbf u\cdot\nabla\delta S = \Phi_{RR}$) is a time-coordinate
  change of order $c^{-5}$, so it is GR's reaction rewritten, and is new only as presentation.

## 2. Papers considered

| Authors | Year | Title | Link | How found | Read | Relevance | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kopeikin, Xie | 2009/10 | Post-Newtonian reference frames for advanced theory of the lunar motion (Celest. Mech. 108, 245, "Celestial reference frames and the gauge freedom…") | https://arxiv.org/abs/0902.2416 | brief | full text (grep of source) | Gauge family $t\mapsto t-\nu_B GM(\mathbf R\cdot\mathbf v)/c^4R$, $\mathbf x\mapsto \mathbf x-\lambda_B GM\mathbf R/c^2R$; "GP" = $\nu=0,\lambda=2$; the velocity-dependent (extrinsic gravitomagnetic) terms in EIH vanish there | background (not 3.3) |
| Xie, Kopeikin | 2009 | Reference frames, gauge transformations and gravitomagnetism in the PN theory of the lunar motion | https://arxiv.org/abs/0905.2424 | brief | full text (source) | Same gauge family; says GP coordinates "have not been used so far in relativistic celestial mechanics". Cited by 1 (Ruggiero–Astesiano review 2304.02167) | background |
| Citing 0902.2416 (12 on INSPIRE, 20 on Semantic Scholar): Kopeikin 1012.0954, 2006.08029, 1810.11713; Kopeikin–Kaplan 2407.04862; Deng 1203.0710; Xie 1405.0882; Deng–Xie 1207.3138; Iorio 1412.7673; etc. | 2010–25 | — | INSPIRE `refersto:recid:813311` | cites KX | titles; abstracts of 2006.08029, 2407.04862 | IAU frames, multipoles, lunar time; all in the usual harmonic/PPN slicing | irrelevant/background |
| Kopeikin, Efroimsky, Kaplan | 2011 | Relativistic Celestial Mechanics of the Solar System (Wiley) | https://application.wiley-vch.de/books/sample/3527408568_bindex.pdf | brief | index only; book not read | Gauge freedom chapters; no sign of a GP/unit-lapse N-body metric | not read |
| Clifton, Gallagher, Goldberg, Malik | 2020 | Viable gauge choices in cosmologies with nonlinear structures | https://arxiv.org/abs/2001.00394 | keyword (INSPIRE abstract "post-Newtonian" + "synchronous gauge") | full text (sections on synchronous gauge, conclusions) | Synchronous, comoving-orthogonal and N-body gauges are not reachable by PN gauge transformations; synchronous time differs from PN time by a "large" amount | close (published reason why 3.3 is absent) |
| Hartong, Musaeus | 2024 | Toward a covariant framework for PN expansions for radiative sources | https://arxiv.org/abs/2311.07546 | web search | abstract; source grepped | PN gauge class explicitly excludes synchronous gauge | background (supports above) |
| Matarrese, Terranova | 1996 | Post-Newtonian cosmological dynamics in Lagrangian coordinates | https://arxiv.org/abs/astro-ph/9511093 | brief | abstract; source grepped | Synchronous-comoving, irrotational dust, $1/c^2$ expansion, Raychaudhuri equation, Lagrangian Bernoulli equation; local Eulerian coordinates with Euclidean triads | close to 3.2/3.3 (dust, cosmology) |
| Citing Matarrese–Terranova (70 on INSPIRE) | 1996–2026 | — | INSPIRE `refersto:recid:402532` | cites MT | all titles scanned; abstracts of those below | Cosmology LSS, backreaction, Lagrangian PT; none for point masses | mostly irrelevant |
| Takada, Futamase | 1999 | PN Lagrangian perturbation approach to large scale structure formation | https://arxiv.org/abs/astro-ph/9711344 | cites MT | abstract | 3+1 PN Lagrangian PT, longitudinal gauge, not synchronous | background |
| Takada, Futamase | 1999 | On a growing transverse mode as a PN effect in LSS formation | https://arxiv.org/abs/gr-qc/9808039 | cites MT | title | — | background |
| Asada, Kasai | 1999 | Lagrangian description of the fluid flow with vorticity in relativistic cosmology | https://arxiv.org/abs/astro-ph/9904005 | cites MT | abstract | Synchronous/Lagrangian with vorticity | background |
| Kasai | 1995 | Tetrad-based perturbative approach to inhomogeneous universes (PRD 52, 5605) | INSPIRE record, no arXiv | author search | title only | Relativistic Zel'dovich, synchronous-comoving | not read |
| Hwang, Noh | 2013 | Fully nonlinear and exact perturbations of the Friedmann world model | https://arxiv.org/abs/1207.0264 | brief; cites MT | abstract | Gauge-ready exact equations; synchronous gauge noted as not fixing gauge fully | background |
| Noh, Hwang | 2013 | Cosmological PN equations from nonlinear perturbation theory | https://arxiv.org/abs/1307.6270 | cites MT | abstract | Cosmological 1PN with temporal gauge left free | background |
| Hwang, Noh (and Puetzfeld) | 2005–2016 | Cosmological 1PN papers (astro-ph/0507085, 1206.5034, 1509.04703) | INSPIRE | author search | titles | Cosmological 1PN in usual gauges | background |
| Rampf | 2014 | Frame dragging and Eulerian frames in GR | https://arxiv.org/abs/1307.1725 | brief | abstract | Synchronous-comoving (Lagrangian) to Poisson gauge; generator = relativistic displacement field | background |
| Rampf, Wiegand | 2014 | Relativistic Lagrangian displacement field and tensor perturbations | https://arxiv.org/abs/1409.2688 | brief; cites MT | full section read (ADM, non-perturbative) | Sets lapse $=1$ for irrotational dust and writes the Eulerian metric with shift $=-\partial_t x^i$: $ds^2=-(1-G v v)dt^2-2G v\,dt\,dx+G\,dx\,dx$, the river form, for cosmological dust | close to 2.2/3.1 form (cosmological dust, not point masses) |
| Villa, Rampf | 2016 | Relativistic perturbations in ΛCDM: Eulerian & Lagrangian approaches | https://arxiv.org/abs/1505.04782 | brief | abstract | Second-order PT in synchronous-comoving, Poisson, total-matter gauges | background |
| Villa, Matarrese, Maino | 2011 | PN cosmological dynamics of plane-parallel perturbations and back-reaction | https://arxiv.org/abs/1105.1975 | keyword | title | Synchronous PN cosmology, plane symmetry | background |
| Milillo, Bertacca, Bruni, Maselli | 2015 | Missing link: a nonlinear post-Friedmann framework | https://arxiv.org/abs/1502.02985 | brief; cites MT | abstract | Poisson gauge; not unit lapse | background |
| Deng-Huang, Bertacca, Matarrese | 2026 | A first post-Friedmann extension of the Schrödinger approach to cosmic structure formation | https://arxiv.org/abs/2606.16521 | cites MT | title only | Relevant to the Two Flows rabbit hole (another slice) | flag for slice on Schrödinger method |
| Bruneton, Larena | 2012 | Dynamics of a lattice Universe | https://arxiv.org/abs/1204.3433 | fulltext keyword | abstract | Point masses in a lattice at order M/L; not synchronous | irrelevant |
| Sarieddine | 2023 | Newtonian and post-Newtonian aspects of mimetic gravity | https://arxiv.org/abs/2309.16367 | INSPIRE title search | full text (setup section) | PN expansion of a unit-timelike (free-fall) time function, $\partial_i\phi=O(v)$, giving the Bernoulli/Hamilton–Jacobi equation at 2nd order; standard gauge; single body / fluid | close to 3.2 |
| Lin, Mukohyama, Wang, Zhu | 2014 | PN approximations in Hořava–Lifshitz gravity with extra U(1) symmetry | https://arxiv.org/abs/1310.6666 | brief | abstract; 58 citers' titles | PPN parameters, fluid; usual sizes | irrelevant to 3.3 (as on Prior Work) |
| Lin, Wang | 2013 | Static PN limits in nonprojectable HL gravity with U(1) | https://arxiv.org/abs/1212.6794 | keyword | abstract | Static spherical, PPN | irrelevant |
| Bonetti, Barausse | 2015 | PN constraints on Lorentz-violating theories with MOND phenomenology | https://arxiv.org/abs/1502.05554 | keyword | abstract | Khronometric PN, usual gauge | irrelevant |
| Mukohyama, Vernizzi, Yingcharoenrat | 2026 | EFT of compact objects with timelike scalar profile | https://arxiv.org/abs/2612.07695 | cites 1310.6666 | abstract | Unitary gauge of a timelike scalar (PG-type time for stealth solutions); no N-body PN | background |
| Pitt, Clifton | 2026 | Compact binaries in the PN limit of theories with preferred frames | https://arxiv.org/abs/2609.12784 | web search | abstract | 1PN two-body, usual gauge | irrelevant |
| Sun, Stein | 2025 | Parameter matching … at 1PN in harmonic gauge | https://arxiv.org/abs/2510.25618 | web search | abstract | Harmonic only | irrelevant |
| Bini, Geralico, Jantzen | 2014 | Separable geodesic action slicing in stationary spacetimes | https://arxiv.org/abs/1408.5259 | Prior Work | citing list (10) scanned | Citers: Finch 1211.4337, MacLaurin 1911.05988 (generalised GP slicing of Schwarzschild), Bini et al. "Slicing black hole spacetimes" 1509.04875; all one body | background |
| Burke | 1971 | Gravitational radiation damping of slowly moving systems calculated using matched asymptotic expansions (J. Math. Phys. 12, 401) | INSPIRE record; ref. in Blanchet 1997 | brief | not read (no arXiv) | The Burke–Thorne potential in its gauge ($g_{00}$) | background (5.1 source) |
| Burke, Thorne | 1970 | Gravitational radiation damping | INSPIRE record | brief | not read | — | background |
| Blanchet | 1997 | Gravitational radiation reaction and balance equations to PN order | https://arxiv.org/abs/gr-qc/9609049 | keyword | full text (grep of gauge passages) | 1PN reaction potentials $V^{reac}, V_i^{reac}$; leading term is Burke–Thorne in $g_{00}$; notes other gauges' potentials need non-linear terms | background |
| Iyer, Will | 1993 / 1995 | PN gravitational radiation reaction for two-body systems (PRL 70, 113; PRD 52, 6882) | https://doi.org/10.1103/PhysRevLett.70.113 ; https://doi.org/10.1103/PhysRevD.52.6882 | brief | not read (no arXiv) | Gauge-parameter family of the reaction acceleration | background |
| Gopakumar, Iyer, Iyer | 1997 | 2PN radiation reaction for two-body systems | https://arxiv.org/abs/gr-qc/9703075 | keyword | abstract (via search) | Burke–Thorne gauge = ($\beta_2=4,\alpha_3=5$) in the family | background |
| Rezzolla, Shibata, Asada, Baumgarte, Shapiro | 1999 | Constructing a mass current radiation reaction force | https://arxiv.org/abs/gr-qc/9905027 | keyword | abstract | Gauge vector moves the current-quadrupole reaction to lower time derivatives | background (nearest in spirit to 5.1) |
| Bini, Geralico, Rufrano Aliberti | 2026 | Radiation-reaction dynamics at 3.5PN in different gauges | https://arxiv.org/abs/2608.10965 | web search | abstract | Reaction force gauge parameters; harmonic → ADM, EOB | background |
| Schäfer, Jaranowski | 2018 | Hamiltonian formulation of GR and PN dynamics of compact binaries (Living Rev.) | https://arxiv.org/abs/1805.07240 | keyword | radiation-reaction sections | ADM 2.5PN reaction via $h^{TT}_{ij}$ and $p_ip_j$; lapse non-unit | background |
| Blanchet, Faye | 2000 | Hadamard regularization | https://arxiv.org/abs/gr-qc/0004008 | brief | metadata | Finite part for point particles | confirms 4.1 is known |
| Blanchet, Faye | 2001 | Lorentzian regularization and the problem of point-like particles in GR | https://arxiv.org/abs/gr-qc/0006100 | brief | metadata | — | confirms 4.1 |
| Blanchet | 2014 | Post-Newtonian theory for gravitational waves (Living Rev. 17) | https://arxiv.org/abs/1310.1528 | brief | metadata | Standard reference | background |
| Ruggiero, Astesiano | 2023 | A tale of analogies: gravitomagnetic effects… | https://arxiv.org/abs/2304.02167 | cites 0905.2424 | title | Review | background |

## 3. What was searched

- INSPIRE citations: `refersto:recid:813311` (0902.2416, 12), `820547` (0905.2424, 1), `402532` (astro-ph/9511093,
  70), `1261955` (1310.6666, 58), 1408.5259 (10). Semantic Scholar citations of 0902.2416 (20). All titles scanned.
  (Note: `refersto:arxiv:…` in INSPIRE returned the whole database. The recid form works.)
- INSPIRE abstract searches: "post-Newtonian" with "synchronous gauge" (4), "Painleve" (0), "Gullstrand" (0),
  "unit lapse" (0); "geodesic slicing" (4); "Gullstrand" + "binary" (1); "Painleve" + "initial data" (1); "river
  model" + "post-Newtonian" (0); "geodesic gauge" + "post-Newtonian" (0); "synchronous" + "Einstein-Infeld-Hoffmann" (0).
- INSPIRE fulltext: "Painleve-Gullstrand" + "post-Newtonian" + "N-body" (1, a review); "unit lapse" + "post-Newtonian"
  + "point masses" (5, none relevant); "synchronous gauge" + "post-Newtonian" + "point masses" (15, cosmology);
  "Burke-Thorne" + "synchronous gauge" (0); "radiation reaction" + "Painleve" (9, none relevant).
- Title searches: mimetic + post-Newtonian (1); projectable + post-Newtonian (1); khronometric + post-Newtonian (1);
  author searches for Kasai, Takada–Futamase, Hwang–Noh, Rampf, Iyer–Will, Burke, Blanchet, Pati–Will, Gopakumar–Iyer.
- Web searches: PN N-body metric in Painlevé–Gullstrand gauge with unit lapse; radiation-reaction potential in
  synchronous or Painlevé gauge or the shift; Kopeikin–Efroimsky–Kaplan book and GP coordinates. None found a
  unit-lapse N-body PN metric or the reaction placed in a free-fall shift.
- Full texts read from arXiv sources: 2001.00394, 2309.16367, 0902.2416, 0905.2424, gr-qc/9609049, 1409.2688
  (ADM section), astro-ph/9511093 (grep), 1805.07240 (reaction sections), 2311.07546 (grep).
- Not accessible: the arXiv API (rate-limited, HTTP 429), so arXiv keyword search was done through INSPIRE. Not
  read: the Kopeikin–Efroimsky–Kaplan book; Burke 1971; Burke–Thorne 1970; Iyer–Will 1993/95; Kasai 1995;
  Blanchet–Damour–Schäfer 1990 (MNRAS 242, 289); Chandrasekhar–Esposito 1970.

# The waves' source at the second order beyond Newton: a design note

December 2026. A working note, not a website page. It follows `notes/second-order-design.md`. That note found that,
with the carried field fed back (model 5.3), the bodies' motion at the second order is general relativity's. Their
waves at that order are still the model's only through the orbit: the waves' own source at that order is not built.
This note plans it and records each step's results.

## The target

General relativity's flux for a circular binary is
$$F = \frac{32c^5}{5G}\nu^2x^5\left[1 + f_1x + 4\pi x^{3/2} + f_2x^2 + \dots\right],\qquad
f_1 = -\tfrac{1247}{336} - \tfrac{35}{12}\nu,\qquad f_2 = -\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2.$$
All the formulas used here are read from Blanchet's review, arXiv:1310.1528 v6 (2024), not quoted from memory:
- $f_2$, eq. 483;
- the flux in the source moments, eq. 457;
- the circle's moments, eqs. 448–454;
- Kepler's law to the second order, eq. 373;
- the source moments' general form, Theorem 7, eqs. 135–138;
- the near-zone metric and its potentials, eqs. 161–162;
- the pseudo-tensor, eqs. 51–56.

The metric of eq. 161 is the one `studies/second_order_flow.py` checked to be vacuum for a body in a tide.

## Step W1: general relativity's flux, rebuilt and split

Built as `studies/second_order_flux.py`. The run is `logs/modelChecks/secondOrderFlux_2026-12-13_15-41-45/`, with
the output in `notes/review/scratch/second_order_flux.txt`. It uses sympy, exactly.

The flux is rebuilt from the review's moments and orbit. It gives $f_1$ and $f_2$ exactly, with a difference of 0.
Switching the pieces on one at a time splits the $x^2$ coefficient. All of this is in harmonic coordinates:

| Piece | What it adds to $f_2$ | Equal masses |
| --- | --- | --- |
| the orbit at the first order | $\tfrac{10}{9}(3 - \nu)^2$ | +8.403 |
| the quadrupole at the first order ($A_1$, $B_0$) | $(11869 - 28458\nu + 8541\nu^2)/1764$ | +2.998 |
| the octupole and current quadrupole, Newtonian | $-\tfrac{155}{56}(3 - \nu)(1 - 4\nu)$ | 0 |
| the orbit at the second order | $(65\nu - 12)/3$ | +1.417 |
| **the quadrupole at the second order ($A_2$, $B_1$)** | $-(6889 + 11671\nu + 1157\nu^2)/756$ | **−13.068** |
| the octupole and current quadrupole at the first order | $(1 - 4\nu)(8152\nu - 7799)/3024$ | 0 |
| the hexadecapole and current octupole, Newtonian | $\tfrac{9280}{3969}(1 - 3\nu)^2$ | +0.146 |
| **$f_2$** | | **−0.104** |

For equal masses the odd moments carry $\Delta = 0$ and drop out. (An earlier version of this table had the signs of
those two rows wrong; the study's output, `notes/review/scratch/second_order_flux.txt`, had them right.)

**What the split says.** The quadrupole's second-order terms are by far the largest part of $f_2$, and they nearly
cancel the orbit's. They are also where the field's own energy and stress first enter the waves' source. Below the
second order the mass moments need only the bodies (the review's eq. 138, compact support). So $A_2$ and $B_1$ are
what the model must make its own.

## What the model has, and what it needs

- **Has.**
  - The quadrupole to the first order, with the grid's retardation (`wave_field_pn.py`, the seventh experiment).
  - The odd harmonics at the Newtonian order (the fifth experiment).
  - The tail (the sixth).
  - The orbit at the second order (model 5.3). That is in ADM's coordinates, and the moments here are in harmonic
    ones. So the orbit's part and the moments' part must be found in the same coordinates before they are added.
- **Needs.**
  1. **The source density $\Sigma = (\tau^{00} + \tau^{ii})/c^2$ to the second order, with its field terms.** In
     harmonic coordinates, $\tau^{\alpha\beta} = (c^4/16\pi G)\,\Box h^{\alpha\beta}$. So $\Sigma$ follows from the
     near-zone metric (eq. 161) by applying $\Box$ to $h^{\alpha\beta} = \sqrt{-g}\,g^{\alpha\beta} - \eta^{\alpha\beta}$,
     and using the potentials' own wave equations (eq. 162). This is the field "solved a second time from its own
     stress". Step W2, symbolic.
  2. **The 2PN quadrupole from $\Sigma$, for two bodies on a circle** (Theorem 7 with $\ell = 2$):
     $$I_{ij} = \int\hat x_{ij}\Sigma + \frac{1}{14c^2}\frac{d^2}{dt^2}\int\hat x_{ij}r^2\Sigma
     + \frac{1}{504c^4}\frac{d^4}{dt^4}\int\hat x_{ij}r^4\sigma
     - \frac{20}{21c^2}\frac{d}{dt}\int\hat x_{ijk}\Big(\Sigma_k + \frac{r^2}{18c^2}\partial_t^2\sigma_k\Big)
     + \frac{5}{54c^4}\frac{d^2}{dt^2}\int\hat x_{ijab}\Sigma_{ab}.$$
     The coefficients still have to be checked against eq. 137. Two regularizations are needed: Hadamard's at the
     bodies, for the compact terms, and the finite part at infinity, for the non-compact ones. The last term's
     $\Sigma_{ab}$ is the stress the carried field is sourced by, the cross stress among it. Step W3. The check is
     that it gives $A_2$ and $B_1$.
  3. **The model's own pieces in it.** $\hat W$ from the carried field's near zone (`crossField`), $\Sigma_{ab}$ from
     the carried field's source, and the retardation from the grid, as in the seventh experiment. Step W4.
  4. **The flux and the timing**, with the orbit and the moments in the same coordinates. Step D's orbit count is
     then redone with the model's own flux. Step W5.

**Why this cannot part from general relativity.** As at the first order, the model's carried field obeys space's
own evolution equation, and its source is general relativity's pseudo-tensor written in the flow's terms. So
agreement is expected. The work is to make each piece the model's own, and to find any place where the model's
construction leaves a piece out, as the flow alone left out the field's part of space (step C).

## Step W2: the source density, from the field's own equation

Built as `studies/second_order_source.py`. The run is `logs/modelChecks/secondOrderSource_2026-12-13_15-44-56/` (with `sigma.txt`, the densities
as sympy's srepr), and the output is in `notes/review/scratch/second_order_source.txt`. It uses sympy, exactly, with
the potentials any functions.

In harmonic coordinates $\tau^{\alpha\beta} = (c^4/16\pi G)\,\Box h^{\alpha\beta}$. Applying $\Box$ to
$h^{\alpha\beta}$ built from eq. 161, and putting in each potential's own wave equation, gives the three densities
the moments need:
- $h^{00} + h^{ii} = -4V/c^2 - 8V^2/c^4 - (32V^3/3 + 8V\hat W_{kk} + 16\hat X)/c^6$. The $\hat Z$ and $V_iV_i$ terms
  cancel. This agrees with Blanchet's $h^{00}$ and $h^{ij}$ added together.
- $\Sigma = \sigma + c^{-2}\big(4V\sigma - |\nabla V|^2/\pi G\big) + c^{-4}(\dots)$. The $c^{-4}$ part has the field's
  energy and stress in it: $V|\nabla V|^2$, $\hat W_{ab}\partial_{ab}V$, $\nabla V\cdot\nabla\hat W_{kk}$, the $V_i$
  gradients and $(\partial_tV)^2$. The full expression is in the output.
- $\Sigma_i = \sigma_i + c^{-2}\big(4V\sigma_i + \tfrac{3}{4\pi G}\partial_tV\,\partial_iV
  + \tfrac{1}{\pi G}\partial_kV(\partial_iV_k - \partial_kV_i)\big)$.
- $\Sigma_{ab} = \sigma_{ab} + \big(\partial_aV\,\partial_bV - \tfrac12\delta_{ab}|\nabla V|^2\big)/4\pi G$. This is the
  field's stress, the very stress the model's carried field is sourced by.

**The check.** At $c^{-2}$, $\Sigma$'s field term is $-\nabla^2(V^2)/2\pi G$ plus compact terms that cancel
$4V\sigma$ exactly: the study gives 0. A Laplacian integrates to nothing against $\hat x_L$. So the mass moments
need only the bodies at the first order, as the review's eq. 138 says, and the field's energy enters them first at the
second order.

## Step W3: the plan, and what it costs

The quadrupole at the second order follows from W2's densities by the formula in "What the model has, and what it
needs" (point 2). For two point masses that is Blanchet, Damour and Iyer's 1995 calculation.

**Its terms.** W2's $\Sigma$, with one simplification. The $c^{-2}$ term is $-\nabla^2(V^2)/2\pi G$ plus
$V\partial_t^2V/\pi G c^2$, and the second of these cancels the $-V\partial_t^2V/\pi G$ in the $c^{-4}$ term. What
remains to integrate against $\hat x_{ij}$ at $c^{-4}$ is:
- **compact:** $8V^2\sigma$, $2\hat W_{kk}\sigma$, and the bodies' $\sigma$ itself to the second order (their effective
  masses, from the metric at each body);
- **the field's energy:** $V|\nabla V|^2$, $\hat W_{ab}\partial_{ab}V$, $\nabla V\cdot\nabla\hat W_{kk}$, $(\partial_tV)^2$,
  $V_i\partial_t\partial_iV$ and $\partial_aV_b\,\partial_bV_a$;
- **the other terms of Theorem 7:**
  - $\tfrac{1}{14c^2}\tfrac{d^2}{dt^2}\int\hat x_{ij}r^2\Sigma$, whose Laplacian part becomes $-\tfrac{1}{2\pi Gc^4}\tfrac{d^2}{dt^2}\,\mathrm{FP}\!\int\hat x_{ij}V^2$ (an earlier draft of this note had $-7/\pi G$, which was wrong);
  - the $\Sigma_k$ term with its first-order field terms;
  - the $\Sigma_{ab}$ term with the field's stress;
  - two compact Newtonian terms.

**The regularizations.**
- **Hadamard's partie finie at each body.** It is needed for the compact terms, and for the self terms such as
  $U_2|\nabla U_1|^2$ near body 1.
- **The finite part at infinity.** It is needed for the non-compact terms that grow, such as $\int\hat x_{ij}V^2$.
- At the second order no logarithms of the regularization scales survive, according to the review.

**The route proposed.**
1. **First the test-mass limit, $\nu \to 0$.** Body 1 sits at the centre, and only terms linear in $m_2$ survive.
   Body 1's own terms vanish against $\hat x_{ij}$ by symmetry. Every integral reduces to radial integrals of powers,
   split at $r_{12}$, through the multipole expansion of $1/r_2$ about the centre. The finite part and the partie
   finie then become analytic continuations in powers of $r$, which sympy does exactly. The check is
   $A_2(0) = -461/1512$ and $B_1(0) = 1607/378$.
2. **Then any $\nu$.** This adds each body's own terms with Hadamard's regularization. The check is the review's
   $A_2$ and $B_1$, eq. 449.

**Cost.** Several days. Step 1 is perhaps a day.

**What it would show.** By W2, every density is general relativity's pseudo-tensor written in the potentials, and the
model's carried field has the same equation. So W3 would confirm the bookkeeping, not test the model against general
relativity. W4 then swaps in the model's own pieces:
- $\hat W$ from the carried near zone (`crossField`, which matches Fock's form);
- $\Sigma_{ab}$ from the carried field's source;
- the retardation from the grid.

Each of those is already checked against its general relativity counterpart. So the model's own $f_2$ is expected to
be general relativity's. The place where the model could still part from general relativity is not the waves' source
but its construction: whether it keeps every term above, as the flow alone did not keep the field's part of space.


## Step W3, first part: the test-mass limit, built and checked

Built as `studies/second_order_quadrupole.py`. The run is `logs/modelChecks/secondOrderQuadrupole_2026-12-13_18-27-30/`, with the output in
`notes/review/scratch/second_order_quadrupole.txt`. It takes about ten seconds.

**How it works.** A light body $m_2$ is on a circle around a heavy one $m$, kept to first order in $m_2$. To that
order the heavy body sits still at the centre, and its own field is round. So a time derivative acts only on the
light body's fields, and the $V_i$ products drop out of $\Sigma$. W2's densities then leave sixteen pieces:
- **Seven are compact,** at the light body: its density $\sigma$ (the point particle's, in the heavy body's metric),
  $8V^2\sigma + 2\hat W_{kk}\sigma$, and Theorem 7's compact terms.
- **Nine are the field's own energy and stress.**
  - Eight need only the light body's potential $U_2$ beside known functions. They are done exactly: $U_2$ is
    expanded in multipoles, the angles are integrated as monomials, and the radial powers are integrated with the
    finite part.
  - One needs the cross part of $\hat W$, Fock's $-mm_2(\partial_{1i}\partial_{2j} + \partial_{1j}\partial_{2i})
    \ln(r_1 + r_2 + r_{12})$. Its Laplacian is checked against its source, and it is integrated numerically. It
    falls off only as $1/r$, so its integrand tends to a constant, $8/5$, at large $r$. The finite part removes that
    constant, and the integral is $-4/3$ to $4\times10^{-13}$ on refining.

**The result.** With Kepler's law to the second order (eq. 373),
$$A = 1 - \tfrac{1}{42}\gamma - \tfrac{461}{1512}\gamma^2,\qquad B = \tfrac{11}{21} + \tfrac{1607}{378}\gamma,$$
exactly the review's eq. 449 with $\nu\to0$. The $y^{\langle i}v^{j\rangle}$ part is zero, as it must be below the
radiation reaction. Keeping more multipoles (`LMAX=8`) changes nothing.

**Where it comes from.** For $A$'s $\gamma^2$ coefficient, the bodies' terms give $+8587/1512$ (+5.68) and the
field's own energy and stress give $-377/63$ (−5.98), against the total of −0.305. So the field's part is not a small
correction: it is the whole answer less a near cancellation. For $B$'s $\gamma$ coefficient, the bodies give
$479/378$ and the field gives $188/63$. The pieces the model already carries are among the field's terms:
- the cross part of $\hat W$, which gives $-4/3$ and is the cross part of the model's carried near zone;
- $\Sigma_{ab}$'s field stress, which gives $+8/63$ and is the cross stress the carried field is sourced by.

**One thing the check settles.** $\hat W_{ab}\partial_{ab}V$ needs $\partial_{ab}V$ as a distribution, with its
$-\tfrac{4\pi}{3}\delta_{ab}\delta$ at the light body, as the field equation gives it. The multipoles give that value,
because their shells at $r = d$ cancel in this product. Taking the ordinary derivative instead would leave out
$-\tfrac{2}{3}\gamma^2$ from $A$, and the check would fail.

## Step W3, second part: any mass ratio

Built as `studies/second_order_quadrupole_any.py`. The run is `logs/modelChecks/secondOrderQuadrupoleAny_2026-12-13_19-08-27/`, with the output in
`notes/review/scratch/second_order_quadrupole_any.txt`. It takes a few minutes.

**What changes from the test mass.** Both bodies now move and neither sits at the centre. So the time derivatives act
on both bodies' fields, the $V_i$ products count, and every body's self terms enter. The integrals now need two
regularizations:
- **Hadamard's partie finie at each body.** This matters because $\hat x_{ij}$ no longer vanishes at the bodies.
- **The finite part at infinity, about the centre of mass.** The integrals that diverge there depend on the centre
  of their regulator, so the centre has to be the one Theorem 7 uses.

**The bodies' terms are exact.** They are done in sympy for any $X_1 = m_1/m$. They include each body's density in
the other's metric to $c^{-4}$, and the point terms of the second derivatives at the other body:
$\tfrac43 m_a(\hat W_{kk})_a$ and $-\tfrac83 m_a\,V_b\cdot v_a$. At the first order they give the review's
$A_1 = -\tfrac1{42} - \tfrac{13}{14}\nu$ and $B_0 = \tfrac{11}{21} - \tfrac{11}{7}\nu$ for every $X_1$, with a
difference of 0.

**The field's terms are numerical.** All of $\Sigma$'s, $\Sigma_k$'s and $\Sigma_{ab}$'s field terms are kept,
together with self terms and Fock's cross part of $\hat W$. They are integrated as follows:
- **Inside a ball about each body and outside $r = 4$.** The integrand's angular integral is expanded exactly, in
  powers of $\rho$ near a body or of $1/r$ far out, by a Cauchy sum on a circle in the complex plane. The partie finie
  and finite part of each power are then taken exactly.
- **In between.** A smooth partition of unity and Gauss–Legendre in spherical coordinates about the centre of mass.

No logarithm appears at the bodies or at infinity: the largest $1/\rho$ or $1/r$ coefficient is about $10^{-15}$.

**One trap.** Fock's cross part must be written with $r_1$ and $r_2$ themselves, not with half powers of $r_a^2$. At
complex points the half powers fall on the wrong branch, and the expansion then shows a spurious logarithm.

**The result.**

| $X_1$ | $\nu$ | $A_2$ here | $A_2$, review | difference | $B_1$ here | $B_1$, review | difference |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.50 | 0.2500 | −3.356357474 | −3.356357474 | −8×10⁻¹⁰ | 3.177414021 | 3.177414021 | −9×10⁻¹² |
| 0.60 | 0.2400 | −3.233916404 | −3.233916402 | −1×10⁻⁹ | 3.218916402 | 3.218916402 | −2×10⁻¹¹ |
| 0.70 | 0.2100 | −2.866784473 | −2.866784458 | −2×10⁻⁸ | 3.344150528 | 3.344150529 | −1×10⁻⁹ |
| 0.85 | 0.1275 | −1.858651573 | −1.858650963 | −6×10⁻⁷ | 3.694167038 | 3.694167146 | −1×10⁻⁷ |

The differences are the quadrature error of the middle region, which grows as the bodies become unequal and the
light body's neighbourhood gets sharper. Making that grid 1.25 times finer at $X_1 = 0.7$ cut the difference in $A_2$
from $1.5\times10^{-8}$ to $1.2\times10^{-9}$, and in $B_1$ from $1.2\times10^{-9}$ to $3\times10^{-11}$. The other
regions are good to $10^{-10}$ or better.

With the test-mass values fixed, a fit in $\nu$ and $\nu^2$ through the four rows gives:
- for $A_2$: $-12.16601\,\nu - 0.15936\,\nu^2$, against the review's $-\tfrac{18395}{1512}\nu - \tfrac{241}{1512}\nu^2 = -12.16601\,\nu - 0.15939\,\nu^2$;
- for $B_1$: $-4.44709\,\nu + 0.60583\,\nu^2$, against $-\tfrac{1681}{378}\nu + \tfrac{229}{378}\nu^2 = -4.44709\,\nu + 0.60582\,\nu^2$.

**Where this leaves step W3.** General relativity's second-order quadrupole for circles is now rebuilt from the source
densities of step W2, for any mass ratio:
- exactly in the test-mass limit;
- numerically, to between $10^{-9}$ and $10^{-6}$, at four mass ratios, with the error shrinking as the grid is refined.

## Step W4: the quadrupole split by the model's parts

Built as `studies/second_order_quadrupole_model.py`. The run is `logs/modelChecks/secondOrderQuadrupoleModel_2026-12-13_19-37-57/`, with the output in
`notes/review/scratch/second_order_quadrupole_model.txt`. It takes about ten minutes.

**What it does.** Step W3's quadrupole is general relativity's, term by term. Each term is made of a few things: the
bodies, the first-order potentials $V$ and $V_i$, and the parts of $\hat W$. This step tags each of those things and
sorts the terms by which part of the model supplies them:
- **The bodies and the first-order field.** Each body's density in the other's metric, and products of $V$ and $V_i$
  between the two bodies. These are the model's first order (Parts 2 to 4), which is general relativity's.
- **The carried field's near zone.** $\hat W$'s cross part (Fock's) and its motion part, $\sum m\,v_iv_j/r$. The field
  the model carries has the near zone $G\psi_{ij} = \hat W_{ij} - \tfrac12\delta_{ij}\hat W_{kk}$, an identity found
  in step B of `notes/second-order-design.md`. So $\hat W = G\psi - \delta\,G\psi_{kk}$, trace and all.
- **The carried field's source.** The cross stress in $\Sigma_{ab}$,
  $(\partial U_1\partial U_2 + \partial U_2\partial U_1 - \delta\,\nabla U_1\cdot\nabla U_2)/4\pi G$. This is the
  source `engine/wave_source.py` and `engine/wave_field.py` use.
- **Each body alone.** Anything made of one body's fields only: its own products of $V$, its own part of $\hat W$ with
  its own potential, and its own stress in $\Sigma_{ab}$. The carried field's source leaves each body's own stress
  out, on the grounds that it moves rigidly with the body and radiates nothing.
- **Each body's own $\hat W$ at the other body.** The self part of $\hat W$, $(Gm_a)^2(n_in_j - \delta_{ij})/4r_a^2$, is
  the body's own field at the second order in harmonic coordinates. Here it meets the other body's fields, or sits at
  the other body.

Each group is integrated on its own with step W3's integrator. No group has a logarithm left at the bodies or at
infinity (the largest coefficient is $4\times10^{-15}$). The groups add up to W3's whole, which is the review's.

**The result.** At equal masses:

| Part | $A_2$ | $B_1$ |
| --- | --- | --- |
| the bodies and the first-order field | −0.2095 | 2.5306 |
| the carried field's near zone | −3.7500 | 0.6667 |
| the carried field's source | 0.0198 | −0.0198 |
| each body alone | 0 | 0 |
| each body's own $\hat W$ at the other | 0.5833 | 0 |
| the whole (the review's) | −3.3564 | 3.1774 |

At four mass ratios each part is a simple quadratic in $\nu$. A fit through the four, one point more than it needs,
points to these fractions. Every ratio agrees with them to $8\times10^{-7}$ or better, which is the quadrature's accuracy
(W3 had $6\times10^{-7}$ at $X_1 = 0.85$):

| Part | $A_2$ | $B_1$ |
| --- | --- | --- |
| the bodies and the first-order field | $-\tfrac{4685}{1512} + \tfrac{22093}{1512}\nu - \tfrac{18481}{1512}\nu^2$ | $\tfrac{1151}{378} - \tfrac{841}{378}\nu + \tfrac{253}{378}\nu^2$ |
| the carried field's near zone | $\tfrac{10}{3} - \tfrac{94}{3}\nu + 12\nu^2$ | $\tfrac43 - \tfrac83\nu$ |
| the carried field's source | $\tfrac{4}{63}(2 - 7\nu + \nu^2)$ | $-\tfrac{4}{63}(2 - 7\nu + \nu^2)$ |
| each body alone | 0 | 0 |
| each body's own $\hat W$ at the other | $-\tfrac23 + 5\nu$ | 0 |

The bodies' fractions are the review's less the others'. In the run, that row is the computed whole less the other parts, and it agrees with those fractions to $8\times10^{-7}$.

**The retardation.** The grid carries each $\ell$ of the source by its wave equation. So the source is weighted by
$j_\ell(kr)$, with $k = \omega/c$:
- for $\ell = 2$, $15\,j_2(z)/z^2 = 1 - z^2/14 + z^4/504 - \dots$;
- for $\ell = 3$, $105\,j_3(z)/z^3 = 1 - z^2/18 + \dots$.

These are exactly Theorem 7's retardation terms: $r^2/14c^2$ and $r^4/504c^4$ on $\Sigma$, and $r^2/18c^2$ on
$\Sigma_k$. So the grid supplies them, as it supplied the $1/14$ at the first order in the seventh experiment.

**What this answers.**
1. **The carried field's near zone is the largest single part of the second-order quadrupole.** For equal masses it is
   −3.75 of −3.36 in $A_2$. The model has it exactly, through step B's identity. A model without the carried field
   would lack this part.
2. **Leaving each body's own stress out of the carried field's source is right for the waves.** Each body's own fields
   alone contribute exactly 0. This includes the finite part at infinity taken about the centre of mass, where a
   moving body's own terms could have given something.
3. **One part does not come from the carried field: each body's own $\hat W$ at the other body.** It gives
   $-\tfrac23 + 5\nu$ in $A_2$. Because each body's own stress is left out of the carried field's source, the
   carried field's near zone does not contain the body's self part of $\hat W$. In the model, each body's own space is
   its exact one-body flow, which is Schwarzschild's. Written in harmonic coordinates, that space has exactly this
   self part. So the model has it, but from the one-body solution put into the moments' coordinates, not from the
   carried field. This is the same bookkeeping the note already flagged for the orbit, which the model has in ADM's
   coordinates while these moments are in harmonic ones.
4. **Every piece of general relativity's second-order quadrupole now has a named source in the model.** The parts
   are:
   - the first order and the bodies' clocks;
   - the carried field's near zone and source;
   - the grid's retardation;
   - each body's own exact field, written in harmonic coordinates.

   None is missing, and none needs a new rule.

**What is not done.**
- **The model's own construction, end to end.** That would mean carrying $\Sigma$, with its non-compact field terms,
  on the grid and reading the wave far away. Theorem 7's finite part at infinity then has to be matched to what a
  finite grid does with a source that falls off as $1/r^4$. This is a design question for W5, not settled here.
- **The carried field's near zone was not recomputed point by point for these integrals.** It is general relativity's
  by step B's identity, and step E2's quadrature (`crossField`) matched Fock's form to $10^{-5}$ to $10^{-4}$ at
  points. Doing that inside every integral here would only repeat that check.

## Step W5: the model's flux, and the timing

Built as `studies/second_order_timing.py`. The run is `logs/modelChecks/secondOrderTiming_2026-12-13_19-48-10/`, with
the output in `notes/review/scratch/second_order_timing.txt`. It takes a few seconds.

**The flux, piece by piece.** Step W1 split $f_2$ into seven pieces. Each is set here against the part of the model
that supplies it. The pieces add up to the review's $f_2$ for every $\nu$, with a difference of 0.

| Piece of $f_2$ | Equal masses | What supplies it in the model |
| --- | --- | --- |
| the orbit at the first order | +8.403 | EIH's circle (Parts 2 to 4) |
| the quadrupole at the first order | +2.998 | the seventh experiment, with the grid's retardation |
| the octupole and current quadrupole, Newtonian | 0 | the fifth experiment |
| the orbit at the second order | +1.417 | model 5.3 |
| the quadrupole at the second order | −13.068 | steps W3 and W4 |
| the octupole and current quadrupole at the first order | 0 | not built; general relativity's is used (built in step W7) |
| the hexadecapole and current octupole, Newtonian | +0.146 | carried by the grid in principle, not read; general relativity's is used (read in step W7) |
| **$f_2$** | **−0.104** | |

Two notes on this table:
- **The orbit.** Model 5.3's Hamiltonian is ADM's, coefficient by coefficient, so its circle written in harmonic
  coordinates is the review's eq. 373. The moments are in harmonic coordinates, so this is the circle they need. The
  energy at a given frequency is the same in any coordinates, and model 5.3's matches the formula used here.
- **The two pieces not built.** They are zero or small for equal masses. The first needs the first-order sources of
  the $\ell = 3$ moments, by the seventh experiment's recipe. The second needs only Newton's source retarded across
  the orbit, which the grid carries in every $\ell$ up to its largest.

**The quadrupole's piece, split.** On a circle the quadrupole's oscillating part goes as
$\mu r^2(A - B\,r^2\Omega^2/c^2)$, and $r^2\Omega^2/c^2 = x$ at the leading order. So its share of $f_2$ is
$2(A_2 - B_1)$. With W4's parts:

| Part | Its share of $f_2$ | Equal masses |
| --- | --- | --- |
| the bodies and the first-order field | $-\tfrac{1327}{108} + \tfrac{25457}{756}\nu - \tfrac{19493}{756}\nu^2$ | −5.480 |
| the carried field's near zone | $4 - \tfrac{172}{3}\nu + 24\nu^2$ | −8.833 |
| the carried field's source | $\tfrac{16}{63}(2 - 7\nu + \nu^2)$ | +0.079 |
| each body alone | 0 | 0 |
| each body's own $\hat W$ at the other | $10\nu - \tfrac43$ | +1.167 |

These add up to W1's piece, with a difference of 0.

**The timing.** These are the orbits between two frequencies, by TaylorT4 to the second order with the tail, as in
step D. Four versions are compared:
- **General relativity.**
- **The model.** This uses the flow and the carried field in the orbit and in the waves' source.
- **No second solve.** The carried field is solved once, for the waves. But its near zone is not put back into the
  source of the next order, so the near zone's part above is left out of $f_2$.
- **No near zone.** The near zone is used neither in the orbit nor in the waves. This is step D's Wilson and Mathews
  orbit, with no second solve.

| $\nu$ | From $x$ to $x$ | General relativity | The model | No second solve | No near zone |
| --- | --- | --- | --- | --- | --- |
| 1/4 | 0.005 to 0.02 | 11045.68 | 11045.68 | 11039.28 (−6.40) | 11041.03 (−4.65) |
| 1/4 | 0.00572 (10 Hz) to 1/6 | 8151.17 | 8151.17 | 8141.92 (−9.26) | 8144.44 (−6.74) |
| 0.16 | 0.005 to 0.02 | 17227.13 | 17227.13 | 17221.99 (−5.14) | 17223.73 (−3.40) |
| 0.16 | 0.00572 to 1/6 | 12707.32 | 12707.32 | 12699.89 (−7.43) | 12702.39 (−4.93) |

The brackets are the differences from general relativity in orbits. Halving the trapezium rule's points changes
nothing at the digits shown.

**What this answers.**
1. **The model's flux at the second order is general relativity's.** Five of its seven pieces are the model's own:
   the orbit at both orders, the quadrupole at both orders, and the Newtonian odd moments. The two not built are zero
   for equal masses and +0.146 in all.
2. **The carried field's near zone matters more in the waves than in the orbit.** Left out of the waves' source, it
   moves $f_2$ from −0.10 to +8.73 for equal masses. That is about 9 orbits, or 18 of the waves' cycles, from 10 Hz
   to $x = 1/6$, against step D's 2.6 orbits for leaving it out of the orbit. The two partly cancel when both are left
   out. So a model that fed the near zone back into the bodies' motion, but not into the waves' source, would be
   further from the observed signals than one that used it nowhere.
3. **So the second solve is not optional.** The model has to solve the carried field, form its near zone, and put it
   into the waves' source at the next order. That is what steps W2 to W4 did, in general relativity's terms.

**What is still not done.**
- **The model's own waves at this order, on the grid.** That means carrying $\Sigma$ with its non-compact field terms
  and reading the wave far away, as the seventh experiment did at the first order. It has two open questions:
  - how a finite grid stands in for Theorem 7's finite part at infinity;
  - how to put the carried field's near zone into the grid's source.

  The flux here is the model's by its parts, each checked, not by one run of the grid.
- **The two pieces not built,** listed in the table.
- **The website.** No page is changed by these steps. A page that quotes the model's second-order flux would need the
  usual footnote naming these studies, and the scorecards would need a line.

## Step W6: the model's own second-order wave on the grid (design)

**The aim.** Steps W3 to W5 showed that every piece of the second-order quadrupole has a named source in the model.
But they took each piece in general relativity's closed form: Fock's function for $\hat W$, point bodies with
Hadamard's partie finie, and the expanded retardation. W6 would do what the seventh experiment did at the first order:
- carry the source on the grid, with the model's own fields in it;
- let the grid's wave equation supply the retardation;
- read the $n = 2$ wave far away.

The answer is expected to be W4's, so this is a check that the model's machinery delivers it, not a new test against
general relativity.

**What is carried.** As in the seventh experiment, a scalar on the grid, $\Box\phi = -4\pi\Sigma$, in its $(\ell, m) =
(2, -2)$ harmonic. Its far amplitude is $-4\pi\int j_2(kr)\,\Sigma_{2,-2}\,r^2\,dr$, and $15j_2(z)/z^2 = 1 - z^2/14 +
z^4/504$ gives the first line of Theorem 7 with no retardation put in (W4).
- **$\Sigma_k$** goes the same way in $\ell = 3$. There $105j_3(z)/z^3 = 1 - z^2/18$ gives its $r^2/18$ term.
- **The $\Sigma_{ab}$ term** ($\tfrac{5}{54}$, $\ell = 4$) is taken directly from the bodies and the carried field's
  source, as the seventh experiment took the momentum term. It needs no retardation at this order.

**$\Sigma$'s ingredients, all the model's.** These are W2's terms, built point by point on the rings of the grid:
- **$V$ and $V_i$.** The bodies' first-order potentials, with $V$'s $c^{-2}$ retardation. These are the model's first
  order. On the grid, $V$'s own retarded solve gives them.
- **$\hat W$'s cross and motion parts.** The carried field's near zone, $\hat W = G\psi - \delta\,G\psi_{kk}$. Here
  $\psi$ is solved by Poisson's equation mode by mode from the cross stress and the bodies' momentum flux, as
  `studies/second_order_field.py` does (step B: $10^{-4}$ from Fock's form, with point bodies by Richardson's rule). This
  is the piece the carried field supplies through the second solve, and it is worth 9 orbits (W5).
- **$\hat W$'s self parts.** Each body's own field written in harmonic coordinates, in closed form (W4). They are needed
  only where they meet the other body.
- **Each body's own terms are left out.** W4 found they give exactly 0. Leaving them out also takes away the worst of
  the singularities.
- **The bodies' weights.** Each body's density in the other's metric to $c^{-4}$, exact, from W3's compact terms. These
  are placed on Gaussian bodies as the seventh experiment placed its first-order weights.

**Question 1: a finite grid and the finite part at infinity.** This is the main risk, and it decides the design.
Theorem 7's field terms are the near zone's: they are right only where $r \ll \lambda$. Carried out into the wave zone
on the grid, they go wrong. For example, $\Sigma$'s $c^{-2}$ part is $-\nabla^2(V^2)/2\pi G$ plus compact terms. Its
$\ell = 2$ part, against $j_2$, becomes $(k^2/2\pi G)\int j_2(kr)\,(V^2)_{2}\,r^2dr$. Far out, $(V^2)_2 \approx
2GM\cdot GQ/r^4$, and $\int j_2(kr)\,r^{-2}\,dr$ is of order $k$, not $k^2$. So the grid would add a term of relative size
$GMk/c^2 \sim x^{3/2}$. That is the size of the tail, $4\pi x^{3/2}$, but it is not the tail: the tail comes from the
retarded field in the wave zone (the sixth experiment), not from the near zone's instantaneous $V$ carried there. The
finite part at infinity is exactly what removes such terms from the source moments. So:
- **Carry $\Sigma$'s field terms only inside a radius $R_n$ in the near zone,** with $a \ll R_n \ll \lambda$, say
  $R_n = 10a$ to $20a$ at $x \le 0.002$. The bodies' compact terms are carried as now.
- **Outside $R_n$, add the field terms' finite part analytically.** Their $\ell = 2$ part is a series in $1/r$ whose
  coefficients W3's far expansion (the Cauchy sum in $1/r$) already gives exactly. The finite part of $\int_{R_n}^\infty$
  of each power is $-R_n^{q+1}/(q+1)$.
- **The check is that the sum does not depend on $R_n$.** Inside, the grid's retardation is exact; outside, it is
  expanded. So the two meet only to $(kR_n)^6$ and $GM/R_n$ beyond this order.

So on this point the model takes general relativity's practice, as it does for the bodies' regularization at this
order (step E2): the near zone's field ends where the far zone's own field, with its tail, takes over.

**Question 2: the singularities at the bodies.** With each body's own terms gone, what is left near body $a$ is a mixed
product such as $U_b\,|\nabla U_a|^2$. It goes as $\rho^{-4}$, which is not integrable, and Hadamard's partie finie
assigns it a value. There are two ways, and doing both is itself a check:
- **A: subtract.** W3's local expansion at each body gives the singular powers exactly. Subtract them with a smooth
  cut-off, carry the bounded remainder on the grid, and add their partie finie back as point weights. This is
  precise, and it is the recommended way.
- **B: smear and extrapolate.** Gaussian bodies of width $W$ make every term finite. The result is then
  $c_{-1}/W + c_0 + c_2W^2 + \dots$, a self-energy pole plus the answer. Fit it at three widths and keep $c_0$. General
  relativity's results at this order are known not to depend on the regularization (the ambiguities start at the
  third order), so A and B should agree. That would show the model's smeared bodies give the same answer.

**Precision: one piece at a time.** The $x^2$ term of the flux is $10^{-6}$ of it at $x = 0.001$, beyond what a grid
reads directly. But the far amplitude is linear in the source, so each piece of $\Sigma$ can be carried on its own:
- the $c^{-4}$ field terms by W4's groups;
- the compact terms;
- the $V^2$ term.

Then each piece's amplitude is read at its own leading order in $k$, against W3's and W4's numbers for that piece. The
precision needed is then that of the piece, about $10^{-4}$, not of the whole flux. Only the sum is checked against
$A_2$ and $B_1$.

**What would count.**
1. **The carried near zone's part, against W4.** That is $A_2 = \tfrac{10}{3} - \tfrac{94}{3}\nu + 12\nu^2$ and
   $B_1 = \tfrac43 - \tfrac83\nu$, at two mass ratios, to $10^{-3}$. This is the piece that only the second solve gives.
2. **The other parts, against W4's table,** to the same accuracy.
3. **The sum, against eq. 449.**
4. **No dependence on $R_n$** (question 1), **and A agreeing with B** (question 2).

**Cost and order.** About two days:
1. The bodies' weights and $\Sigma$'s $c^{-2}$ part on the grid, against the seventh experiment and W3. Half a day.
2. The carried near zone's $\hat W$ on the rings, and the $\hat W$ terms of $\Sigma$, by way A. A day.
3. The rest of $\Sigma$, $\Sigma_k$, the $R_n$ test and way B. Half a day.

The reusable parts already exist:
- `engine/wave_field.py`: `harmonicField` and the stretched line;
- `studies/second_order_field.py`: the mode-by-mode Poisson solve;
- W3's local and far expansions.

**Whether to do it.** W4 and W5 already settle the physics: every piece is named, each is the model's, and the flux
is general relativity's. W6 would show the machinery working end to end, with the model's own near zone in the
waves' source. That is worth having before a page claims "the model's own waves at the second order". It is not
needed for the claim that the model's flux at this order is general relativity's, which the note can make now with
its footnotes. If it is done, start with item 1 of "What would count", which is the one with something new in it.

## Step W6, first part: the carried near zone on the grid

**What was done.** Item 1 of the design's "What would count": the carried field's near zone in the waves' source, with
$\hat W$'s cross part taken from the model's own field instead of Fock's closed form. The study is
`studies/second_order_wave_grid.py`.
- **The cross part of $\hat W$ is solved on the grid.** Poisson's equation is solved mode by mode, on spheres about the
  centre of mass, from the cross stress of two Gaussian-smeared bodies, as `studies/second_order_field.py` does.
- **The motion part, $\sum m\,(v v - \delta v^2)/r$, is each smeared body's potential times $(vv - \delta v^2)$.** That
  is a closed form, so the grid has nothing to add to it.
- **Both go into the terms of $\Sigma$ where $\hat W$ appears,** $-(1/\pi)[\hat W_{ab}\,\partial_a\partial_b V +
  \nabla V\cdot\nabla\hat W_{kk}]$, with $V$ the smeared bodies' potential. The term is integrated on rings against the
  quadrupole's two projections. One gives $A_2$ and the other $B_1$.
- **Beyond a near-zone radius $R_n$, the finite part is added from W3's far expansion** (the design's question 1).
- **The bodies are smeared and the result is taken to zero width** (the design's way B). The bodies' own $\hat W_{kk}$
  terms are then not added separately: the smeared field's integral already holds them, as the point terms of
  $\partial_a\partial_b V$ at each body. One piece grows as $1/w$: each body's own motion field meeting its own
  potential, a smeared body's self-energy. Its coefficient is known exactly, $\sum_a \tfrac{16}{3} m_a^2 v_a^2
  y_a^2/\sqrt\pi$, and Hadamard's partie finie drops it, so it is taken away. The rest is fitted as $c_0 + c_1 w + c_2w^2$
  through five widths, from 0.1 to 0.025 separations, and read at $w = 0$.

The grid's retarded wave equation is not used here. These terms enter the quadrupole at its leading order, where no
retardation is needed. Reading the $\ell = 2$ wave far away belongs to items 2 and 3.

**Results.** The near zone's share of $A_2$ and $B_1$, against W4's fractions from Fock's $\hat W$:

| $X_1$ | $\nu$ | $A_2$, grid ($R_n = 4$) | $A_2$, W4 | $B_1$, grid | $B_1$, W4 |
| --- | --- | --- | --- | --- | --- |
| 0.5 | 0.25 | $-3.7474$ | $-3.7500$ | $0.66660$ | $0.66667$ |
| 0.7 | 0.21 | $-2.7148$ | $-2.7175$ | $0.77326$ | $0.77333$ |

- **$B_1$ agrees to $7\times10^{-5}$.** It comes from the motion part alone; the cross part gives none, as in W4.
- **$A_2$ agrees to $2.7\times10^{-3}$, or $7\times10^{-4}$ of its size.** That is within the spread of the zero-width
  fits, which is $3\times10^{-3}$ in $A_2$. Nearly all of it is in the cross part, whose value at one width falls off
  slowly with the width (as $w$, not $w^2$).
- **The answer does not depend on $R_n$.** With $R_n = 8$ the zero-width $A_2$ is $-3.7538$ and $-2.7212$, now on the
  other side of W4's values and again within its fits' spread, which is larger there ($1.2\times10^{-2}$). At one width
  the two radii differ by more. Smearing changes the far field of $\hat W$'s cross part at order $w^2$ (1.2% from
  Fock's at width 0.05), and that change sits between the two radii. It goes away at zero width.
- **The grid is converged.** Dividing the radial step by 1.5 and raising $L$ by half moves the cross part by
  $1\times10^{-4}$ at width 0.05, and the motion part by less than $10^{-6}$.

So the field the model carries, solved by its own Poisson step from its own cross stress, gives the near zone's share
of the second-order quadrupole as Fock's closed form does. That is the share worth 9 orbits in W5. The precision is
limited by the extrapolation in width. The design's way A, subtracting the singular part at each body, would remove
that limit and is the way to take if a page needs more than three figures.

Run: `logs/modelChecks/secondOrderWaveGrid_2026-12-13_21-32-47`, from the study's first form (both ratios, with the
check of $R_n$, about 40 minutes). The full run of the second part gives the same near-zone numbers.

The second part, below, carries the other parts of the source the same way.

## Step W6, second part: every part on the grid, the whole, and the retardation

**What was done.** The same study, `studies/second_order_wave_grid.py`, now carries every field term of the source on
the grid, split as W4 splits them:
- $\Sigma$'s $c^{-4}$ terms, with both projections;
- $\Sigma_k$'s $c^{-2}$ terms;
- $\Sigma_{ab}$'s field stress;
- the $V^2$ term.

The groups are W4's:
- **The bodies and the first-order field.** The smeared bodies' $V$, $V_i$ and their time derivatives, each pair
  taken between the two bodies.
- **The carried field's near zone.** As in the first part.
- **The carried field's source.** $\Sigma_{ab}$'s cross stress, the source `engine/wave_field.py` uses.
- **Each body's own $\hat W$ at the other.** Each body's own second-order field in harmonic coordinates, $m^2(nn -
  \delta)/4\rho^2$, met by the other body's fields. It is softened within $w$ of its own body, where it meets only the
  other body's smooth fields, so the softening goes away at zero width.
- **Each body alone is left out.** The model drops it, since it moves rigidly with the body and radiates nothing,
  and W4 found it gives 0.

**The bodies' weights.** Each body's density in the other's metric, and Theorem 7's compact terms, are added exactly
from W3. The point terms of the second derivatives at the other body, $\tfrac43 m_a\hat W_{kk}$ and $-\tfrac83
m_aV_b\cdot v_a$, are not added: the smeared bodies' fields hold them.

**Two poles.** Two pieces grow as $1/w$. Each is a smeared body's self-energy met by a smooth field, and each has an
exact coefficient:
- **Each body's own motion field met by its own potential:** $\sum_a \tfrac{16}{3}m_a^2v_a^2y_a^2/\sqrt\pi\,w$, as in
  the first part.
- **$-\tfrac{7}{2\pi}U_b|\nabla U_a|^2$, in the first-order field:** $-14\sum_a m_a^2m_by_a^2/\sqrt\pi\,w$.

Both are taken away. A logarithm would need an odd power near a body, and the symmetric smeared body has none.

**Results**, at $R_n = 4$, with the bodies taken to zero width through five widths:

| Part | $A_2$, grid | $A_2$, W4 | $B_1$, grid | $B_1$, W4 |
| --- | --- | --- | --- | --- |
| **$X_1 = 0.5$** | | | | |
| the bodies and the first-order field | $-0.2136$ | $-0.2095$ | $2.53068$ | $2.53059$ |
| the carried field's near zone | $-3.7474$ | $-3.7500$ | $0.66660$ | $0.66667$ |
| the carried field's source | $0.01983$ | $0.01984$ | $-0.01983$ | $-0.01984$ |
| each body's own $\hat W$ at the other | $0.5842$ | $0.5833$ | $0$ | $0$ |
| **the whole, and eq. 449** | $-3.35697$ | $-3.35636$ | $3.17744$ | $3.17741$ |
| **$X_1 = 0.7$** | | | | |
| the bodies and the first-order field | $-0.5731$ | $-0.5691$ | $2.60733$ | $2.60727$ |
| the carried field's near zone | $-2.7148$ | $-2.7175$ | $0.77326$ | $0.77333$ |
| the carried field's source | $0.03644$ | $0.03645$ | $-0.03644$ | $-0.03645$ |
| each body's own $\hat W$ at the other | $0.3842$ | $0.3833$ | $0$ | $0$ |
| **the whole, and eq. 449** | $-2.86720$ | $-2.86678$ | $3.34414$ | $3.34415$ |

- **The whole agrees with eq. 449:** $A_2$ to $6\times10^{-4}$ and $4\times10^{-4}$, $B_1$ to $3\times10^{-5}$ and
  $1\times10^{-5}$.
- **Each part agrees with W4 to $4\times10^{-3}$ or better.** The parts' errors partly cancel in the whole. They come
  mostly from the slow, first-power fall with the width in the field terms near the bodies, which the extrapolation
  leaves at the $10^{-3}$ level.
- **The fits' spread, carried through the ledger and added in size, is $9\times10^{-3}$ in $A_2$ and $6\times10^{-4}$
  in $B_1$.** That is a cautious bound; the whole's actual errors are ten times smaller.
- **The grid is converged.** A finer grid moves every value by $1\times10^{-4}$ or less.
- **The answer does not depend on $R_n$, within the extrapolation's spread.** At equal masses, with $R_n = 8$, the
  whole's $A_2$ is $-3.36338$, $6.4\times10^{-3}$ from $R_n = 4$, and $B_1$ moves by $6\times10^{-6}$. The shift is the
  near zone's alone, as in the first part. Smearing changes the cross part of $\hat W$ far from the bodies at order
  $w^2$, and with more of that region on the grid, its fits spread more ($1.2\times10^{-2}$ in $A_2$). So the smaller
  near-zone radius is the better one here.

**The retardation.** In the sum, the terms that carry the retardation are taken as Theorem 7 gives them: W3's
$r^2/14$, $r^4/504$ and $r^2/189$ weights, and the $V^2$ term's time derivatives. The study's "retardation" part shows
that the grid's own wave equation supplies them:
- **The setup.** The smeared bodies' density in $(\ell, m) = (2, 2)$ and $(3, 3)$ is carried by `engine/wave_field.py`'s
  `harmonicField`, the wave equation at one frequency by fourth-order differences with an outgoing edge, at six values
  of $k$.
- **The fit.** The far field, divided by the static moment, is fitted as $1 - ak^2 + bk^4$.
- **The result.** $a$ comes out as $M_{\ell+4}/2(2\ell+3)M_{\ell+2}$ to $10^{-9}$, and $b$ as
  $M_{\ell+6}/8(2\ell+3)(2\ell+5)M_{\ell+2}$ to $5\times10^{-9}$, where $M_n = \int r^n\sigma_{\ell m}\,dr$. For a point
  at $y$ these are $y^2/14$ and $y^4/504$ for $\ell = 2$, and $y^2/18$ for $\ell = 3$: Theorem 7's weights.

So the retardation the grid's wave would put on each piece is the one the sum uses.

**What this shows.** The second-order quadrupole, and with it the flux of W5, comes out of the model's own pieces:
- the smeared bodies;
- the carried field solved by its own Poisson step;
- the closed-form one-body fields;
- the grid's wave equation for the retardation.

It matches general relativity's eq. 449 to better than $10^{-3}$ at two mass ratios. The bodies' regularization agrees
too: smeared bodies taken to zero width give Hadamard's partie finie at this order, with the two self-energy poles
known exactly, which is the design's question 2 answered by way B.

Runs: `logs/modelChecks/secondOrderWaveGrid_2026-12-13_23-24-33` (both ratios, about 30 minutes),
`logs/modelChecks/secondOrderWaveGrid_2026-12-13_23-25-55` (the retardation, seconds), and
`logs/modelChecks/secondOrderWaveGrid_2026-12-13_23-52-51` (the check of $R_n$, about 25 minutes). Their outputs are in `notes/review/scratch/second_order_wave_grid.txt`, `second_order_wave_retardation.txt` and
`second_order_wave_grid_rn.txt`.

**Not done.**
- **Way A at the bodies.** Subtracting the singular part instead of smearing would give more figures. Nothing here
  needs them.
- **The whole time series.** The pieces are read one at a time at their leading order in $k$, not as one time series
  stepped on the grid. A stepped run would have to read the $x^2$ term at $10^{-6}$ of the wave, which is the reason
  the design goes piece by piece.
- **The two pieces of $f_2$ taken from general relativity** (W5). Step W7 does them.

## Step W7: the two pieces of $f_2$ that were still general relativity's

Built as `studies/second_order_odd_moments.py`. The run is `logs/modelChecks/secondOrderOddMoments_2026-12-14_08-02-09`,
with the output in `notes/review/scratch/second_order_odd_moments.txt`. It takes about 25 minutes: 6 for the first
part on one core, and 20 for the second on three.

Step W5 left two pieces of $f_2$ in general relativity's form: the octupole and current quadrupole at the first order,
and the Newtonian hexadecapole and current octupole. This step makes both the model's own.

### The first-order octupole and current quadrupole

On a circle of separation $r$, the review gives (eqs. 448–454)
$$I_{ijk} = -\mu\Delta\left(D\,x^{\langle ijk\rangle} + F\,\frac{r^2}{c^2}v^{\langle ij}x^{k\rangle}\right),\qquad
J_{ij} = -\mu\Delta\,H\,L^{\langle i}x^{j\rangle},$$
with $D = 1 - \nu g$, $F = 1 - 2\nu$ and $H = 1 + (\tfrac{67}{28} - \tfrac27\nu)g$, where $g = Gm/rc^2$. Write $d$ and
$h$ for the $g$ coefficients of $D$ and $H$. The flux piece is then
$(1 - 4\nu)(8202d - 8201F + 168h)/3024$. This follows from W1's flux study with $D$, $F$ and $H$ left free, and with
general relativity's values it gives W1's piece exactly.

The study builds $d$, $F$ and $h$ from Theorem 7 at the first order, using the model's parts:
- **The bodies' densities.** $\sigma = m(1 + \tfrac32v^2 - U)$ for the mass moments. For the current moments,
  $\Sigma_i$'s compact part is $mv(1 + \tfrac12v^2 + 3U)$: W2's $\sigma_i(1 + 4V/c^2)$.
- **$\Sigma_i$'s field terms.** W2 gives them as $(3/4\pi G)\,\partial_tV\,\partial_iV + (1/\pi G)\,\partial_kV(\partial_iV_k
  - \partial_kV_i)$. They are built from the model's own $V$ and $V_i$, for smeared bodies on rings, with each body
  alone left out. The result is taken to zero width through five widths, as a polynomial in $w^2$: a symmetric smeared
  body changes these integrals by even powers of its width only. The current quadrupole needs these terms. The mass
  moments do not, since at this order their field terms are a Laplacian (W2's check).
- **The retardation.** It comes from the grid's own wave equation. The smeared bodies' density in $(3,3)$ and $(3,1)$,
  and the curl of their current in $(2,1)$, are carried by `harmonicField`. The far field's $k^2$ coefficient goes into
  the sum at each mode's own frequency, after being taken to zero width. The curl of the current, $x\cdot\nabla\times\Sigma$,
  is the source of the current moments.
- **The momentum and stress terms.** $-\tfrac79\tfrac{d}{dt}\int\hat x_{ijka}\sigma_a$ and
  $-\tfrac{5}{28}\tfrac{d}{dt}\int\epsilon_{ab\langle i}\hat x_{j\rangle ac}\sigma_{bc}$, taken from the bodies.

The orbit is Newton's circle. At this order a circle's centre of mass is Newton's, and $D$, $F$ and $H$ are at a given
$r$.

| $X_1$ | $d$ | $F$ | $h$ | the flux piece | general relativity's |
| --- | --- | --- | --- | --- | --- |
| 0.7 | $-0.210000$ ($-1\times10^{-9}$) | $0.580000$ ($2\times10^{-9}$) | $2.332861$ ($4\times10^{-6}$) | $-0.322068$ | $-0.322068$ |
| 0.9 | $-0.090000$ ($6\times10^{-10}$) | $0.820000$ ($-1\times10^{-9}$) | $2.367154$ ($1\times10^{-5}$) | $-1.495305$ | $-1.495306$ |

The brackets are the differences from general relativity.
- **The field terms matter.** The bodies' densities, the stress term and the retardation give $h = 2.5979$ and
  $3.0521$. $\Sigma_i$'s field terms add $-0.2650$ and $-0.6850$, which general relativity's $-1 + \tfrac72\nu$ also
  gives. So the current quadrupole is the first moment in which the field's own momentum enters the waves, one order
  before the mass quadrupole's field energy (W2 to W6).
- **The retardation is exact.** The grid's weights at zero width are the point bodies' $y^2/18$ and $y^2/14$, to
  $10^{-10}$.

### The Newtonian hexadecapole and current octupole

These need only Newton's source, retarded across the orbit. The fifth experiment's carried field
(`studies/wave_field_next.py`) carries it in every mode, with the wave equation's own retardation. The study reads its
wave far away and splits each harmonic by $\ell$ on spin-weighted harmonics:
- **At four times the orbit's frequency**, the $\ell = 4$ part is the hexadecapole's $m = 4$.
- **At twice the frequency**, the $\ell = 4$ part is the hexadecapole's $m = 2$, and the $\ell = 3$ part is the current
  octupole's $m = 2$.

Each power is divided by $(1 - 3\nu)^2x^2F_N$ and taken to $x = 0$ through four values of $x$:

| Part | Equal masses | 1.4 and 0.35 | General relativity's |
| --- | --- | --- | --- |
| the hexadecapole, four times the frequency | $2.25718$ | $2.25734$ | $8960/3969 = 2.25750$ |
| the hexadecapole, twice the frequency | $0.0012591$ | $0.0012594$ | $5/3969 = 0.0012598$ |
| the current octupole, twice the frequency | $0.0793651$ | $0.0793651$ | $5/63 = 0.0793651$ |
| **the three together** | $2.33780$ ($-1.4\times10^{-4}$) | $2.33796$ ($-7\times10^{-5}$) | $9280/3969 = 2.33812$ |

As $f_2$'s piece this is $0.14611$ for equal masses, against general relativity's $0.14613$.

**The fifth experiment's components.** That study carried four of the field's components: $\psi^{xx} - \psi^{yy}$,
$\psi^{xy}$, $\psi^{xx} + \psi^{yy}$ and $\psi^{zz}$. It left out $\psi^{xz}$ and $\psi^{yz}$, because its design note
said reflection in the orbit's plane makes them zero. Reflection only makes them odd in $z$, and the field's cross
stress gives them a source off the plane. They are now carried in that study, as $Q = \psi^{xz} + i\psi^{yz}$, and this
study uses them from there.
- **The hexadecapole at twice the frequency needs them.** Without them it comes out as $0.0109$ for equal masses and
  $0.00102$ for 1.4 and 0.35, instead of $0.00126$. A wave built from the hexadecapole alone confirmed the cause: read
  through the four components, 76% of it shows up as $\ell = 2$.
- **The fifth experiment's own result was affected.** Without these components, the wave at the orbit's frequency
  came out $1.0024$ to $1.0064$ of general relativity's share for 1.4 and 0.35, with a gap that goes as $\sqrt x$, which
  that study had put down to the source's reach. With them, the ratio is $0.99943$ to $0.99993$, and the gap goes as
  $x$ and closes at $x = 0$. Both read general relativity's share at $x = 0$, so Part 5's statement stands. The wave
  at three times the frequency moves by $6\times10^{-4}$ at $x = 0.004$, and by less than $10^{-4}$ at $x = 0.0005$.
  The fifth experiment's study and its section of `notes/trace-free-field-design.md` are corrected, and its rerun is
  `logs/modelChecks/waveFieldNext_2026-12-14_08-17-37`.
- **The tail does not change.** The sixth experiment (`studies/wave_field_tail.py`) uses the same grid. Rerun with
  $Q$, its tail is the same to the digits quoted: $0.9992$ of $4\pi$ for the flow.
- **The source's reach and the modes' cut-off make no difference.** At $x = 0.001$, a reach of 120 or 480
  separations, in place of 240, and modes to $\ell = 4$ or 8, in place of 6, change nothing at the digits shown.

### What this gives

All seven pieces of W5's split of $f_2$ are now the model's own: the orbit at both orders, the quadrupole at both
orders, and the odd and higher moments at both orders. Each is checked against general relativity's closed form. The
second-order flux is general relativity's piece by piece, with no part taken from it.

**Not done.**
- **The website.** As after W5, no page quotes the second-order flux yet.

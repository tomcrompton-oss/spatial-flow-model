# The second order beyond Newton: a design note

December 2026. This is a working note, not a website page. It plans the first test at which the model could
disagree with general relativity. It follows `notes/trace-free-field-design.md`, whose eight experiments carried the
waves to the first order beyond Newton and found the model in agreement there. That agreement was guaranteed: at that
order the waves need only the near zone's space and the bodies' motion to the first order, and the model's are general
relativity's.

## Where the model could part from general relativity

The model's space is taken from general relativity's metric, to the first order beyond Newton, written in the
model's slicing. In that slicing, clocks keep free-fall time. Part 2's "space stretched across the flow" is that space.

**Correction (step A, below).** This note first said that space was conformally flat at that order, with the stretch
along $\mathbf u\mathbf u$ only a matter of coordinates. Step A found that wrong. For a body in another's tide, the
model's first-order space has a Cotton–York tensor that is not zero. The part that no change of coordinates removes
comes from the slicing itself. General relativity's harmonic slice, $(1 + 2U)\delta_{ij}$, is conformally flat. The
free-fall slice through the same spacetime is not. So the model is not an IWM-like approximation in another slicing,
and the comparison below is not "conformally flat against not". What matters is the field-stress term
$\hat W_{ij}$, which follows.

At the second order this stops being true in general relativity. In harmonic coordinates the spatial metric at
$O(c^{-4})$ contains the potential $\hat W_{ij}$, sourced by the bodies' stress and by the field's own stress
$\partial_iU\,\partial_jU$. Its trace-free part is not a gradient. The approximation that keeps space conformally flat,
Isenberg, Wilson and Mathews' (IWM), is known to agree with general relativity at the first order and to depart from
it at the second. The literature to read and cite before any page says so:
- J. Isenberg's 1978 preprint, published 2008 in *Int. J. Mod. Phys. D* 17, 265;
- Wilson and Mathews 1995;
- R. Rieth's 1997 analysis of the conformally flat condition at the second order;
- Schäfer and Gopakumar, *Phys. Rev. D* 69, 021501 (2004).

These citations are from memory and must be checked before use.

So the question has two halves:
1. **Does general relativity's second-order space, in the model's slicing, have a trace-free part?** That is, does the
   Cotton–York tensor of the spatial metric fail to vanish at $O(c^{-4})$ when the slicing has unit lapse, as it does
   for maximal slicing? The slicing changes the spatial metric at this order, so this has to be checked and not
   assumed.
2. **If it does, does the model supply it?** The model now carries space's trace-free part as a field (step 5.2). That
   field's near zone, its instantaneous part, is sourced by the bodies' stress and the field's stress. In general
   relativity those are $\hat W_{ij}$'s sources. If the carried field's near zone is fed back into the space the
   bodies move in, the model has the part IWM lacks. If it is not, the model at the second order is an IWM-like
   approximation in another slicing, and should disagree with general relativity by an amount that grows with $\nu$.
   For a test body round a heavy one ($\nu \to 0$) there is no disagreement, since one body's space is flat in the
   model's slicing.

Either answer is worth having. The first would show that the flow plus its carried field is general relativity at the
second order. The second would give a definite, computable difference, of the kind detectors constrain through a
binary's phasing at the second order.

## The steps

**Step A: algebra (sympy).**
- **Write general relativity's second-order near-zone metric for two point masses in the model's slicing.**
  - The harmonic potentials $V$, $V_i$, $\hat W_{ij}$, $\hat R_i$ and $\hat X$ are in Blanchet's review
    (`references.md`), with closed forms for two bodies, including the $\ln(r_1 + r_2 + r_{12})$ function in
    $\hat W_{ij}$.
  - The time is changed to free-fall time, $t \to t + S/c^2 + S_4/c^4$, with $S$ the first-order action. This gives the
    lapse 1, and reads off the shift and the spatial metric to $O(c^{-4})$.
- **Compute the spatial metric's Cotton–York tensor at $O(c^{-4})$**, symbolically or at sample points.
- **The answer is yes or no.** Expected: non-zero, through the cross terms $\partial_iU_1\,\partial_jU_2$, and zero when
  either mass is zero.
- **Cost:** a few days. It needs care with the free-fall time at the second order, where the flow's own
  second-order correction enters.

**Step B: the carried field's near zone against $\hat W_{ij}$.**
- If step A's answer is yes, compare the trace-free part that step A finds with the near zone of the field that
  `engine/wave_field.py` carries.
- That field's source is `wave_field.py`'s bodies and cross stress. Its instantaneous part, the solution of Poisson's
  equation with that source, is a candidate for $\hat W_{ij}$'s trace-free part.
- The check is point by point on the grid, for a circular binary, against step A's closed form.
- **What could go wrong:** the two may differ by a gradient, because of the coordinates. The comparison should be of
  the Cotton–York tensor, or of the transverse-traceless part, not of the raw components.

**Step C: what it does to the orbit.** This is the test that matters.
- **The quantity is gauge-invariant:** the circular orbit's energy against $x$,
  $$E = -\tfrac12\mu c^2x\left[1 - \left(\tfrac34 + \tfrac{\nu}{12}\right)x
  + \left(-\tfrac{27}{8} + \tfrac{19}{8}\nu - \tfrac{\nu^2}{24}\right)x^2\right].$$
- **Compute it three ways:**
  - general relativity's;
  - the model with its second-order space but no trace-free part;
  - the model with the carried field's part fed back.
- **The route:** the model at the second order needs equations of motion it does not have. A body moving with its
  space, averaged as in step 4.1, at the next order, needs the second-order flow too. The cheapest way to the energy
  is the conservative two-body Hamiltonian at the second order with and without the trace-free terms. The IWM
  literature has done the second of these in maximal slicing, and the energy is slicing-independent. So step C can
  start from the literature's IWM energy, checked by our own sympy, before anything is built in the engine.
- **The periastron advance at the second order** is a second gauge-invariant check. Take its coefficient from
  Blanchet's review, and check it, before use.

**Step D: the flux at the second order.** Only after C.
- **GR's circular flux at $x^2$** is $-\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2$. This
  coefficient is from memory: check it against Blanchet's review.
- **The source:** at this order the field's own energy and stress enter the waves' source, as a non-compact source.
  The carried field supplies it if its second-order iteration is done: solve, form the field's stress from the
  carried field, and solve again.
- **What it gives:** the second-order phasing, and the inspiral's orbit count to the order detectors constrain.

## What would count

- **Agreement:** step A yes, step B matching to the grid's accuracy, and step C's third way giving general relativity's
  $x^2$ coefficient. Then the flow, carrying its trace-free part, is general relativity at the second order, and the
  model's claim to be a picture of general relativity extends there.
- **Disagreement:** step C's second way differing from general relativity, with the field not fed back. Then the model
  as Parts 2 to 4 built it, with space taken only from the constraints, is IWM-like at the second order. It would need
  the carried field to be right. That is a statement about the model's construction, and worth a page.
- **A surprise:** step A no. Then the model's slicing makes second-order space conformally flat where maximal slicing
  cannot. That would be new, and would need checking with great care, because it would contradict the usual reading
  of the IWM results.

## Order and cost

Step A first. It is algebra, it decides whether B is needed, and it is cheap compared with anything in the engine.
Then step C from the literature's Hamiltonians, checked by sympy. Steps B and D build on the engine and are the large
pieces. Nothing here changes the website until step C has an answer.

## Step A: what was found

Built as `studies/second_order_space.py`. The run is `logs/modelChecks/secondOrderSpace_2026-12-12_23-11-03/`, with the output
in `notes/review/scratch/second_order_space.txt`. It uses sympy with exact derivatives, evaluated at three points.

**The measure.** The linear Cotton–York tensor $C_{ij}$ of a perturbation of flat space. A change of coordinates and a
rescaling both give zero; a plane wave's TT part does not. These checks are in the run.

**The setting.** A body of mass $m$ in a static outside field, to first order in that field:
- **a uniform field**, where the equivalence principle says nothing can show;
- **a tide**, where something can.

The model's flow is the eikonal one, solved along the body's radial rays.

| Space | Uniform field | Tide |
| --- | --- | --- |
| first order, the harmonic slice $2U\delta_{ij}$ | 0 | 0 |
| first order, the model's slice $2U\delta_{ij} - u_iu_j$ | 0 ($10^{-15}$) | **not 0** (1.19) |
| second order, the field-stress term $4\hat W_{ij}$, its part in $mT$ | 0 ($10^{-16}$) | **3.52** |

**What this answers.**
1. **The model's first-order space is not conformally flat** where there is a tide. What makes it so is the free-fall
   slicing, through the $u_iu_j$ stretch. This corrects the note above and `notes/trace-free-field-design.md`, which
   said the model's space had no trace-free part at that order. The model's space is exactly general relativity's
   first-order space in this slicing, and that has one.
2. **At the second order, general relativity's space gains $4\hat W_{ij}/c^4$**, where
   $\nabla^2\hat W_{ij} = -\partial_iU\,\partial_jU$ for bodies at rest. That is the field's own stress. It enters the
   free-fall slice additively: changing the slicing brings in $g_{00}$, $g_{0i}$ and the slicing's gradient, none of
   which contain $\hat W$ before $c^{-6}$. For a body in a tide its Cotton–York tensor is not zero, so no change of
   coordinates or rescaling removes it. In a uniform field it is zero, as the equivalence principle requires. In the
   harmonic slice this term is the whole of the $c^{-4}$ Cotton–York tensor. That is the known result that
   conformal flatness fails at the second order, and this reproduces it.
3. **So step B is needed.** The model's space is built from its flow (the stretch) and from the constraints (the
   rescaling). It has no term sourced by the field's own stress. The near zone of the field the model carries (step
   5.2) is the candidate. In harmonic gauge, $\hat W_{ij}$ is the instantaneous part of the field $\bar h^{ij}$ at
   $c^{-4}$.

**Not settled by step A.**
- **Whether the model's own second-order terms mimic $\hat W$'s Cotton–York part.** These are the flow's
  second-order stretch, with $u^2 = 2U(1 - U/c^2)$, and the slicing's own $c^{-4}$ terms. They are local in $U$ and
  $u$, whereas $\hat W$ is a Poisson integral of the field's stress, so an exact match would be a coincidence. The
  check is to write general relativity's full second-order free-fall slice, as step A's first bullet planned, and
  compare its Cotton–York tensor with that of the space the model's rule gives. That needs the model's rule at the
  second order to be written down first. It is not yet defined.
- **The far field.** The tidal expansion is valid near one body. The full two-body $\hat W_{ij}$, with its
  $\ln(r_1 + r_2 + r_{12})$ term, is the next check, and step B's grid comparison will use it.

## Step B: what was found

Built as `studies/second_order_field.py`. The run is `logs/modelChecks/secondOrderField_2026-12-12_23-18-19/`, with the
output in `notes/review/scratch/second_order_field.txt`. It takes about two minutes.

**The algebra first.** The field the model carries, $\psi_{ij}$ with $h_{ij} = (4G/c^4)\psi_{ij}$, has the bodies'
momentum flux $\sum m v_iv_j$ and the field's cross stress as its source (`engine/wave_source.py`, Landau and
Lifshitz's form). Its near zone solves Poisson's equation with that source. General relativity's
$\hat W_{ij} - \tfrac12\delta_{ij}\hat W_{kk}$ solves Poisson's equation with
$-4\pi G\sigma_{ij} - (\partial_iU\,\partial_jU - \tfrac12\delta_{ij}|\nabla U|^2)$. For point bodies,
$\sigma_{ij} = \sum m v_iv_j$, and the field part's cross term is $\psi$'s. So
$G\psi_{ij} = \hat W_{ij} - \tfrac12\delta_{ij}\hat W_{kk}$ exactly at this order. The $\delta_{ij}$ term is a rescaling
and has no Cotton–York tensor, so $4G\psi_{ij}/c^4$ carries exactly the part of $4\hat W_{ij}/c^4$ that step A found no
change of coordinates or rescaling removes. Each body's own term, $U_1$ with $U_1$, moves with its body; in the model's
slicing one body's space is flat, so only the cross term is new.

**The check.** Two bodies at rest, $m_1 = 1$ and $m_2 = \tfrac12$, separation 1, $G = 1$.
- **GR's closed form.** Fock's function gives
  $\hat W^{\rm cross}_{ij} = -G^2m_1m_2(\partial_{1i}\partial_{2j} + \partial_{1j}\partial_{2i})\ln(r_1 + r_2 + r_{12})$,
  with $\partial_1, \partial_2$ taken with respect to the bodies' positions. Its Laplacian matches its source to
  $5\times10^{-15}$. It is finite at the bodies and falls off at large $r$, so it is the same solution as Poisson's
  integral.
- **The model's field.** Poisson's equation is solved mode by mode, up to $L$, from `wave_field.py`'s Gaussian bodies
  of width $W$ and its cross stress. The radial grid is `wave_field.py`'s line. The field is compared with the closed
  form at five points away from the bodies. The difference below is the largest over the six components, as a
  fraction of the largest component.

| Field | Point 1 | Point 2 | Point 3 | Point 4 | Point 5 |
| --- | --- | --- | --- | --- | --- |
| $W = 0.1$ | 0.11 | 0.045 | 0.049 | 0.045 | 0.042 |
| $W = 0.05$ | 0.028 | 0.011 | 0.012 | 0.011 | 0.011 |
| $W = 0.025$ | 0.0071 | 0.0028 | 0.0031 | 0.0029 | 0.0027 |
| point bodies (Richardson's rule in $W^2$) | $1.1\times10^{-4}$ | $3\times10^{-5}$ | $5\times10^{-5}$ | $8\times10^{-5}$ | $5\times10^{-5}$ |

The smearing's part goes as $W^2$, a quarter each time $W$ halves. Raising $L$ from 24 to 36, or halving the radial
step, changes nothing at the digits shown. Point 1 is 0.22 from the heavier body, the others between 1 and 3 from the
centre.

- **The geometry across the binary.** The closed form's Cotton–York tensor is not zero at any of the five points:
  49, 0.48, 0.73, 0.029 and 0.19 (largest component, in these units). It goes as $m_1m_2$. This settles step A's open
  item on the far field: the part no coordinates remove is there across the whole binary, not only in a tide.

**What this answers.**
1. **The model's carried field contains GR's missing second-order part of space, exactly.** The near zone of the
   field that `wave_field.py` carries, as its source is written, is $\hat W_{ij} - \tfrac12\delta_{ij}\hat W_{kk}$.
2. **The model does not yet use it there.** Two things stand between the field and the bodies' space:
   - **The modes.** The engine carries only the modes that radiate ($l \le 4$, at the radiating $m$). The near zone
     needs the full field, but its instantaneous part is only a Poisson solve, which is cheap.
   - **The feedback.** The bodies move in the space built from the flow and the constraints. Adding
     $4G\psi_{ij}/c^4$ to it, less its trace, is the step C model's "third way". The trace is left out because the
     constraints already fix space's scale at this order, and the Cotton–York tensor does not see it.
3. **A caveat on the source.** `wave_field.py` uses the field stress in harmonic (Landau and Lifshitz) form.
   `wave_source.py` notes that in the model's own slicing the second-order terms are the flow's, and differ from
   point to point near the bodies. This step takes the harmonic form, as the waves' work did, and relies on step A's
   finding that $\hat W$ enters the free-fall slice additively. Writing the source in the model's own slicing is not
   done here.

**Still open.** Whether the model's own second-order terms, the stretch with $u^2 = 2U(1 - U/c^2)$ and the slicing's
$c^{-4}$ terms, add a Cotton–York part of their own. That needs the model's second-order rule, and belongs with step C.

## Step C: what was found

Built as `studies/second_order_energy.py`. The run is `logs/modelChecks/secondOrderEnergy_2026-12-13_00-03-44/`, with the output in
`notes/review/scratch/second_order_energy.txt`.

**What is computed.** Without the carried field's near zone, the model's space at the second order lacks the
transverse-traceless (TT) part of $4\hat W_{ij}$, ADM's $h^{\rm TT}_{(4)}$ (steps A and B). Space is then conformally
flat at that order, as in Wilson and Mathews' approximation. The energy that goes with that part is the TT field's,
once its field equation is solved and put back into ADM's Hamiltonian:
$$H_{\rm TT} = -\frac{4\pi G}{c^4}\,Q(S, S), \qquad
Q(X, Y) = \int\!\frac{d^3k}{(2\pi)^3}\,\frac{X^*(\mathbf k)\,\Pi\,Y(\mathbf k)}{k^2}, \qquad
S_{ij} = \sum m v_iv_j\,\delta + \frac{\partial_iU\,\partial_jU}{4\pi G},$$
with $\Pi$ the TT projector. The TT field's energy density, $c^4|\nabla h|^2/64\pi G$, and its coupling to a body,
$-h_{ij}p_ip_j/2m$, give $h = 4\hat W^{\rm TT}$ from the field equation, which checks both. Each body's own field
stress drops out, because the TT projector removes anything built from $\delta_{ij}$ and $k_ik_j$ alone. What is left
is a sum of 3D integrals of closed forms: the TT kernel between the bodies, the kernel against the cross stress, and
the cross stress against itself through step B's closed form for $\hat W$.

**The energy.** On a circle, at a given frequency, a small change $\delta H$ to the Hamiltonian changes the energy by
$\delta H - \Omega\,d\delta H/d\Omega$. With $-H_{\rm TT} = \mu c^2\kappa x^3$, the energy's $x^2$ coefficient $e_2$
gains $2\kappa$.

| Part of $\kappa = -H_{\rm TT}/\mu c^2x^3$ | Value |
| --- | --- |
| the bodies' momentum fluxes, each against the other's | $3\nu^2/8$ |
| each body's momentum flux against the cross stress | $3\nu/4$ |
| the cross stress against itself | $\nu/2$ |
| **$\kappa$** | **$5\nu/4 + 3\nu^2/8$** |

The fit is to two mass ratios ($m_1/m_2 = 1$ and 9) and holds on the other two to $10^{-5}$. The quadrature is checked against two
integrals known in closed form, to $10^{-6}$, and changes $\kappa$ by $2\times10^{-7}$ when refined.

**Against the literature.** Damour, Jaranowski and Schäfer (2000, Phys. Rev. D 62, 044024; gr-qc/9912092, eq. 57)
give Wilson and Mathews' truncated Hamiltonian at the second order, ADM's with $h^{\rm TT} = 0$. On circles its
difference from ADM's is $\tfrac38\nu^2p^4/r + \tfrac34\nu p^2/r^2 + \tfrac12\nu/r^3$. That is this study's three
parts, term by term: the study's fit gives $0.375\nu^2$, $0.750\nu$ and $0.500\nu$, to $10^{-4}$. ADM's Hamiltonian itself is checked against general relativity's $e_1$, $e_2$ and periastron
advance.

| Energy's $x^2$ coefficient $e_2$ | Formula | $\nu = 1/4$ |
| --- | --- | --- |
| general relativity | $-\tfrac{27}{8} + \tfrac{19}{8}\nu - \tfrac{1}{24}\nu^2$ | $-2.7839$ |
| the model without the carried field's near zone (Wilson and Mathews) | $-\tfrac{27}{8} + \tfrac{39}{8}\nu + \tfrac{17}{24}\nu^2$ | $-2.1120$ |
| the model with it fed back | general relativity's | $-2.7839$ |

**What this answers.**
1. **The model as Parts 2 to 4 built it disagrees with general relativity at the second order.** Its space is taken
   from the flow and the constraints. It has no part from the field's own stress, so its dynamics at this order are
   Wilson and Mathews'. The disagreement is $2\kappa = 5\nu/2 + 3\nu^2/4$ in $e_2$, which is 0.67 for equal masses, a
   quarter of the coefficient. It is zero for a test body, as it must be, since one body's space is conformally flat.
2. **With the carried field fed back it agrees.** Step B showed that the carried field's near zone is $4\hat W$'s
   TT part, exactly. Feeding it into the space the bodies move in restores $H_{\rm TT}$, so the energy is general
   relativity's. This is a statement of construction, not a separate computation: the model with its carried field
   is general relativity at this order in the conservative dynamics.
3. **What the third way assumes.** The model's own second-order flow terms (its stretch with $u^2 = 2U(1 - U/c^2)$, and
   the slicing's $c^{-4}$ terms) are taken to be general relativity's in the free-fall slice. They are local, and only
   the TT part from the field's stress is non-local. Writing the model's second-order rule down and checking that is
   still open.

## Step D: what was found, and what is not done

Built as `studies/second_order_phasing.py`. The run is `logs/modelChecks/secondOrderPhasing_2026-12-12_23-59-07/`,
with the output in `notes/review/scratch/second_order_phasing.txt`.

**The orbit's part of the flux.** Without the near zone fed back, the orbit at a given frequency is tighter (the
shift below is negative for every $\nu \le 1/4$), so the flux is smaller and the inspiral makes more orbits. From
Wilson and Mathews' Hamiltonian, and from step C's parts (the momentum fluxes' term less the cross stress's), the
separation's $x^2$ term changes by $3\nu^2/8 - \nu/2$. The quadrupole flux goes as $r^4$, so the flux's $x^2$
coefficient $f_2$ changes by $3\nu^2/2 - 2\nu$: $-0.41$ for equal masses.

**The phasing.** The orbits between two frequencies, TaylorT4 to the second order with the tail term:

| $\nu$ | From $x$ to $x$ | General relativity | Without the near zone | Difference |
| --- | --- | --- | --- | --- |
| 1/4 | 0.005 to 0.02 | 11045.68 | 11047.44 | +1.76 |
| 1/4 | 0.00572 (10 Hz) to 1/6 | 8151.17 | 8153.75 | +2.58 |
| 0.16 | 0.005 to 0.02 | 17227.13 | 17228.87 | +1.74 |
| 0.16 | 0.00572 to 1/6 | 12707.32 | 12709.84 | +2.53 |

Halving the trapezium rule's points changes nothing at the digits shown. About 2.5 orbits is about 5 of the waves'
cycles across a detector's band for a neutron-star binary. Matched filtering needs the phase to well under a cycle, so
the model without the near zone fed back would be ruled out by the observed signals.

**Not done: the model's own flux at the second order.** (Since done, in `notes/second-order-waves.md`, steps W1 to W5. GR's $f_2$ is confirmed there from Blanchet's review, and the model's flux is general relativity's piece by piece.) At this order the mass quadrupole has non-compact parts, the
field's energy and stress at the first order beyond Newton, in which $\hat W_{ij}$ enters. The carried field supplies
them only through a second iteration: solve, form the field's stress from the carried field, and solve again.
`wave_field_pn.py` put in Blanchet and Damour's first-order moments; the second-order ones (Blanchet, Damour and Iyer
1995) would have to be built the same way, with their finite-part regularisation at the bodies and at infinity. That is
the large piece the note foresaw, and it is not attempted here. So the model's own $f_2$ is not computed. GR's,
$-\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2$, is still from memory: the copies of Blanchet's
review that could be read stopped before it. The phasing difference above depends on it only weakly.

**Where the second order leaves the model.** With the carried field's near zone fed back into the bodies' space, the
model's conservative dynamics are general relativity's at the second order. Without it they are Wilson and Mathews',
off by $5\nu/2 + 3\nu^2/4$ in the energy and by about five of the waves' cycles in a neutron-star binary's phasing.
The model's wave source at this order is not yet built.

## The feedback, built

Built as `engine/second_order.py`, checked by `studies/second_order_feedback.py`. The run is
`logs/modelChecks/secondOrderFeedback_2026-12-13_06-45-18/`, with the output in
`notes/review/scratch/second_order_feedback.txt`. Two quick tests are in `tests/test_regression.py` (`SecondOrder`).

**What the engine does.** It finds the TT field's energy from the carried field's source, for any positions and
momenta, not only on circles. By scaling and symmetry about the line of the bodies, the field's pull reduces to the
TT kernel between the bodies and three pure numbers:
- $\alpha$ and $\beta$: the kernel against the cross stress, $T_{ij} = (Gm_1m_2/r^2)(\alpha\,\delta_{ij} + \beta\,n_in_j)$;
- $c_0$: the cross stress against itself, $c_0\,G^2m_1^2m_2^2/r^3$.

They are found by quadrature from the cross stress, the same for every mass ratio. Two bodies then move by Hamilton's
equations with this added to the flow's Hamiltonian at the second order, Wilson and Mathews'.

| Check | Result |
| --- | --- |
| the kernel's terms, $64\pi\,(k_1, k_2, k_3)$ | $(3, 2, 3)$ to $10^{-12}$; by hand, $-\tfrac{\nu^2}{8r}(3p^4 + 2p^2(n\cdot p)^2 + 3(n\cdot p)^4)$ |
| $32\pi\alpha$, $32\pi\beta$, $8\pi c_0$ | $3.0000$, $-9.0000$, $1.0000$ (to $10^{-7}$ on the finer quadrature) |
| flow + field against general relativity's ADM Hamiltonian, coefficient by coefficient | $1.5\times10^{-7}$ (flow alone: 0.56) |
| a circle's $e_2$, $\nu = 1/4$ | flow + field $-2.783791$, GR's Hamiltonian $-2.783790$ (the fit, $6\times10^{-5}$ off the exact $-2.783854$ for both), flow alone $-2.111905$ |
| periastron, $e \approx 0.3$, $\nu = 1/4$, $j^2 = 1600$: the second order's part of $k$, $(k - 3/j^2)\,j^4/3$ | flow + field 7.12706, GR 7.12706 (the same to $10^{-13}$ in $k$), flow alone 6.80144 |

$\beta$ is new. It is the part of the pull that only an eccentric orbit feels, and step C, on circles, did not test
it. It matches the $(n\cdot p)^2/r^2$ term of the literature's difference. With it, the model's orbits are general
relativity's at the second order on ellipses too: the periastron's advance matches general relativity's formula,
$k = (3/j^2)[1 + \tfrac54(7 - 2\nu)/j^2 + \tfrac12(5 - 2\nu)E]$, as $j$ grows (the gap falls by four when $j^2$ rises by
four, as the next order's should), and the flow alone matches Wilson and Mathews', Damour, Jaranowski and Schäfer's
eq. 59. The GR formula was quoted from memory, and these runs confirm it.

**What it rests on.**
- **The flow's own second-order Hamiltonian is Wilson and Mathews'.** That is step C's finding about what space
  without the field's part gives, with the model's local second-order terms taken to be general relativity's. It is
  taken from the literature, not derived from the flow.
- **The field's near zone is its instantaneous part.** The pull is computed from the carried field's source by
  Poisson's equation and the TT projector, which step B showed is the carried field near the bodies. It is not read
  from `wave_field.py`'s time-stepped grid, which carries only the radiating modes.
- **ADM's coordinates and reduced variables.** The model's earlier motion (EIH) is in harmonic coordinates. The
  energy and the periastron's advance do not depend on that.

**Still not built: the waves' own source at the second order.** So the flux, and with it an inspiral's timing at the
second order, are the model's only through the orbit's part (step D).

## Step E: the flow's own rule at the second order (draft)

Model 5.3 takes the flow's own terms at the second order from the literature: Wilson and Mathews' Hamiltonian, as the
terms that space without the field's part gives. This step writes the model's rule at that order down, so that those
terms can be worked out from the flow and not taken.

**What the first order already is.** The model's first-order rules are Einstein's equations, written in the slicing
where clocks falling with space keep the time ($N = 1$), and split by job. `studies/flow_field_equations.py` and
`studies/field_from_bodies.py` show this:

| Rule | What it fixes | Einstein's equation |
| --- | --- | --- |
| clocks moving with space keep the time | the slicing | $N = 1$, a choice of time |
| the ball law, $u^2/2 = \Phi$, and model 2.3's $\chi$ | the flow's divergence | the trace of the evolution equation (Raychaudhuri's) |
| the moving potentials, $4U_j$ | the flow's curl | the momentum constraint |
| space stretched across the flow, at the scale $1 + 2U$ | space | the Hamiltonian constraint |
| each body's own field, boosted and set in the others' clocks and rulers | what happens at each body | the equations' solution near each body |

So **the rule at the second order is the same rule at the next order.** Each of these equations is kept to one more
order in $1/c^2$. The carried field (step 5.2) is the evolution equation's trace-free part. Nothing new is chosen,
which is the same claim the first order made: "the flow fixes everything".

**What the second order needs.** A body moves with its averaged space (model 4.1), so its proper time is
$d\tau^2 = dT^2 - \gamma_{ij}w^iw^j/c^2$, with $\mathbf w = \mathbf v - \mathbf u$. Expanding the square root, the motion
at the second order needs:
- space, $\gamma_{ij}$, to $c^{-4}$;
- the flow, $\mathbf u$, to $c^{-4}$ beyond its Newtonian size. That is one order past model 2.3's $\chi$. Call it the
  flow's second correction, $\chi_4$.

In the harmonic slice, general relativity's near-zone metric to that order is, from memory (check against Blanchet's
review):
$$g_{00} = -1 + \frac{2V}{c^2} - \frac{2V^2}{c^4} + \frac{8}{c^6}\Big(\hat X + V_iV_i + \frac{V^3}{6}\Big), \quad
g_{0i} = -\frac{4V_i}{c^3} - \frac{8\hat R_i}{c^5}, \quad
g_{ij} = \delta_{ij}\Big(1 + \frac{2V}{c^2} + \frac{2V^2}{c^4}\Big) + \frac{4\hat W_{ij}}{c^4}.$$
The free-fall time solves $g^{\mu\nu}\partial_\mu T\,\partial_\nu T = -1/c^2$, Hamilton and Jacobi's equation for
observers falling from rest far away. To find $\chi_4$ it needs $g_{00}$ to $c^{-6}$, $g_{0i}$ to $c^{-5}$ and
$g_{ij}$ to $c^{-4}$. So the second correction depends on $\hat X$ and $\hat R_i$, and on $\hat W_{ij}$ as well,
through $g^{ij}\partial_iT\,\partial_jT$.

**What is new at this order: the sources are not local.** At the first order every cross term between the bodies was
a product of their potentials, such as $U_1U_2$ and $\psi$'s binding part. Those meet the ball law algebraically
(`field_from_bodies.py`, part C). At the second order the cross terms also have sources quadratic in the fields'
gradients:
- the field's stress, $\partial_iU_1\,\partial_jU_2$, in $\hat W_{ij}$;
- $\hat W_{ij}\,\partial_{ij}V$ and the field's energy, in $\hat X$;
- $\partial_iU\,\partial_jU_k$-type terms, in $\hat R_i$.

These need Poisson's equation to be solved, giving functions like Fock's $\ln(r_1 + r_2 + r_{12})$. In the flow's
terms they are the flow's own shear and expansion squared, $K_{ij}K^{ij}$ and $K^2$. Those appear as sources in
Raychaudhuri's equation and in the Hamiltonian constraint at this order. So **the flow alone at the second order is
not a local rule.** Its second correction is built up by solving Poisson's equation with the flow's own stress as
source, just as the carried field is built from the field's stress.

**What this predicts.** The rule is Einstein's equations, split by job, with the trace-free evolution carried
separately as a field. If that is right, then:
- the flow alone (the rule without the carried field) is general relativity with the field's TT part removed;
- by step A item 2, that part does not mix with the slicing before $c^{-6}$;
- so the dynamics are Wilson and Mathews', in whatever slicing.

So working the terms out should give back what model 5.3 assumed. It is a check of the bookkeeping, not a place where
the model can part from general relativity. **The model could part from general relativity at this order only if its
rule were narrower than Einstein's equations.** An example would be a local superposition: each body's own field,
boosted and set in the others' clocks and rulers, plus products of potentials, with no Poisson solves. The first-order
recipe of `field_from_bodies.py` read literally is such a rule. It would miss the non-local parts of $\hat X$ and
$\hat R_i$ and the non-TT part of $\hat W_{ij}$, and would give a definite, computable difference.

**The checks proposed.**
1. **E1, local (sympy, like step A).** One body in a static tide, to first order in the tide. Take general
   relativity's metric to $g_{00} \sim c^{-6}$ in the harmonic slice. Find the free-fall time to its second
   correction, and from it the flow and space. Then check that Raychaudhuri's equation and the constraints, written in
   the flow's terms, hold at that order, and list every source term in them. This shows what the rule asks of
   $\chi_4$, and which of its sources need a Poisson solve. Cost: a day.
2. **E2, two bodies (numerical, on step B's sphere grids).** Solve the rule's equations at the second order for two
   bodies on a circle: Poisson's equation for $\chi_4$ and for space's scale, with the flow's own stress as source.
   Move the bodies by model 4.1's averaged flow, and find the circle's $E(\Omega)$. Without the carried field this
   should give Wilson and Mathews' $e_2 = -2.1120$ for equal masses; with it, general relativity's $-2.7839$. Cost:
   several days, most of it in the Hadamard averaging at this order.
3. **E3, the narrower rule.** Run E2 with the second-order sources truncated to products of potentials, the literal
   first-order recipe. This gives the size of what a local rule misses. It is worth a page only if E2 agrees.

**Not settled.**
- Whether Hadamard's averaging (model 4.1) is still unambiguous at this order. In general relativity it is at the
  second order, and fails first at the third. Check against Blanchet's review.
- Counting $\chi_4$ from the body, as model 2.3 counts $\chi$. Along the line between the bodies the flow lines pass
  near the other body, and the same choice has to be made again.

## Step E1: what was found

Built as `studies/second_order_flow.py`. The run is `logs/modelChecks/secondOrderFlow_2026-12-13_14-19-29/`, with
the output in `notes/review/scratch/second_order_flow.txt`. It uses sympy, exactly, with checks at three points.

**The setting** is step A's: a body of mass $m$ in a static tide $U_2 = T(2z^2 - x^2 - y^2)$, to first order in $T$.
- $\hat W_{ij}$ and $\hat X$ are found from their Poisson equations by matching coefficients. $\hat W$'s own part is
  $(m^2/4r^2)(n_in_j - \delta_{ij})$, and $\hat X$'s own part is $m^3/12r^3$.
- $\hat X$'s part in $m^2T$ is $-U_1^2U_2/4$. It is taken with the tide's angular shape only. A constant $m^2T$ is a
  uniform change in the clocks' rate, which the far bodies fix, and is left out.

**The metric is vacuum.** With general relativity's metric to second order, as quoted in step E, $R_{00}$ to
$c^{-6}$ and $R_{ij}$ to $c^{-4}$ are exactly zero. That checks the metric, which was quoted from memory, at least
for bodies at rest. Leaving parts out shows what each of Einstein's equations asks for:

| Metric | $R_{00}$ (the ball law) | $R_{ij}$ (space) |
| --- | --- | --- |
| general relativity's | 0 | 0 |
| without $\hat X$ | 0.147 | 0 |
| without $\hat W$ | 0.147 | 1.68 |
| without either | 0 | 1.68 |

- **Space needs the field's stress.** Without $\hat W$, space's equations fail. Their TT part is the carried field;
  the rest belongs to the constraints and the choice of coordinates.
- **The ball law then needs $\hat X$, and only because of $\hat W$.** With neither, the ball law holds. With $\hat W$
  in space, it holds only with $\hat X$, whose source is $\hat W_{ij}\partial_i\partial_jV$. So the clocks' $c^{-6}$
  cross term, $8(\hat X + V^3/6) = 2U_1^2U_2$, is fixed by the ball law, given space.

**The free-fall time and the flow's second correction.** These come from Hamilton and Jacobi's equation, worked along
the body's radial rays and counted from the body. With $\mathrm{ANG} = (2z^2 - x^2 - y^2)/r^2$, the tide's part of
$S$ is $G(r)\,\mathrm{ANG}$:

| Order | One body, $S'$ | The tide, $G$ |
| --- | --- | --- |
| $c^{-1}$ | $\sqrt{2m/r}$ | $\sqrt2\,r^{7/2}/7\sqrt m$ |
| $c^{-3}$ | $\tfrac32\sqrt2\,m^{3/2}/r^{3/2}$ | $\tfrac{9}{10}\sqrt2\,m^{1/2}r^{5/2}$ |
| $c^{-5}$ | $\tfrac{11}{8}\sqrt2\,m^{5/2}/r^{5/2}$ | $\tfrac{13}{8}\sqrt2\,m^{3/2}r^{3/2}$ |

The one body's column is Part 1's exact flow in harmonic coordinates, as it should be.

The tide's part of the second correction, $G_5'$, splits by where its source comes from:

| Source of $G_5' = \tfrac{39}{16}\sqrt2\,m^{3/2}r^{1/2}$ | Share |
| --- | --- |
| local: $V$, $V^2$, $V^3$ and the flow's lower orders | $\tfrac{145}{48}$ |
| the clocks' $c^{-6}$ part, $\hat X$ | $-\tfrac{7}{12}$ (a quarter of the whole) |
| $\hat W$ directly, through $g^{ij}$ | 0 (here $n\cdot\hat W\cdot n = 0$) |

**What this answers.**
1. **The flow's second correction depends on the field's stress, through the clocks.** A rule that builds the flow
   from products of potentials alone gives $\tfrac{145}{48}$ instead of $\tfrac{117}{48}$. That is not general
   relativity. The model's own ball law gives the right answer, but only once space has the field's stress in it.
2. **So the flow and the field are not separate at this order.** The carried field feeds space, and space feeds the
   flow through the ball law. Model 5.3, which adds the field's energy to the Hamiltonian, includes this. A model
   that fed the field into space but kept the first-order flow would not.
3. **In this setting "local" and "non-local" cannot be told apart.** Every term near one body in a tide is a power of
   $r$, so $\hat X$'s part, $-U_1^2U_2/4$, looks like a product. The coefficient, though, comes from Poisson's
   equation, and a rule of products would have to be told it. For two bodies the difference is real: Fock's
   $\ln(r_1 + r_2 + r_{12})$ functions appear. That is for E2.

**Still open for E2.** Which part of $\hat W$, its TT part or the rest, the clocks' $\hat X$ needs. The rest of
$\hat W$ comes from the constraints, so this decides whether the flow alone, without the carried field, already
gets part of $\hat X$. Splitting the tidal $\hat W$ into its TT part needs the global field, not a tidal expansion, so
it is done in E2 on the two-body grids.

## Step E2: what was found, and what was not done

**The plan was cut down.** The plan above was to solve the rule's equations for two bodies on a circle, average the
flow at each body, and find $E(\Omega)$ directly. That is several days of work, most of it the averaging at this
order. It was replaced by an argument with two numerical checks. The argument shows that the rule without the
carried field is Wilson and Mathews' truncation, whose energy step C has already found. The direct solve on a circle
is not done.

**The argument.** The rule is Einstein's equations in the slicing $N = 1$, split by job (step E). Take the carried
field away and see what each part still supplies at $c^{-4}$:
1. **The Hamiltonian constraint** fixes space's scale. Its linear part, $\partial_i\partial_jh_{ij} - \nabla^2h_{kk}$,
   is zero for a TT term. So it neither sees nor supplies the TT part.
2. **The momentum constraint** fixes the flow's curl. Its linear part, $\partial_j(K_{ij} - \delta_{ij}K)$, is zero
   for a TT term too. The same holds.
3. **The rest of $\hat W$, $\hat W - \hat W^{\rm TT}$,** is $(1 - \Pi)$ of its source. Every such term has the form
   $\partial_i\xi_j + \partial_j\xi_i + f\delta_{ij}$, a change of coordinates and of scale. So the constraints and the
   choice of coordinates supply it. This is an identity in Fourier space.
4. **The ball law** fixes the flow's divergence and, through it, the clocks (step E1). It is linear in space's
   $c^{-4}$ part. So without the carried field it gives $\hat X - \hat X^{\rm TT}$, where
   $\nabla^2\hat X^{\rm TT} = \hat W^{\rm TT}_{ij}\partial_i\partial_jV$.

So the rule without the carried field is general relativity less $\hat W^{\rm TT}$ and less what it makes in the
clocks and the flow. That is what step C's $H_{\rm TT}$ takes away: ADM's lapse also loses its $h^{\rm TT}$ term in
Wilson and Mathews' truncation. And step A item 2 showed that $\hat W$ does not depend on the slicing at $c^{-4}$. So
the rule without the carried field is Wilson and Mathews' truncation, in another slicing, and its circle energy is
$e_2 = -2.1120$ for equal masses. With the carried field, it is general relativity.

**The numerical checks.** Built as `studies/second_order_split.py`, with the point field added to
`engine/second_order.py` (`crossField`). The run is `logs/modelChecks/secondOrderSplit_2026-12-13_15-00-32/`, with
the output in `notes/review/scratch/second_order_split.txt`. Two bodies are a unit apart, with masses 1 and 1, and 1
and 1/4.
- **$\hat W$'s cross part, found point by point by quadrature over the cross stress, matches Fock's closed form** to
  $10^{-5}$ to $10^{-4}$. Its TT part, from the same quadrature with the TT kernel, is traceless to $10^{-15}$. It is
  transverse to the quadrature's accuracy: its divergence is $10^{-4}$, where the whole field's is 0.27. The coarser
  quadrature gives the same to 4 figures. So the carried field's near zone can now be had point by point, not only in
  integrals.
- **The TT part is a large share of the clocks' source**, $\hat W_{ij}\partial_i\partial_jV$. At the midpoint it is
  exactly $3/8$, for both mass ratios. At the other points it runs from about a half to 1.2: there the rest of
  $\hat W$ pulls the other way. A share at a point depends on the
  coordinates, but it shows that the flow's second correction does depend on the carried field. Feeding the field
  into space alone, and keeping the first-order flow, would not be enough. Model 5.3, which adds the field's energy
  to the Hamiltonian, includes this.

**What rests on what.**
- **Shown:** the Hamiltonian and momentum constraints do not see the TT part; the rest of $\hat W$ is coordinates and
  scale; $\hat W$ does not depend on the slicing (step A); and $H_{\rm TT}$ is ADM's less Wilson and Mathews', term by
  term (model 5.3).
- **Argued, not computed:** that the two truncations, ADM's with $h^{\rm TT} = 0$ and the model's rule without the
  carried field, are the same theory at this order. The direct check is the plan's circle solve, which is not done.

## Step E3: a rule of products

The narrower rule is the first-order recipe read literally: each body's field, set in the others' clocks and
rulers, plus products of potentials, with no Poisson solves. Step E1 gives its size in the flow: for a body in a tide,
the tidal part of the flow's second correction is $\tfrac{145}{48}$ instead of $\tfrac{117}{48}$, 24% too large. A
gauge-invariant size, such as a circle's energy, cannot be found. Without $\hat W$'s scale part, the rule breaks the
Hamiltonian constraint ($R_{ij}$ fails in step E1). So it is not a consistent truncation and has no Hamiltonian of its
own. So the narrow rule is not a candidate model. It shows only that the flow at the second order needs Poisson's
equation, which the rule from Einstein's equations has.

## Where step E leaves the model

- **The flow's own rule at the second order is written down:** Einstein's equations in the free-fall slicing, split by
  job, as at the first order.
- **Without the carried field it is Wilson and Mathews' truncation,** by the argument in E2, not by a direct solve.
  With the field it is general relativity at this order, which is model 5.3.
- **The flow's second correction is not local.** It needs Poisson's equation, and it needs the carried field through
  the clocks.
- **Not done:**
  - the direct solve for two bodies on a circle, planned in `notes/second-order-flow-design.md`;
  - the averaging (Hadamard's) at this order, which is taken from general relativity's practice;
  - the waves' own source at this order.

# The flow at the second order, for two bodies: a design note

December 2026. A working note, not a website page. It follows step E of `notes/second-order-design.md`, which wrote
down the flow's rule at the second order beyond Newton and checked it for one body in a tide. That step left the
two-body case argued and not solved. This note plans the solve and records each step's results. Steps F2, F1 and F4a are done.

## What is open

Step E's findings, in short:
- **The rule.** At the second order the flow's rule is the same as at the first: Einstein's equations in the slicing
  where clocks falling with space keep the time ($N = 1$), split by job. The ball law fixes the flow's divergence, the
  momentum constraint fixes its curl, and the Hamiltonian constraint fixes space's scale. The trace-free part of the
  evolution is the carried field (model 5.2).
- **One body in a tide (E1).** General relativity's metric meets the rule at this order. The flow's second correction
  needs the field's stress, through the clocks: a quarter of its tidal part comes that way.
- **Two bodies (E2).** Without the carried field, the rule is argued to be Wilson and Mathews' truncation, whose circle
  has $e_2 = -2.112$ for equal masses. With the field it is general relativity, $-2.784$. The argument has two
  numerical checks, but there is no direct solve.

Model 5.3 takes the flow's own second-order Hamiltonian from the literature as Wilson and Mathews'. Part 5's "What is
left" and the Conclusion's "What Is Still Open" both list the missing two-body solve.

**What the solve would settle.** Two things are argued and not computed:
1. **The truncation.** The model's rule without the carried field and ADM's Hamiltonian with $h^{\rm TT} = 0$ are the
   same theory at this order.
2. **The averaging.** Model 4.1's rule, that a body moves with the space round it averaged over a small sphere, still
   gives Hadamard's finite part at this order, and so general relativity's motion.

Neither is a place where the model can disagree with general relativity once the carried field is in. Both are places
where the model's own statement of itself could be wrong. As at the first order, the solve checks the bookkeeping.

## What to compare: each body's clock on the circle

A circle's energy at a given frequency, $E(\Omega)$, is what the page quotes. But energy needs a Hamiltonian, and the
point of the solve is not to assume one. The bodies' motion alone gives $\Omega$ as a function of the separation, and
the separation depends on the coordinates.

The quantity to use is **each body's redshift**: its proper time per unit of the time in which the configuration
turns rigidly, $z_a = d\tau_a/dt$, read on the circle. It is invariant, and general relativity's values are known
(Detweiler's redshift; Blanchet, Detweiler, Le Tiec and Whiting, 2010, to be read, not quoted from memory). It is also
what the model reads most directly. A body moves with its averaged space, so
$$z_a = \sqrt{1 - \gamma_{ij}w^iw^j/c^2},\qquad \mathbf w = \mathbf v_a - \bar{\mathbf u}(\mathbf z_a),$$
with $\bar{\mathbf u}$ the flow averaged at the body. The model's time $T$ and the rotating time $t$ tick together
along the body, since the free-fall time's offset is constant along the body's path (`studies/binary_model_time.py`
uses the same fact at the first order). So $z_a$ is read straight from the model's flow and space at each body, to
$c^{-4}$. That is exactly the flow's second correction, $\chi_4$, which step E1 found needs the carried field.

**From the clocks to the energy.** The first law of binary mechanics (Le Tiec, Blanchet and Whiting, 2012) gives
$z_a = \partial(E - \Omega J)/\partial m_a$ at fixed $\Omega$, and from $z_1$ and $z_2$ it rebuilds $E(\Omega)$.
It holds for point-particle Hamiltonians, so it gives the targets two ways:
- **General relativity.** ADM's Hamiltonian through the first law, and the harmonic metric's own $z_a$ with Hadamard's
  finite part. These must agree with each other and with the 2010 paper.
- **Wilson and Mathews.** Their Hamiltonian (Damour, Jaranowski and Schäfer, 2000) through the first law. This is the
  value the model without the field should give.

If the model's $z_a$ without the field matches Wilson and Mathews' first-law value, the truncation is confirmed and
$e_2 = -2.112$ follows. If it does not, either the truncations differ or the first law does not carry over to the
truncation, and the solve has found something worth a section.

## The plan

### F1: the rule's equations at the second order, in the model's variables (sympy)

Write the metric in the model's form, $ds^2 = -c^2dT^2 + \gamma_{ij}(dx^i - u^idT)(dx^j - u^jdT)$. The spatial
coordinates still need a choice at this order.

**Correction (step F1).** The proposal below cannot work, and F1 uses another gauge. Step A of
`notes/second-order-design.md` had already found that the model's first-order space, $(1 + 2U)\delta_{ij} - u_iu_j$, is
not conformally flat where there is a tide. The free-fall slicing puts a part into space at the first order that no
change of coordinates removes. So in the model's slicing space cannot be "conformally flat plus the carried field",
since that would leave no room for the stretch across the flow. F1 keeps the harmonic spatial coordinates and changes
only the time, so the model's space is general relativity's harmonic space seen on the free-fall slices. The
original proposal follows, for the record.

The proposal was **space conformally flat, plus the carried field**:
$\gamma_{ij} = \psi^4\delta_{ij} + h^{\rm TT}_{ij}$. There are three reasons:
- Without the field this is literally "space a rescaled flat space", which is how Part 5 describes Wilson and
  Mathews' approximation.
- E2 showed that the rest of $\hat W$, the part that is not TT, is a change of coordinates and scale. In this gauge it
  goes into $\psi$ and the coordinates, and what is left is the carried field alone.
- The first-order rule, "space stretched across the flow", is a statement about this same metric in other spatial
  coordinates, and F1 should show the change of coordinates that connects them.

With helical symmetry, $\partial_T = -\Omega\,\partial_\varphi$ on every field, so the equations become stationary
ones in the rotating frame. F1 expands them in $1/c^2$ and lists, order by order:
- the equation for each unknown: $\psi$ from the Hamiltonian constraint, the flow's curl from the momentum
  constraint, and its divergence from the ball law;
- each source, marked as a product of potentials or as needing a Poisson solve;
- the redshift formula above, to $c^{-4}$, in these variables.

The check is E1's setting, one body in a tide, where the answer is known. Cost: about a day.

### F2: the targets (sympy, and reading)

- General relativity's $z_a(x)$ to the second order, read from Blanchet, Detweiler, Le Tiec and Whiting (2010). The
  test-mass limit, $z = \sqrt{1 - 3x}$, is a check.
- The same from the harmonic metric of Blanchet's review, eq. 161, with Hadamard's finite part at each body, using
  step W3's tools.
- The first law applied to ADM's Hamiltonian, and to Wilson and Mathews', giving $z_a(x)$ and $E(x)$ for both.
- Whether Hadamard's regularization is free of ambiguity at this order, read from Blanchet's review. It is expected
  to be: the ambiguities start at the third order.

Cost: about a day. F2 should go first, since it fixes what the later steps aim at.

### F3: the fields for two bodies on a circle (numerical)

The free-fall slicing has seams between the bodies, where the flows from the two bodies meet and the flow's direction
jumps (the Seams interlude). So the rule's equations are not solved globally in $T$. Instead, as Part 4 did at the
first order, the fields are solved as potentials in a smooth time, and the model's time and flow are formed near each
body by Hamilton and Jacobi's equation. At the first order the other body's tide entered the free-fall time only at
$r^{7/2}$ and could not reach the finite part (`studies/binary_model_time.py`). At the second order E1's table gives
the tide's part as $r^{3/2}$ at $c^{-5}$, which still vanishes at the body. F1 has to confirm that nothing from the
seam reaches the finite part at this order.

The fields are built on W6's machinery: smeared bodies, rings about the centre of mass, and Poisson's equation solved
mode by mode (`studies/second_order_wave_grid.py`). In order:
1. Newton's potential and the first-order fields, as W6 has them.
2. The carried field near the bodies, its TT part: `engine/second_order.py`'s `crossField` point by point, or W6's
   grid.
3. Space's scale at $c^{-4}$, from the Hamiltonian constraint, with and without the carried field.
4. The flow's curl and divergence at $c^{-4}$, from the momentum constraint and the ball law. The clocks' part that
   the TT field makes, $\hat X^{\rm TT}$ with $\nabla^2\hat X^{\rm TT} = \hat W^{\rm TT}_{ij}\partial_i\partial_jV$, has
   no closed form and needs its own Poisson solve.

Every equation's residual is checked on the grid. Cost: several days.

### F4: the bodies, and the circle

**A quicker first test (added after F1).** F1 found that, at each body, the flow alone's clock differs from general
relativity's by $2\hat W^{\rm TT}_{ij}v^iv^j + 4\hat X^{\rm TT}$, read at the body with its own singular parts dropped.
So the truncation can be tested before the whole of F4 is built:
- **F4a.** Compute those two values at body 1 on a circle, on W6's grid with smeared bodies taken to zero width. Then
  compare the result with F2's difference, $\tfrac18X_1(1 - X_1)^2(20 - X_1 - 18X_1^2 + 9X_1^3)\,x^3$, which is
  $0.2520\,x^3$ for equal masses.

If F4a agrees, the truncation is Wilson and Mathews' at this order, by a direct computation and not by argument. The
rest of F4 then checks that the model's own averaging reads the clocks correctly.

Each body's flow and space are averaged at the body. The averaging uses W6's method: smeared bodies taken to zero
width through several widths, with the poles in $1/w$ taken away using their exact coefficients. W6 showed that this
gives Hadamard's finite part for the waves' source at this order. Here it is tested on the motion. Then:
- **The circle's condition.** The bodies' averaged accelerations give $\Omega$ at each separation.
- **Each body's clock.** $z_1$ and $z_2$ come from the averaged flow and space at each body.
- **The comparison.** $z_a(x)$ is compared with F2's targets at two mass ratios (equal masses, and 1.4 and 0.35), with
  the carried field and without it. $E(x)$ is then rebuilt by the first law, and its $e_2$ compared with $-2.784$ and
  $-2.112$.

Cost: several days. Most of the risk is here, in the averaging and in reading $\chi_4$ at the body.

### F5, optional: the narrower rule

This is step E3 made concrete. Run F3 and F4 with the second-order sources cut to products of potentials, and see
whether the clocks give any consistent $z_a$ at all. Step E3 expects not, since that rule breaks the Hamiltonian
constraint. It is worth doing only if F4 agrees.

## What would count

- **With the carried field:** the coefficient of $x^3$ in each $z_a$ matches general relativity's to $10^{-4}$ or
  better, at both mass ratios. The rebuilt $e_2$ is $-2.784$ for equal masses.
- **Without it:** the same coefficients match Wilson and Mathews' first-law values, and $e_2$ is $-2.112$.
- **Convergence:** each figure is stable under a finer grid, a smaller smallest width, and a larger reach for the
  Poisson solves. The step and the method are recorded in each run's summary.
- **The averaging:** the smeared bodies' values taken to zero width agree with Hadamard's finite part computed in
  closed form in F2.

## Step F2: what was found

Built as `studies/second_order_redshift.py`. The run is `logs/modelChecks/secondOrderRedshift_2026-12-14_14-14-12/`,
with the output in `notes/review/scratch/second_order_redshift.txt`. It uses sympy, exactly, and takes a few seconds.

**Three ways to the same target.** Each body's redshift on a circle, through $x^3$, was found three ways:
- **From the Hamiltonian:** $z_1 = \partial H/\partial m_1$ at fixed canonical variables, on the circle. It uses the
  Hamiltonians that `engine/second_order.py` already holds: ADM's for general relativity, and Wilson and Mathews'
  for the flow alone.
- **From the energy, by the first law:** $\delta M - \Omega\,\delta J = z_1\delta m_1 + z_2\delta m_2$. With
  $\mathcal M = M - \Omega J$, the relations $\partial\mathcal M/\partial\Omega = -J$ and
  $E = \mathcal M - \tfrac{2x}{3}\partial\mathcal M/\partial x$ fix $\mathcal M(x)$ from the circle's energy alone.
  Then $z_1 = \partial\mathcal M/\partial m_1$ at fixed $\Omega$.
- **From the literature:** general relativity's $u^t_1$ for any mass ratio, Blanchet, Detweiler, Le Tiec and Whiting
  (2010), eq. 63, read from the paper's text. They found it from the harmonic metric at the body with the
  singularities regularized. Their $\Delta = (m_2 - m_1)/m$.

With $X_1 = m_1/M$ the first body's share of the mass:

| | $x$ | $x^2$ | $x^3$ |
| --- | --- | --- | --- |
| both | $-\tfrac12(1 - X_1)(3 - X_1)$ | $-\tfrac{1}{24}(1 - X_1)(27 + 15X_1 - 11X_1^2 + 5X_1^3)$ | |
| general relativity | | | $\tfrac{1}{16}(1 - X_1)(-27 + 11X_1 - 58X_1^2 + 22X_1^3 - 3X_1^4 + X_1^5)$ |
| the flow alone | | | $-\tfrac{1}{16}(1 - X_1)(27 - 51X_1 + 100X_1^2 + 12X_1^3 - 51X_1^4 + 17X_1^5)$ |

- **General relativity: all three agree exactly**, for any mass ratio. So the metric's redshift at the body, with the
  singularities regularized, is $\partial H/\partial m_1$. That is the equality step F4 relies on.
- **The flow alone: the Hamiltonian and the first law agree exactly.**
- **Both energies are Part 5's:** $e_2 = -\tfrac{27}{8} + \tfrac{19}{8}\nu - \tfrac{1}{24}\nu^2$ and
  $-\tfrac{27}{8} + \tfrac{39}{8}\nu + \tfrac{17}{24}\nu^2$, with a difference of 0.
- **A light body** gives $\sqrt{1 - 3x}$ in both, to this order.

**The difference the solve has to see.** The flow alone differs from general relativity first at $x^3$, by
$$z_1^{\rm WM} - z_1^{\rm GR} = \tfrac18X_1(1 - X_1)^2(20 - X_1 - 18X_1^2 + 9X_1^3)\,x^3.$$

| | $x^3$ coefficient, general relativity | the flow alone | difference |
| --- | --- | --- | --- |
| equal masses | $-1069/1024 = -1.0439$ | $-811/1024 = -0.7920$ | $+0.2520$ |
| 1.4 and 0.35, the lighter | $-1.3474$ | $-1.0410$ | $+0.3064$ |
| 1.4 and 0.35, the heavier | $-0.5620$ | $-0.5128$ | $+0.0492$ |

The difference is about a quarter of the coefficient for the lighter or equal bodies, and a tenth for the heavier.
To tell the two apart at the 1% level, step F4 needs each body's clock at $x^3$ to a few parts in 1,000 of that
coefficient. The aim of $10^{-4}$ in "What would count" leaves a wide margin.

**The metric's own redshift is taken from the paper.** The plan was to work out general relativity's metric at the
body in-house too, with step W3's tools. It is not done here. The paper's eq. 63 is that calculation, and it agrees
exactly with the other two routes. The same machinery, in the model's own terms, is step F4's work.

**The first law and the truncation.** The first law holds for both Hamiltonians, as an identity on the circle. What
it does not show is that the truncated metric's own redshift is $\partial H/\partial m_1$ for the flow alone. There is
an argument that it is:
- Wilson and Mathews' Hamiltonian comes from an action: Einstein's with $h^{\rm TT} = 0$ imposed, and the remaining
  fields solved.
- For any such action, the derivative with respect to a body's mass, at fixed paths, is that body's
  $-c^2\,d\tau/dt$. The fields' own variation vanishes because they are solved.
- And $\partial H/\partial m$ at fixed momenta is $-\partial L/\partial m$ at fixed velocities.

The argument needs the regularization to commute with these steps, as it does for general relativity at this order.
Step F4 tests it.

**Hadamard's regularization at this order.** Blanchet's review (Sec. 1.2.1) puts the first ambiguity in the equations
of motion at the third order, where Hadamard's method is incomplete and dimensional regularization is needed. It says
nothing explicit about the second order, and its Sec. 3.1.1 was not read in full. At the second order the regularized
redshift above agrees exactly with the Hamiltonians, so no ambiguity shows there. And step W6 found that smeared
bodies taken to zero width give Hadamard's finite part for the waves' source at this order.

**What F2 leaves for the later steps.**
- **F1** should give the redshift in the model's variables, $z_a = \sqrt{1 - \gamma_{ij}w^iw^j/c^2}$, to $c^{-4}$.
- **F4's target** is the table above. With the carried field, the general-relativity column; without it, the
  flow-alone column.

## Step F1: what was found

Built as `studies/second_order_flow_rule.py`. The run is `logs/modelChecks/secondOrderFlowRule_2026-12-14_14-53-52/`,
with the output in `notes/review/scratch/second_order_flow_rule.txt`. It uses sympy, exactly, and takes about a
minute and a half.

**The gauge.** As the correction above says, conformally flat space plus the carried field is not available in the
model's slicing. F1 changes only the time: $T = t + S(\mathbf x, t)/c$, with the spatial coordinates kept. The model's
space is then general relativity's harmonic space seen on the free-fall slices. This is the first order's "space
stretched across the flow", carried one order further. The study works at a point, with the harmonic potentials $V$,
$V_i$, $\hat W_{ij}$, $\hat R_i$, $\hat X$ and the gradients of $S$ as symbols, counted in powers of $1/c$. All of
it is algebra; no derivatives of the potentials are needed.

**The free-fall time.** Lapse 1 is the statement that $T$ is the free-fall time:
$g^{\mu\nu}\partial_\mu(cT)\,\partial_\nu(cT) = -1$. With $\partial_iS = a_i/c + b_i/c^3 + c_i/c^5$ and
$\partial_{ct}S = p/c^2 + q/c^4 + r/c^6$, order by order:
- $c^{-2}$: $\tfrac12|\mathbf a|^2 - p = V$. This is Bernoulli's equation, the model's ball law $u^2/2 = \Phi$.
- $c^{-4}$: fixes $\mathbf a\cdot\mathbf b$ from $V$, $V_i$ and the lower orders.
- $c^{-6}$: fixes $\mathbf a\cdot\mathbf c$, and holds $V$, $V_i$, $\hat W_{ij}$, $\hat R_i$ and $\hat X$. Each enters
  once: $-4\hat W_{ij}a_ia_j$ and $-8\hat X$.

The study checks that this equation is exactly what makes the transformed metric's lapse 1.

**The flow and space.** With the rates $p$, $q$ and $r$ eliminated by the free-fall equation:
$$\frac{u_i}{c} = -\frac{a_i}{c} + \frac{2Va_i + 4V_i - b_i}{c^3}
 + \frac{8\hat R_i - 2V^2a_i - 4VV_i + 2Vb_i + 2V_i|\mathbf a|^2 + 4\hat W_{ij}a_j - c_i}{c^5}$$
$$\gamma_{ij} = \delta_{ij} + \frac{2V\delta_{ij} - a_ia_j}{c^2} + \frac{4\hat W_{ij} + \dots}{c^4}$$
The $c^{-4}$ part of $\gamma$ holds $V$, $V_i$ and $\hat W$, and $\hat W$ enters additively as $4\hat W_{ij}$, as step A
found. The flow at $c^{-5}$ holds $\hat W$ directly and through $\mathbf c$, and it holds $\hat X$ through
$\mathbf c$.

**The clock.** For a body moving at $\mathbf v$, the model's clock is $(d\tau/dT)^2 = 1 - \gamma_{ij}w^iw^j/c^2$, with
$\mathbf w = \mathbf v - \mathbf u$. It equals general relativity's $(d\tau/dt)^2(dt/dT)^2$ exactly, once the free-fall
equation holds; the study finds the difference is 0. The rate $dT/dt = 1 + \partial_{ct}S + \mathbf v\cdot\nabla S/c$
along a path is 1 along each body on a circle, because the configuration turns rigidly and $S$ is fixed in the
turning frame. So the model's redshift at a body is $\sqrt{1 - \gamma_{ij}w^iw^j/c^2}$ read there, and to reach $x^3$
it needs $\gamma$ to $c^{-4}$ and $\mathbf u$ to $c^{-5}$.

**The flow alone's clock.** In the model's variables, the flow alone replaces $\hat W$ with $\hat W - \hat W^{\rm TT}$
and $\hat X$ with $\hat X - \hat X^{\rm TT}$ (step E2), with the free-fall equation kept. The study finds that the
change in $(d\tau/dT)^2$ is exactly $4\hat W^{\rm TT}_{ij}v^iv^j + 8\hat X^{\rm TT} - 2\mathbf v\cdot\delta\mathbf c$:
- **The inflow drops out.** Every term in $\mathbf a$, the singular inflow near each body, cancels between space, the
  flow and the free-fall equation.
- **The last term goes on a circle.** $\mathbf v\cdot\delta\mathbf c$ is the change in the rate $dT/dt$, less the
  change in $\partial_{ct}S$. Along a body on a circle the rate is 1 with or without the field, so it cancels there.

So, at each body,
$$z^{\rm alone} - z^{\rm GR} = 2\hat W^{\rm TT}_{ij}v^iv^j + 4\hat X^{\rm TT},$$
the same as in harmonic time, where $g_{ij}$ loses $4\hat W^{\rm TT}/c^4$ and $g_{00}$ loses $8\hat X^{\rm TT}/c^6$.
This is what F4a computes.

**The model's averaging and the clock.** This part is argued, not computed. The model reads each body's clock as the
finite part at the body of $\sqrt{1 - \gamma w w}$, and general relativity reads it as the finite part of
$\sqrt{-g_{\mu\nu}v^\mu v^\nu}$. The two expressions are equal at every point, divided by the rate $dT/dt$. A finite
part of a quotient need not be the quotient of the finite parts, so the rate's form near the body matters:
- **Near a body,** the free-fall offset is $S = \mathbf V_b\cdot\boldsymbol\xi + S_E(|\boldsymbol\xi|)$ plus the other
  body's tide, which enters as $r^{7/2}$ at $c^{-1}$ (`studies/binary_model_time.py`) and as $r^{3/2}$ at $c^{-5}$
  (E1).
- **Its singular part moves with the body.** So the rate is $1 + \mathbf a_b\cdot\boldsymbol\xi/c^2 + O(r^{1/2})$ near
  the body.
- **What that leaves.** The odd term averages to zero against the clock's even singular terms. A product that is even
  and finite needs $(\mathbf a_b\cdot\boldsymbol\xi)^2$ against $m^2/r^2$, which is of order $c^{-8}$, beyond this
  step.
- **The Newtonian check.** The finite part of $|\mathbf u_{\rm self}|^2 = 2m/r + 2E$ at the body is $2E$, with
  $E = U_{\rm other} + V_b^2/2$. That gives $z = 1 - U_{\rm other} - v^2/2$, general relativity's Newtonian clock.

**The seams** do not reach the finite part at this order. The other body's influence on $S$ near a body vanishes
there, as $r^{3/2}$ or faster, so the seam between the two bodies' flows is felt only at a distance.

**What the rule's equations are, at this order.** In this gauge the model's rule is:
- the free-fall equation above, which is the ball law at the first order and holds $\hat X$ at the second;
- the harmonic potentials' Poisson equations;
- the time change itself.

The jobs "the Hamiltonian constraint fixes space's scale" and "the momentum constraint fixes the flow's curl" are
held inside the potentials. $V$ and $V_i$ have compact sources and closed forms. $\hat W$, $\hat R_i$ and $\hat X$
have sources outside the bodies and need Poisson solves. Of these, only $\hat W^{\rm TT}$ and the $\hat X^{\rm TT}$
that it makes separate the flow alone from general relativity.

**What F1 changes in the plan.**
- **The gauge.** Conformally flat space plus the carried field is dropped. Harmonic space on the free-fall slices
  replaces it.
- **F3 is smaller.** The flow alone's difference needs only $\hat W^{\rm TT}$ and $\hat X^{\rm TT}$ at each body, not
  every field on the grid.
- **F4a comes first,** before the full motion.
- **Not checked numerically:** the argument about the finite part of the quotient. F4, which reads the clocks from the
  model's own smeared fields, checks it.

## Step F4a: what was found

Built as `studies/second_order_clock_field.py`. The run is `logs/modelChecks/secondOrderClockField_2026-12-14_15-44-52/`, with the output in
`notes/review/scratch/second_order_clock_field.txt`. It takes about half a minute.

**A shortcut.** Reading one body's clock directly needs $\hat X^{\rm TT}$ at that body, which is an integral of its own.
The sum of the clocks weighted by mass does not need it. With $V = \sum_a Gm_a/|\mathbf x - \mathbf y_a|$, integrating
by parts twice gives
$$\sum_a m_a\hat X^{\rm TT}(\mathbf y_a) = \frac{1}{4\pi G}\int\hat W^{\rm TT}_{ij}\,\partial_iV\,\partial_jV\,d^3x
 = 4\pi G\,Q(S, C_\times),\qquad \sum_a m_a\hat W^{\rm TT}_{ij}(\mathbf y_a)v_a^iv_a^j = 4\pi G\,Q(S, A).$$
- **The first identity.** $\hat W^{\rm TT}$ is transverse, so one term goes. Each body's own field stress has no TT
  part, so only the cross stress is left.
- **What the sum needs.** It is built from model 5.3's own pieces: the kernel, $\alpha$ and $c_0$.
- **A shift of the centre of mass** cancels in the sum, since $\sum_am_a\mathbf v_a = 0$.

**What the study compares.** At a fixed orbital frequency, two things move the clocks' sum:
- **At a fixed configuration,** the field changes the sum by $-8\pi G\,Q(S,A) - 16\pi G\,Q(S,C_\times)$.
- **The orbit moves** under the field's force, which changes the sum by $\mu\Omega^2r\,\delta r$.

| Mass share $X_1$ | At a fixed configuration | Orbit moved | Direct sum | First law (F2) |
| --- | --- | --- | --- | --- |
| 0.5 | −1.10938 | +0.10156 | −1.00781 | −1.00781 |
| 0.2 or 0.8 | −0.69920 | +0.07040 | −0.62880 | −0.62880 |
| 0.05 | −0.20357 | +0.02290 | −0.18066 | −0.18066 |

Each figure is $\sum_am_a(z_a^{\rm GR} - z_a^{\rm alone})/(\mu x^3)$. For equal masses the first law's figure is
$-129/128$.
- **With quadrature:** the two agree to $4\times10^{-7}$ at the coarser resolution and $7\times10^{-8}$ at the finer one.
- **With the exact $\alpha$ and $c_0$:** they agree to $4\times10^{-9}$, which is the finite difference's error.

**What this does and does not show.**
- **Why the sum agrees.** Written out, the direct sum is exactly $3H_{\rm TT}$ on the circle, whatever $\alpha$ and
  $c_0$ are. That is the first law's statement $\sum_am_az_a = \mathcal M - 2\Omega J$, applied to the field's part,
  so its agreement with F2 needs no further numerical luck.
- **What it does confirm.** F1's clock formula, with $\hat W^{\rm TT}$ normalised from the field equation and not from
  the Hamiltonian, gives the same clocks as the first law applied to $H_{\rm TT}$. The difference E2 attributes to
  $\hat W^{\rm TT}$ and $\hat X^{\rm TT}$ is therefore all of Wilson and Mathews' difference, for the sum.
- **Each body's own clock** is shown in the next section.
- **The model's own averaging** is shown in "F4a with smeared bodies" below.

### F4a for each body

Built as `studies/second_order_clock_bodies.py`. The run is `logs/modelChecks/secondOrderClockBodies_2026-12-14_16-12-52/`, with the output in
`notes/review/scratch/second_order_clock_bodies.txt`. It uses sympy, exactly, and takes a few seconds.

**Each body's $\hat X^{\rm TT}$, without a nested integral.** At body 1,
$\hat X^{\rm TT}(\mathbf y_1) = -\tfrac{1}{4\pi}\int\hat W^{\rm TT}_{ij}\,\partial_i\partial_jV/r_1$. Three facts settle it:
- **Only body 2's potential counts.** Body 1's part is centred on body 1, so it has no TT part.
- **The roles of the bodies can be swapped.** Because $\hat W^{\rm TT}$ is transverse, integrating by parts twice gives
  $\int(1/r_2)\,\partial_i\partial_j(1/r_1)\,\hat W^{\rm TT}_{ij} = \int(1/r_1)\,\partial_i\partial_j(1/r_2)\,\hat W^{\rm TT}_{ij}$.
- **The two orders add up to the cross stress.** The sum of the two orders is
  $\partial_i\partial_j(1/r_1r_2) - 2\partial_{(i}(1/r_1)\,\partial_{j)}(1/r_2)$, whose TT part is the cross stress's.

So $m_1\hat X^{\rm TT}(\mathbf y_1) = m_2\hat X^{\rm TT}(\mathbf y_2) = 2\pi G\,Q(S, C_\times)$: each body takes half of
the sum checked above.

**The orbit and the centre.** At a fixed frequency, the field's force moves each body's distance from the centre. Each
body's own equation of motion, under the field's Lagrangian $L_{\rm TT} = -H_{\rm TT}$, gives the move. The field's
force across the orbit is zero, as it should be.

**Result.** Body 1's clock, $z^{\rm GR} - z^{\rm alone}$ over $x^3$, has two parts:
- **at a fixed configuration:** $\tfrac18X_1(1 - X_1)^2(3X_1^2 + 3X_1 - 20)$;
- **from the orbit and the centre moving:** $-\tfrac18X_1^2(1 - X_1)^2(9X_1^2 - 15X_1 + 2)$.

Their total is exactly F2's first-law difference, $-\tfrac18X_1(1 - X_1)^2(20 - X_1 - 18X_1^2 + 9X_1^3)$. Body 2's total
also matches. For example, at $X_1 = 0.2$ the two clocks differ by $-0.306432\,x^3$ and $-0.049152\,x^3$.

**What it rests on.**
- **Exact values.** $\alpha$, $\beta$ and $c_0$ take their exact values, which model 5.3's quadrature reproduces.
- **The integration by parts.** It assumes Hadamard's finite part at the bodies allows it. The surface terms vanish
  because of the TT projection and because $\hat W^{\rm TT}$ is traceless, but the swap is not checked by quadrature.
- **What it confirms.** At the second order, the flow alone's clocks are Wilson and Mathews' at every mass ratio,
  computed from the field. Leaving out $\hat W^{\rm TT}$ and $\hat X^{\rm TT}$ is the whole difference.

**The model's own averaging at the bodies** is shown in "F4a with smeared bodies" below.

### The swap, checked by quadrature

Built as `studies/second_order_swap_check.py`, with the output in `notes/review/scratch/second_order_swap_check.txt`.
It computes each body's $\hat X^{\rm TT}$ directly, $-\tfrac1{4\pi}\int\hat W^{\rm TT}_{ij}\,\partial_i\partial_jV/r_a$,
with no integration by parts. It works piece by piece of the source, at $X_1 = 0.2$.

**The velocity pieces agree.** These are the parts from $A_1$ and $A_2$, whose $\hat W^{\rm TT}$ is in closed form, and
each is a single integral. Where a body's own field meets its own potential, the term is a pure power of the distance
and its finite part is 0; that term is subtracted exactly. At the finest resolution all four values match the split:
- $X_{A_1}(\mathbf y_1) = 0.0192036$ against $0.0192$;
- $X_{A_1}(\mathbf y_2) = 0.0048002$ against $0.0048$;
- $X_{A_2}(\mathbf y_1) = 0.0047980$ against $0.0048$;
- $X_{A_2}(\mathbf y_2) = 0.0011991$ against $0.0012$.

The differences shrink as the quadrature is refined, down to $2\times10^{-4}$ of the value. These pieces hold each
body's own singular field, which is where a term left at the body by the integration by parts would be largest.

**The cross piece: the swap holds, and the quadrature approaches the split.** Here $\hat W^{\rm TT}$ of $C_\times$
is found by quadrature at each outer point, a nested integral. The first two runs disagreed badly, by up to $515\%$.
A probe found the cause: $\hat W^{\rm TT}$ of $C_\times$ has a finite limit at each body that depends on the direction
of approach (its $xy$ component tends to 0.003 along $y$ and to 0 along $x$). Against body $a$'s own
$\partial_i\partial_jU_a/r_a$, which goes as $r^{-4}$, small errors in that limit were amplified without bound.

That term turns out to be exactly 0, so it is left out:
- $\partial_i\partial_jU_a/r_a = \tfrac38 m_a\,\partial_i\partial_j(1/r_a^2)$ against a traceless $\hat W$.
- Integrating by parts twice, with $\hat W$ transverse, leaves only the surface term $-2r^{-1}\oint\hat W_{nn}\,d\Omega$
  on a sphere about the body.
- That surface term is 0 on every sphere, because $\partial_i(x_j\hat W_{ij}) = \hat W_{jj} + x_j\partial_i\hat W_{ij}
  = 0$ inside it, with $x$ measured from body $a$.

The earlier worry about the argument itself was also unfounded. $\hat W^{\rm TT}$ of $C_\times$ is bounded at the
bodies, so the surface terms of the integration by parts behind the split vanish as the spheres shrink, whatever
their dependence on direction. For the cross piece, the swap is not an open question.

What is left is the other body's potential term. Its quadrature converges slowly, because of the rough limit at each
body. The results, with the dropped term's computed value shown as a measure of the noise it was adding:

| Outer quadrature | Inner quadrature | $X_{C_\times}(\mathbf y_1)$ | $X_{C_\times}(\mathbf y_2)$ | Own term, computed (exactly 0) |
| --- | --- | --- | --- | --- |
| (12, 8, 16) | (12, 12, 24) | 0.03065 ($-4\%$) | 0.00987 ($+23\%$) | $+0.0042$, $-0.0020$ |
| (12, 8, 16) | (16, 16, 32) | 0.03001 ($-6\%$) | 0.01002 ($+25\%$) | $+0.0052$, $-0.0010$ |
| (16, 12, 24) | (16, 16, 32) | 0.03355 ($+5\%$) | 0.00741 ($-7\%$) | $-0.0019$, $+0.0418$ |
| (24, 16, 32) | (12, 12, 24) | 0.03141 ($-1.8\%$) | 0.00830 ($+3.7\%$) | $+0.0002$, $-0.0254$ |
| split | | 0.032 | 0.008 | |

The inner quadrature moves the answer by about $2\%$; the outer one is the limit. A breakdown by distance shows that
the region within 0.3 of either body changes little between the outer resolutions, so the spread comes from the bulk
between the bodies. Refining the outer grid makes both values swing about the split with shrinking
amplitude: at body 1, $-6\%$, $+5\%$, $-1.8\%$; at body 2, $+25\%$, $-7\%$, $+3.7\%$. The finest run, at 110,592
outer points, took about 10 hours. The cross piece therefore confirms the split to about $4\%$, which is the inner
quadrature's own error of about $2\%$ plus what is left of the outer one. The dropped term's computed value stays
large and erratic ($-0.025$ at body 2 in the finest run), which is why leaving it out by the argument above was
needed.

**Where this leaves F4a.** The velocity pieces confirm the split to $2\times10^{-4}$, including each body's singular
own field. The cross piece is free of any term at the bodies by the argument above, and its quadrature approaches the
split to about $4\%$, converging as the outer grid is refined. The per-body clocks also match F2 exactly.

### F4a with smeared bodies

Built as `studies/second_order_clock_smeared.py` (about 12 minutes), with the output in
`notes/review/scratch/second_order_clock_smeared.txt`. This is F4a read the model's way. Each body is a Gaussian of
width $w$. Each body's clock is averaged over its own density. Then $w$ is taken to 0, with the pole in $1/w$ taken
away by its exact coefficient. That is W6's method, here applied to the clocks.

**Two identities hold at every width.** With smeared bodies every field is smooth, so nothing is left at the bodies
when integrating by parts. Averaged over body $a$'s density, Green's function for $\hat X^{\rm TT}$ becomes $U_a/m_a$,
which gives:
- **The field.** The average of $\hat W^{\rm TT}_{ij}v_a^iv_a^j$ is $(4\pi/m_a)\,Q_w(A_a,S)$, where $Q_w$ is the
  field's bilinear of the smeared sources.
- **The clocks' part.** Body $a$'s own potential gives exactly 0, by the same sphere argument as for the swap. The
  other body's potential gives $m_1\langle\hat X^{\rm TT}\rangle_1 = m_2\langle\hat X^{\rm TT}\rangle_2 =
  2\pi\,Q_w(S, C_\times)$. That is the point bodies' split, now holding at every width.

So each body's averaged clock difference is $(8\pi/m_a)[\,Q_w(A_a,S) + Q_w(S,C_\times)]$, and every piece is a
$Q_w$:
- **$Q_w(A_a,A_a)$**, each body's motion met by its own field. This is $m_a^2v_a^4/(15\pi^{3/2}w)$ exactly, a pure pole
  with no finite part. It is the term Hadamard's rule drops, and W6's method takes it away.
- **$Q_w(A_1,A_2)$** comes in closed form, using the TT kernel smoothed by a Gaussian.
- **$Q_w(A_a,C_\times)$** is a single integral over space, using the smoothed kernel.
- **$Q_w(C_\times,C_\times)$** involves no body's density, only the smeared potentials. It tends to its point value
  as $w\to0$. A smeared body's pull is never stronger than the point body's, so the smeared cross stress converges
  under a bound for which Hardy, Littlewood and Sobolev's inequality controls $Q$. It is taken at its point value and
  not computed here. It was computed later: see "The cross stress against itself, computed", after F4e.

??? derivation "The smoothed kernel"
    The TT kernel is $\Pi/k^2$. Smoothing it by a Gaussian of width $s$ multiplies it by $e^{-k^2s^2/2}$. In space,
    its three building blocks $1/r$, $r$ and $r^3$ are replaced by their Gaussian averages, which sympy finds in closed
    form with $\operatorname{erfc}$. They are then differentiated, using
    $\partial_i\partial_jf = \delta_{ij}Df + x_ix_jD^2f$ and $\partial_i\partial_j\partial_k\partial_lf =
    (\delta\delta)D^2f + (\delta xx)D^3f + xxxx\,D^4f$, with $D = r^{-1}d/dr$. Within half a width, a series is
    used instead. The projection $\Pi$ is not local, so far from its centre the smoothed kernel differs from the point
    kernel by $s^2/r^3$, not by an exponentially small amount. The study checks that scaling, and checks the kernel's
    value at its centre against the exact pole.

**The results.** Here $G = M = r_{12} = \Omega = 1$, with five widths from 0.1 to 0.025. The pieces with a body's
density are fitted as $c_0 + c_1w + c_2w^2$. $Q_w(A_1,A_2)$ is a smooth function smoothed, so it has only even powers.

| | $X_1 = 0.2$ | $X_1 = 0.5$ |
| --- | --- | --- |
| $Q(A_1,A_2)$ at $w = 0$, against point bodies | equal to $4\times10^{-13}$ | equal to $4\times10^{-13}$ |
| $Q(A_1,C_\times)$ | $2.2\times10^{-4}$ of it | $2.7\times10^{-5}$ |
| $Q(A_2,C_\times)$ | $9.5\times10^{-5}$ | $2.7\times10^{-5}$ |
| body 1's $2\hat W^{\rm TT}vv + 4\hat X^{\rm TT}$, smeared | 0.308515 | 0.277348 |
| point bodies, and F2 at a fixed configuration | 0.308480 | 0.277344 |
| body 2's, smeared | 0.062725 | 0.277348 |
| point bodies, and F2 | 0.062720 | 0.277344 |

The remaining differences, $1.1\times10^{-4}$ and $1.4\times10^{-5}$ of the value, come from extrapolating
$Q(A_1,C_\times)$. Two further checks hold:
- **The quadrature.** Raising its resolution by half at the smallest width moves $Q(A_1,C_\times)$ by
  $1.4\times10^{-7}$.
- **The identity, checked directly.** The clocks' part from each velocity piece is also computed directly, as
  $-\tfrac1{4\pi m_1}\int\hat W^{\rm TT}_{A_b}:(\partial\partial U_1 + \partial\partial U_2)\,U_1$, with body 1's own
  potential included. It matches $2\pi Q_w(A_b,C_\times)/m_1$ to $2\times10^{-5}$ at every width, which is the
  quadrature's level.

**What this settles.** The model's averaging at the bodies reads the same clocks as Hadamard's finite part, for the
part the carried field makes. The only term that grows as the bodies shrink is each body's motion met by its own field,
with its exact coefficient. This is the averaging step of F4, on the quantities F1 says separate the flow alone from
general relativity.

**Not shown.** The rest of F4 still has to be built: the circle's condition from the averaged accelerations, space's
scale at $c^{-4}$ on the grid, and the whole $z_a(x)$ rebuilt into $e_2$. The pieces that decide the difference
between the flow alone and general relativity are the ones shown here.

## The rest of F4: design

F1 showed that the model's clock equals general relativity's at every point, divided by the rate $dT/dt$. So the rest
of F4 does not decide between the flow alone and general relativity: F4a did that. It checks three things in the
model's own statement of itself:
- **F4b, the clock at a fixed configuration.** Averaged over a smeared body, with the poles in $1/w$ taken away, does
  general relativity's clock expression (divided by the rate) give Hadamard's value at $x^3$?
- **F4c, the motion.** Do the bodies' averaged accelerations give the circle's frequency at the second order,
  $\Omega^2 = (Gm/r^3)[1 + (-3 + \nu)\gamma + (6 + \tfrac{41}{4}\nu + \nu^2)\gamma^2]$ in harmonic coordinates?
- **F4d, the assembly.** $z_a(x)$ at two mass ratios against F2's table, and $e_2$ rebuilt by the first law.

**The source.** Blanchet, Faye and Ponsot (1998), gr-qc/9804079, read through ar5iv. Their eqs. 2.5a to 2.5c give
the metric in the potentials, and 2.4a to 2.4e give the potentials' equations. Eq. 3.4 gives the point bodies' sources,
4.8 the effective mass, and 8.6 the frequency. In their notation:
$$g_{00} = -1 + \tfrac{2}{c^2}V - \tfrac{2}{c^4}V^2 + \tfrac{8}{c^6}\big[\hat X + V_iV_i + \tfrac16V^3\big],\quad
g_{0i} = -\tfrac{4}{c^3}V_i - \tfrac{8}{c^5}\hat R_i,\quad g_{ij} = \delta_{ij}\big(1 + \tfrac{2}{c^2}V +
\tfrac{2}{c^4}V^2\big) + \tfrac{4}{c^4}\hat W_{ij}.$$

**The method: averages by Green's function, as in F4a.** Expanded to $c^{-6}$, the clock holds two kinds of term:
- **Products of $V$ and $V_i$,** with their retardation corrections. For Gaussian bodies these are closed forms, built
  from the Gaussian averages of $1/r$, $r$ and $r^3$ that F4a already uses.
- **$\hat W_{ij}v^iv^j$, $\hat R_iv^i$ and $\hat X$, each once and linearly.** Each is a Poisson integral of a source
  $S_P$. Its average over body 1 is $-\tfrac{1}{4\pi m_1}\int S_PU_1$, a single integral over space. Every source is a
  closed form for smeared bodies except $\hat W_{ij}\partial_{ij}V$ in $\hat X$'s. There, $\hat W$'s self parts solve
  radial equations, its TT cross part is F4a's, and the rest of its cross part reduces, through the gauge condition
  $\partial_j\hat W_{ij} = \tfrac12\partial_i\hat W_{kk} - \partial_tV_i$, to the scalar $\hat W_{kk}$. Its cross part
  is $U_1U_2$ less two smoothed potentials.

**Where the averaging can differ from Hadamard's rule.** This is what F4b tests.
- **No finite part from a body alone.** A term made only of body 1's own field depends only on $m_1$ and $w$, so it is
  an exact power of $1/w$ and has no finite part.
- **Mixed terms.** For body 1's field $S$ against the other body's field $F$, the average is
  $\sum_j\tfrac1{j!}\langle S\xi^j\rangle\partial^jF(\mathbf y_1)$. Hadamard's rule replaces $\langle S\xi^j\rangle$ by
  an average over a sphere, and the two differ when $S$ falls as $r^{-j}$ with $j\ge1$. Two things remove most of these
  terms. One is parity. The other is that $\partial\partial U_2$ is traceless, so it meets nothing in an isotropic
  $\langle S\xi\xi\rangle$.
- **Logarithms.** Each term that falls as $r^{-3}$ at a body is odd there, or meets a traceless tensor, so no
  $\ln w$ should appear at this order. That is consistent with the logarithms starting at the third order.
- **What is left.** The terms that survive these arguments are the ones to compute with care. They are the anisotropic
  self fields of a moving body (its retardation) met by the other body's tide, and $\hat W$'s cross part near body 1
  met by body 1's own $\partial\partial U_1\,U_1$.

**The rate.** Near a body it is $1 + \mathbf a_b\cdot\boldsymbol\xi/c^2 + O(r^{1/2})$ (F1). For a smeared body the
inflow is smooth, and the odd term averages to zero against the clock's even part. F4b includes it explicitly rather
than leaving it to that argument.

**Cost.** F4b about two days and F4c about two, since F4c uses the same machinery on the averaged force; F4d half a
day.

## Step F4b: what was found

Built as `studies/second_order_clock_whole.py` (about a minute), with the output in
`notes/review/scratch/second_order_clock_whole.txt`. It computes body 1's whole clock at the second order, read the
model's way with Gaussian bodies, against general relativity's value with Hadamard's rule, at a fixed configuration.
Two settings were run, $X_1 = 0.2$ and $0.5$, each at two resolutions.

**What is computed.** F1 showed that the model's clock is general relativity's at every point, divided by the rate
$dT/dt$. So the study averages general relativity's clock expression, in harmonic coordinates, over body 1's Gaussian
density, and divides out the rate near the body ($1 + \mathbf a_1\cdot\boldsymbol\xi/c^2$, F1's form). The clock is
expanded to $c^{-6}$:
- **The local fields.** $V$ comes with its retardation to $c^{-4}$, and $V_i$ with its retardation to $c^{-2}$. Each
  body's weight is BFP's effective mass (their eq. 4.8). The accelerations in the retardation come from their eq. 3.11.
  For Gaussian bodies all of these are closed forms.
- **$\hat W_{ij}$, $\hat R_i$ and $\hat X$.** These are averaged by Green's function, as in F4a, giving one integral
  over space each. $\hat X$'s source holds $\hat W_{ij}\partial_{ij}V$, and there $\hat W$ has three parts. Its compact
  part is a closed form. Each body's own field from $\partial V\partial V$ is solved once, by radial integrals. The
  cross part is Fock's closed form for point bodies.

Then:
- **The terms of body 1 alone are dropped.** They depend only on $m_1$, $v_1$ and $w$, so they are pure powers of
  $1/w$. The terms with no field at all, such as $v^2$, are kept.
- **The rest is fitted.** It is computed at eight widths from 0.04 down to 0.008, and fitted as
  $c_{-2}/w^2 + c_{-1}/w + c_0 + c_1w + c_2w^2$.
- **The quadrature follows the width.** Near each body its radial panels grow geometrically from $w/8$. Larger widths
  had left a bias of up to $10^{-3}$ in the fit.

**The reference.** Blanchet, Faye and Ponsot's regularized potentials at body 1 (eqs. B2a to B2e) and their
regularized metric there (eqs. 7.6a to 7.6c), read through ar5iv. Before use, the metric built from the potentials was
checked against 7.6 with sympy. It agrees exactly, in every component.

**The results.** These are the differences from BFP's values, at the finer resolution:

| | $X_1 = 0.2$ | $X_1 = 0.5$ |
| --- | --- | --- |
| $\hat W_{xx}$, $\hat W_{yy}$, $\hat W_{zz}$ | $5\times10^{-6}$ | $2$ to $8\times10^{-6}$ |
| $\hat R_y$ | $4\times10^{-6}$ | $6\times10^{-6}$ |
| $\hat X$ | $1.2\times10^{-5}$ (of 0.0827) | $8\times10^{-6}$ (of 0.0964) |
| the clock at $c^{-2}$ | $10^{-13}$ | $10^{-13}$ |
| the clock at $c^{-4}$ | $7.5\times10^{-6}$ (of $-0.835$) | $2.9\times10^{-6}$ (of $-0.445$) |
| the clock at $c^{-6}$ | $3.6\times10^{-5}$ (of $-3.223$) | $1.7\times10^{-5}$ (of $-2.622$) |

At the coarser resolution, the clock at $c^{-6}$ differs by $7.6\times10^{-5}$ and $9.7\times10^{-5}$. So the
differences shrink as the quadrature is refined. They are about $10^{-5}$ of the value, far below the 25% by which the
flow alone and general relativity differ at $x^3$.

**What this settles.** The model's way of reading a clock gives Hadamard's value for the whole clock at the second
order. That is general relativity's clock expression, averaged over a smeared body, with the poles taken away. The
poles appear with the powers expected, $1/w$ and $1/w^2$. No logarithm appears. Together with F4a, this answers the
first half of "the averaging" in "What is open": at a given configuration, the clocks are Hadamard's.

**Caveats.**
- Fock's cross field is used unsmeared. The argument is that smearing it changes the average only at $O(w)$. Near a
  body, the angular mean of $\hat W:(3\mathbf n\mathbf n - \delta)$ falls as $r^2$ (checked numerically), and the
  angular mean of $\hat W_{kk}$ is constant. Gaussian smearing keeps each angular harmonic, and the part from moving
  the body's centre is odd, or meets a traceless tensor.
- Each body's weight uses BFP's regularized effective mass, as W6 does, rather than a smeared body's own internal
  energy. At this order that only renames the mass.

**Not shown: the motion (F4c) and the assembly (F4d).** The configuration here is fixed. To reach $z_a(x)$, the circle's
frequency at the second order has to come from the averaged accelerations. F4c, below, does that.

## Step F4c: what was found

Built as `studies/second_order_motion_smeared.py` (about ten minutes for two resolutions), with the output in
`notes/review/scratch/second_order_motion_smeared.txt`. It tests the motion at the second order, read the model's way
with Gaussian bodies, against general relativity's motion with Hadamard's rule.

**The form of the motion.** Blanchet, Faye and Ponsot write body 1's motion as $dP_1/dt = F_1$ (their eqs. 8.3a and
8.3b). Here $P_1$ is a momentum per unit mass, and $F_1$ a force, each built from the potentials and their gradients
at the body. The study averages the momentum density and the force density over a Gaussian body 1. Then, as in F4b, it
drops the terms of body 1 alone, keeps those with no field, and takes the finite part through eight widths. The
gradients of $\hat W_{ij}$, $\hat R_i$ and $\hat X$ are averaged by Green's function, as their values were in F4b.

**The reference, checked first.** Their regularized potentials (B2a to B2e) and gradients (B3a to B3e) were read
through ar5iv and put into 8.3a and 8.3b with sympy. At a general configuration, $F_1 - d(P_1 - v_1)/dt$ reproduces
their acceleration (eq. 8.4) exactly, with the accelerations order-reduced. Then 8.4 on a circle gives their frequency
(eq. 8.6), $\Omega^2 = (m/r^3)[1 + (-3+\nu)\gamma + (6 + \tfrac{41}{4}\nu + \nu^2)\gamma^2]$, also exactly.
So if the averaged $P_1$ and $F_1$ are theirs at every configuration, the averaged motion gives the second-order
frequency.

**Off the circle as well.** A check only on the Newtonian circle would not test how $P_1$ and $F_1$ depend on the
speed, and the frequency needs that. So each mass ratio was also run with the velocities 1.3 times the circle's. The
accelerations are still those of the configuration.

This found a missing term. The fields' retardation at $c^{-4}$, in $\tfrac12\partial_t^2(\tilde\mu_2 r)$, needs
the second time derivative of body 2's effective mass. That derivative is 0 on the circle, but not off it. Term by term,
the averaged $\partial_iV$ at $c^{-4}$ then differed from B3a by exactly that piece. With it added, F4b's numbers are
unchanged, because F4b is on the circle.

**The results.** These are the differences from BFP's values, at the finer resolution:

| | $X_1 = 0.2$, circle | $X_1 = 0.2$, 1.3 times | $X_1 = 0.5$, circle | $X_1 = 0.5$, 1.3 times |
| --- | --- | --- | --- | --- |
| $P_y$ at $c^{-2}$ | $10^{-11}$ | $10^{-11}$ | $10^{-11}$ | $10^{-10}$ |
| $P_y$ at $c^{-4}$ | $8\times10^{-5}$ (of 5.04) | $1.1\times10^{-4}$ (of 8.84) | $7\times10^{-5}$ (of 2.73) | $9\times10^{-5}$ (of 4.67) |
| $F_x$ at $c^{-2}$ | $4.5\times10^{-5}$ (of $-0.544$) | $4.5\times10^{-5}$ (of $-1.47$) | $1.8\times10^{-5}$ (of $-0.438$) | $1.8\times10^{-5}$ (of $-1.08$) |
| $F_x$ at $c^{-4}$ | $2.3\times10^{-4}$ (of $-5.98$) | $4.1\times10^{-4}$ (of $-9.44$) | $2.0\times10^{-4}$ (of $-4.47$) | $2.6\times10^{-4}$ (of $-7.22$) |

The other components are 0 to $10^{-7}$. The two resolutions differ by less than the differences themselves, so what
remains is the fit through the widths, not the quadrature. It is a few parts in $10^5$ of each value.

**What this settles.** The model's averaging of the motion gives Hadamard's momentum and force at the second order,
at both mass ratios, on the circle and off it. With the sympy check, the averaged motion is BFP's 8.4, and the circle's
frequency is their 8.6. No logarithm appears, and the poles are $1/w$ and $1/w^2$. With F4a and F4b, the averaging in
"What is open" is answered: both the clocks and the motion are Hadamard's.

**Caveats.** They are F4b's: Fock's cross field is used unsmeared, and the weights are BFP's effective masses. The
configurations all have $\mathbf n_{12}\cdot\mathbf v = 0$, which is all a circle needs.

**Not shown: the assembly (F4d).** This is $z_a(x)$ rebuilt from F4b's clock with F4c's frequency, and then $e_2$.
F4d, below, does that.

## Step F4d: what was found

Built as `studies/second_order_circle_smeared.py` (about half an hour at the default resolution, longer on a busy
machine), with the output in `notes/review/scratch/second_order_circle_smeared.txt`. It builds each body's clock on
the circle, $z_a(x)$ through $x^3$, from smeared bodies alone. The clock is read as in F4b, at the frequency the
averaged motion gives, as in F4c. The result is compared with F2's table for general relativity, and $e_2$ is rebuilt
from it by the first law.

**The steps.**
- **Three speeds.** At each mass ratio, the clock and body 1's momentum and force are computed at three speeds,
  $s = \Omega^2 = 0.64$, 1 and 1.69, in units where $G = m = r_{12} = 1$. Each coefficient is a low-degree polynomial
  in $s$, so the quadratic through the three speeds gives its value and slope at $s = 1$ exactly. This is needed
  because changing from the configuration to $x$ moves along the speed.
- **The circle, both bodies at once.** At the second order the centre of mass is not where the Newtonian split puts
  it. Body 1 turns at radius $X_2 + \delta$ and body 2 at $X_1 - \delta$, with $\delta$ of order $\gamma^2$. So
  the two bodies' circle conditions, $F_x + \Omega P_y = 0$, are solved together for $\Omega^2$ and $\delta$. Body 2
  is body 1 of the mirrored ratio $1 - X_1$. The offset also enters each clock at $x^3$, through $v^2$.
- **The change to $x$.** With $x = \Omega^{2/3}\gamma$, $z_a$ is re-expanded in $x$.
- **$e_2$.** The first law's Euler relation on the circle, $M - 2\Omega J = m_1z_1 + m_2z_2$, with $dE = \Omega\,dJ$,
  gives $e_2$ from the $x^3$ coefficient.

**The bookkeeping, checked apart from the smearing.** The same assembly run on BFP's exact values (7.6, B2, B3) gives
F2's coefficients for both bodies, their frequency 8.6 and $e_2 = -2.783854$, all to rounding. The offset comes out as
$\delta = -0.288\gamma^2$ at $X_1 = 0.2$. Leaving the offset out had put $\Omega^2$'s $\gamma^2$ term off by
$-0.36$ there.

**The results.** These are the smeared values at the finer resolution:

| | $x^3$ coefficient, smeared | general relativity (F2) | difference | the flow alone (F2) |
| --- | --- | --- | --- | --- |
| equal masses, each body | $-1.0439312$ | $-1.0439453$ | $1.4\times10^{-5}$ | $-0.7920$ |
| 1.4 and 0.35, the lighter | $-1.3474000$ | $-1.3474240$ | $2.4\times10^{-5}$ | $-1.0410$ |
| 1.4 and 0.35, the heavier | $-0.5619761$ | $-0.5619640$ | $1.2\times10^{-5}$ | $-0.5128$ |

- **Lower orders.** The $x$ coefficients agree to $10^{-13}$ and the $x^2$ ones to $5\times10^{-6}$.
- **The frequency.** The $\gamma$ term of $\Omega^2$ is within $6\times10^{-5}$ of 8.6, and the $\gamma^2$ term
  within $3.5\times10^{-4}$, of 7.67 and 8.63.
- **The energy.** For equal masses the rebuilt $e_2$ is $-2.783817$, against general relativity's $-2.783854$: a
  difference of $3.8\times10^{-5}$.

At the default resolution the $x^3$ differences were $5.5\times10^{-5}$, $1.6\times10^{-4}$ and $6.9\times10^{-5}$,
and $e_2$'s was $1.5\times10^{-4}$. So they shrink as the quadrature is refined. They are 10,000 times smaller than
the gap to the flow alone.

**What this settles.** With the carried field, the model's own reading of two smeared bodies on a circle gives
general relativity's clocks through $x^3$, to $10^{-4}$ or better at both mass ratios: the aim in "What would count".
The rebuilt $e_2$ is $-2.784$. Nothing here is taken from a Hamiltonian: the clocks and the frequency are both the
averaged model's.

**Caveats.**
- **F4b's and F4c's caveats carry over:** Fock's cross field is used unsmeared, and the weights are BFP's effective
  masses.
- **$e_2$ uses the first law.** For general relativity, F2 showed it holds.
- **The model's variables.** The fields are general relativity's in harmonic coordinates. That the model's flow and
  space give the same clock at every point, once the rate is divided out, is F1's result.

**Not shown here: the flow alone, smeared.** "What would count" also asks for the case without the carried field.
F4e, below, does that.

## Step F4e: what was found

Built as `studies/second_order_alone_smeared.py` (about 10 minutes at the default resolution and 20 at the finer
one), with the output in `notes/review/scratch/second_order_alone_smeared.txt`. It builds the flow alone's $z_a(x)$ and
$e_2$, without the carried field, from smeared bodies.

**What changes without the field.** F1 found that the flow alone's metric is general relativity's harmonic one with
$\hat W \to \hat W - \hat W^{\rm TT}$ and $\hat X \to \hat X - \hat X^{\rm TT}$. So, at each body:
- **The momentum** loses $4\langle\hat W^{\rm TT}\rangle\cdot\mathbf v$.
- **The force** loses $2\mathbf v\mathbf v:\langle\partial\hat W^{\rm TT}\rangle +
  4\langle\partial\hat X^{\rm TT}\rangle$.
- **The clock** gains $2\langle\hat W^{\rm TT}\rangle:\mathbf v\mathbf v + 4\langle\hat X^{\rm TT}\rangle$,
  which is F4a's quantity.

**One Lagrangian.** All three come from a single change in the Lagrangian, $-4\pi Q_w(S,S)$, with $S = A_1 + A_2 +
C_\times$ as in F4a. The momentum and force are its derivatives in body 1's velocity and position, divided by $m_1$.
For smeared bodies this is exact at every width:
- **The momentum and the clock** are F4a's identities.
- **The force's $\hat X^{\rm TT}$ part** is the one that needed an argument. Moving body 1 moves $C_\times$ through
  $U_1$. That gives the averaged gradient of $\hat X^{\rm TT}$, apart from a self term
  $\int\partial_kU_1\,\hat W^{\rm TT}:\partial\partial U_1$. The self term is 0 for any transverse, traceless
  field. Over any sphere about the body, the integral of $n_k\hat W_{nn}$ is 0, because
  $x_j\hat W_{kj} = \partial_i(r^2\hat W_{ik}/2)$, and $\partial_i\hat W_{ik} = 0$ makes the flux of
  $\hat W_{ik}$ through every sphere vanish.

So everything is F4a's $Q_w$ pieces and their derivatives:
- $Q_w(A_1,A_2)$ is a closed form.
- $Q_w(A_a,C_\times)$ is one integral over space each, computed as a tensor so that its derivative in the velocity is
  exact.
- The derivatives in the position are differences of order four, on a step of 0.01, with the quadrature moving with
  the bodies.
- Each body's own $Q_w(A_a,A_a)$ is a pure pole and is dropped.
- $Q_w(C_\times,C_\times)$ takes its point value, as in F4a. It is computed after F4e, and it differs from the point
  value only by terms in $w^2$.

**The assembly** is F4d's, run on BFP's exact values for general relativity with these differences added. The
momentum and force differences enter the circle's condition at $c^{-4}$, and the clock's at $c^{-6}$. F4d has already
shown that the smeared general-relativity part agrees.

**The check with point bodies.** With the point bodies' closed forms for the same pieces, the assembly gives F2's flow
alone for both bodies at both mass ratios, to $10^{-8}$ (the finite differences' error), and $e_2 = -2.111979$. That
checks the Lagrangian, its normalisation, the centre-of-mass offset and the bookkeeping.

**The results.** These are the smeared values at the finer resolution:

| | $x^3$ coefficient, smeared | the flow alone (F2) | difference | general relativity |
| --- | --- | --- | --- | --- |
| equal masses, each body | $-0.7919910$ | $-0.7919922$ | $1.2\times10^{-6}$ | $-1.0439$ |
| 1.4 and 0.35, the lighter | $-1.0409234$ | $-1.0409920$ | $6.9\times10^{-5}$ | $-1.3474$ |
| 1.4 and 0.35, the heavier | $-0.5128350$ | $-0.5128120$ | $2.3\times10^{-5}$ | $-0.5620$ |

- **The energy.** For equal masses $e_2 = -2.111976$, against $-27/8 + 39\nu/8 + 17\nu^2/24 = -2.111979$.
- **Convergence.** At the default resolution the differences were $8.8\times10^{-5}$, $3.5\times10^{-5}$ and
  $2.8\times10^{-5}$, and $e_2$'s was $7.4\times10^{-5}$.
- **What remains** is mostly in the force's differences ($3.6\times10^{-4}$ of 0.392 at $X_1 = 0.2$), which still
  shrink with resolution.
- **Adding F4d's** smeared general-relativity differences ($1$ to $2\times10^{-5}$), each coefficient stays within
  $10^{-4}$.

**What this settles.** Without the carried field, the model's smeared bodies give Wilson and Mathews' first-law clocks
through $x^3$ at both mass ratios, and $e_2 = -2.112$. With it (F4d), they give general relativity's, and $e_2 =
-2.784$. That is "What would count", both lines. The two theories differ by a quarter of the $x^3$ coefficient, and
the model's own reading separates them to $10^{-4}$. Both points in "What is open" are answered by computation, at
this order:
- **The truncation.** The model's rule without the field is Wilson and Mathews'.
- **The averaging.** The model's averaging gives Hadamard's finite part, for the clocks and for the motion.

**Caveats.**
- **$Q_w(C_\times, C_\times)$** takes its point value. This is settled by the next section: the smeared value
  differs from it only by terms in $w^2$.
- **Fock's cross field** is used unsmeared in F4b and F4c.
- **$e_2$ rests on the first law,** which F2 showed holds for both Hamiltonians.
- **The flow alone's general-relativity part** uses BFP's exact values, with F4d's agreement quoted beside it, rather
  than recomputed.

## The cross stress against itself, computed

Built as `studies/second_order_cross_self.py` (about two minutes), with the output in
`notes/review/scratch/second_order_cross_self.txt`. F4a and F4e took $Q_w(C_\times, C_\times)$ at its point value,
$c_0m_1^2m_2^2/r^3$ with $c_0 = 1/(8\pi)$, on an argument. Here it is computed for Gaussian bodies, along with its
derivative in body 1's position, which F4e's force uses.

**The point field in closed form.** $Q(C_\times, C_\times) = \int C_\times:(K*C_\times)$. For point bodies,
$4\pi K*C_\times = \Pi W$, where $W$ is Fock's cross field. $W$'s divergence is
$\partial_jW_{ij} = \tfrac12\partial_iT + D_i$. Here $T = W_{kk} = -U_1U_2 + (m_1m_2/r_{12})(1/r_1 + 1/r_2)$, and
$D_i = c_{1i}/r_1 + c_{2i}/r_2$ comes from each body's source meeting the other's field. So the projection is a
closed form:
$$\Pi W = W - \tfrac14\delta T - \tfrac14\partial\partial\Delta^{-1}T - (\partial_iE_j + \partial_jE_i)
+ \tfrac12\delta\,\partial\cdot E + \tfrac12\partial\partial\,\partial\cdot F,$$
with $\Delta^{-1}T = -m_1m_2\ln(r_1 + r_2 + r_{12}) + (m_1m_2/2r_{12})(r_1 + r_2)$, $E = \sum c_ar_a/2$ and
$F = \sum c_ar_a^3/24$. It was checked two ways:
- **Against the quadrature.** It agrees with the engine's quadrature of the same field (`crossField`) to
  $2\times10^{-5}$.
- **Against $c_0$.** It gives $(1/4\pi)\int C_\times:\Pi W = 0.0397891$, against $1/(8\pi) = 0.0397887$.

**The smeared value.** With $\delta C_\times = C_{\times,w} - C_\times$, which lives within a few widths of each body,
$$Q_w(C_\times,C_\times) - Q(C_\times,C_\times) = \tfrac{2}{4\pi}\int\delta C_\times:\Pi W +
Q(\delta C_\times,\delta C_\times).$$
Near body 1, $\delta C_\times$ starts as $\mathrm{sym}(\delta\mathbf g_1\,\mathbf g_2(\mathbf y_1))/4\pi$. Its
transform is proportional to $\mathbf k\mathbf G + \mathbf G\mathbf k$, which $\Pi$ removes, so this term gives
nothing in either piece. The next term is of size $m_1|\nabla\mathbf g_2|$ over a region of size $w$. So the first
piece should fall as $w^2$, and $Q(\delta C_\times,\delta C_\times)$ as $w^3$.

**The results.** The first piece, computed at widths from 0.04 to 0.005, falls exactly as $w^2$, and so does its
derivative in body 1's position:

| | $Q_w - Q$ | the derivative's change |
| --- | --- | --- |
| $X_1 = 0.2$ | $-0.0182\,w^2$ (point value 0.00102) | $+0.091\,w^2$ (point value $-0.00306$) |
| $X_1 = 0.5$ | $-0.0445\,w^2$ (point value 0.00249) | $+0.222\,w^2$ (point value $-0.00746$) |

A finer quadrature gives the same numbers to four figures. So $Q_w(C_\times, C_\times)$ and its derivative tend to
the point values, with no finite part beside them. Fits of the form $c_0 + c_1w + c_2w^2$, like F4a's and F4e's,
would absorb these terms entirely, so F4a's and F4e's results are unchanged. The last assumption in F4 is now a
computation.

## Order and cost

F2, then F1, then F3 and F4 together. That is about two weeks in all, most of it F3 and F4. F1 and F2 are worth doing
on their own: they fix the targets and the equations, and F2 alone would show whether the first law can stand in for
the energy in the truncated theory.

## Not settled

- **Whether the first law holds for the truncation.** F2 found that it holds for both Hamiltonians, and that for
  general relativity the metric's redshift is $\partial H/\partial m_1$. For the flow alone that equality is argued
  (F2), not computed. F4 tests it.
- **The seams.** F1 argues that they do not reach the finite part at each body at this order: the other body's part
  of the free-fall offset vanishes at the body as $r^{3/2}$ or faster. This is not computed for two bodies.
- **The spatial gauge.** Settled by F1: harmonic space seen on the free-fall slices. Conformally flat space plus the
  carried field is not available in the model's slicing.

## The website, when it is done

**Done after F4e.** Part 5's "The second order" now has the solve, with a derivation box and the studies in its
footnote. Its scorecard, "What is left", the Conclusion's pages and model 5.3's row in `docs/tools/models.md` are
updated. The simulations still take Wilson and Mathews' Hamiltonian for the flow's own terms, which the solve confirms,
so model 5.3's code is unchanged. The plan as written before the solve follows.

Part 5's "The second order" would replace "That is shown by an argument and checked in its pieces, not by solving for
two bodies on a circle directly" with the result. Its "What is left" and the Conclusion's "What Is Still Open", "Step by
Step" (5.3) and "What Comes From Outside" (5.3's row) would change with it. If the solve agrees, model 5.3 no longer
takes the flow's Hamiltonian from the literature, and its row in `docs/tools/models.md` should say so.

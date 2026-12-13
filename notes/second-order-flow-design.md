# The flow at the second order, for two bodies: a design note

December 2026. A working note, not a website page. It follows step E of `notes/second-order-design.md`, which wrote
down the flow's rule at the second order beyond Newton and checked it for one body in a tide. That step left the
two-body case argued and not solved. This note plans the solve. Nothing here has been run yet.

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
coordinates still need a choice at this order. The proposal is **space conformally flat, plus the carried field**:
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

## Order and cost

F2, then F1, then F3 and F4 together. That is about two weeks in all, most of it F3 and F4. F1 and F2 are worth doing
on their own: they fix the targets and the equations, and F2 alone would show whether the first law can stand in for
the energy in the truncated theory.

## Not settled

- **Whether the first law holds for the truncation.** It is proved for general relativity's point-particle
  Hamiltonians. Wilson and Mathews' truncation has a Hamiltonian, so it should hold, but the redshift from the
  truncated metric has to be shown to be $\partial(E - \Omega J)/\partial m_a$. F2 can test this on general relativity first.
- **The seams.** The plan assumes that the seams between the bodies do not reach the finite part at each body at this
  order. F1 should check it.
- **The spatial gauge.** Conformally flat space plus the carried field is proposed. The redshift does not depend on
  this choice, but the equations' form does, and so does how close they stay to the model's first-order wording.

## The website, when it is done

Part 5's "The second order" would replace "That is shown by an argument and checked in its pieces, not by solving for
two bodies on a circle directly" with the result. Its "What is left" and the Conclusion's "What Is Still Open", "Step by
Step" (5.3) and "What Comes From Outside" (5.3's row) would change with it. If the solve agrees, model 5.3 no longer
takes the flow's Hamiltonian from the literature, and its row in `docs/tools/models.md` should say so.

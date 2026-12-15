# The Second Order

!!! abstract "Key points"
    - At the second order beyond Newton, general relativity's space near two bodies has a part made by the field's own stress. Space built from the flow alone, model 5.B, lacks it: a binary's energy comes out as in Wilson and Mathews' approximation, a quarter out for equal masses.
    - The field the model already carries for the waves holds exactly that part. Fed back into the space the bodies move in, it is model 5.3, and a binary's energy and its orbit's turning come out as general relativity's.
    - Solving for two bodies on a circle directly, from bodies shrunk to points, confirms both: each body's clock is Wilson and Mathews' without the field and general relativity's with it.

## Where we are

[The last page](carrying-the-waves.md) carried the waves, and with them an inspiral keeps general relativity's timing
to the first order beyond Newton. Up to that order the model's space near the bodies is general relativity's, so the
model could not have disagreed there. This page goes one order further, where it could.

## The part of space the flow does not make

At the second order beyond Newton, general relativity's space near two bodies gains a new part. It comes from the
gravitational field's own stress, the pull of the field on itself in the space between the bodies. This part changes
the shape of space in a way that no choice of coordinates can undo. The model's space is built from its flow, through
the stretch across the flow and the constraints, and the flow does not make this part. So this is where the model, as
Parts 2 to 4 built it, could first part from general relativity.

**Space without it.** Space that lacks this part is known in general relativity. It is the approximation of
Isenberg, Wilson and Mathews, in which space is a rescaled flat space. It agrees with general relativity to the first
order beyond Newton and departs from it at the second. Taking the model's space from its flow alone gives the same
dynamics at this order. For two bodies on a circle, the difference shows in the orbit's energy at a given frequency:

| A circle's energy, $E = -\tfrac12\mu c^2x\,[1 + e_1x + e_2x^2]$ | $e_2$ | Two equal masses |
| --- | --- | --- |
| General relativity | $-\tfrac{27}{8} + \tfrac{19}{8}\nu - \tfrac{1}{24}\nu^2$ | $-2.784$ |
| Model 5.B, with space from its flow alone | ❌ $-\tfrac{27}{8} + \tfrac{39}{8}\nu + \tfrac{17}{24}\nu^2$ | ❌ $-2.112$ |
| Model 5.3, with the carried field fed back (below) | ✅ general relativity's | ✅ $-2.784$ |

The model was worked out here from the missing part's own energy, in three pieces. The total agrees term by term with
the published Hamiltonian of Wilson and Mathews' approximation. The difference vanishes for a light body round a heavy
one, as it must, because one body's space is exactly a rescaled flat space. For equal masses it is about a quarter of
the coefficient. Space from the flow alone is model 5.B, and it is not kept.

**The waves' timing.** Without the missing part the orbit at a given frequency is a little tighter, so the waves
carry energy away a little more slowly. Over a neutron-star binary's last minutes in a detector's band, from 10 Hz in
the waves to the innermost stable orbit, space built from the flow alone makes about 2.5 more orbits than general
relativity does. That is about 5 of the waves' cycles. Detectors follow the phase of such signals to well under one
cycle. So space from the flow alone would very likely be ruled out by the signals already seen, although that
estimate takes the waves' own source to be general relativity's and starts lower than the observed signals do.
[The Waves at the Second Order](the-waves-at-the-second-order.md) builds that source from the model.

**The field the model carries has the missing part.** The waves of [Carrying the Waves](carrying-the-waves.md) are carried as a field, and
near the bodies that field is not only waves. Its source is the bodies' motion and the stress between their fields,
which is the same source as the missing part's. Solved for two bodies, the field near them matches general
relativity's missing part, worked out in closed form, to about 1 part in 10,000 at every point checked.

**Fed back.** So the field is now fed into the space the bodies move in, as model 5.3. The bodies feel the energy of
the field's part near them, worked out from the field's source for any positions and speeds. The pull reduces to a
known shape and three numbers, which the model finds by integrating over the field. They come out as the values that
turn Wilson and Mathews' approximation into general relativity, to 1 part in 10⁷. Two bodies were then moved step by
step with it:

| At the second order beyond Newton | General relativity | 5.B The flow alone | 5.3 The flow with the field fed back |
| --- | --- | --- | --- |
| A circle's energy, $e_2$, for equal masses | $-2.784$ | $-2.112$ | $-2.784$ |
| The turning of an orbit of eccentricity 0.3, equal masses, its part at this order | 7.12706 | 6.80144 | 7.12706 |

The real test is the three numbers. They are found by integrating over the field, and they come out as the values
that general relativity needs. One of them, which a circle does not feel, comes out right too, so the feedback is
tested beyond circles. Once the numbers are right, the bodies' motion follows: the turning of the orbit is
general relativity's to better than 1 part in 10⁹ of itself, which shows that the motion is computed correctly. The
column for the flow alone uses Wilson and Mathews' terms, taken from the literature, as the ones space without the
field's part gives. Solving for two bodies on a circle, below, confirms that it does.

The player below shows the turning. Two bodies of 10 solar masses each go round each other on an orbit of
eccentricity 0.3, coming within 450 km of each other and going out to 840 km, deep enough in their field for
the second order to show. Three
copies start the same way. One is moved by general relativity (grey, dotted), one by space from the flow alone (red,
model 5.B), and one with the carried field fed back (blue and orange, model 5.3). The orbit turns a little each time
round, by about 60°. The copy moved with the field fed back stays on general relativity's, to a millionth of a
radian after 20 orbits. The copy moved by the flow alone turns more slowly and falls behind, by about 37° after 20
orbits.

<iframe src="../../viewer/index.html?player&run=../runs/secondOrderPlayer/secondOrderPlayer.full.json" width="100%" height="560" loading="lazy" title="An eccentric orbit at the second order: the flow alone, the field fed back, and general relativity"></iframe>

*Press Play: 20 orbits, each earlier one fainter. Blue and orange: the two bodies moved with the carried field fed
back (5.3). Grey, dotted: general relativity, which 5.3's paths cover. Red: the flow alone (5.B). The waves are left out
here, so the orbit keeps its size and only its turning shows. The results are the same when the step is halved.*
[Open full screen](../../viewer/index.html?run=../runs/secondOrderPlayer/secondOrderPlayer.full.json){ target=_blank }

**The flow at this order.** The flow's own terms at this order are not new rules. At the first order the model's
rules are Einstein's equations, written in the time kept by clocks falling with space and split by job:
- the ball law fixes how the flow spreads;
- the momentum constraint fixes how it swirls;
- the Hamiltonian constraint fixes space's scale.

At the second order they are the same equations, one order further, with the carried field as the part of space the
flow cannot make. For a body in a tide, general relativity's own metric meets these equations at that order. Worked
through there, they show two things that were not obvious:
- **The flow at this order is not built from products of the potentials, as at the first order.** It needs Poisson's
  equation, solved with the flow's own stress as its source.
- **It needs the carried field.** The field changes the rate of clocks, through the ball law, and so the flow. A
  quarter of the flow's correction near a body in a tide comes that way.

Without the carried field, the equations that remain cannot supply the field's part, so they should give Wilson and
Mathews' approximation.

**Two bodies on a circle, solved.** That was then checked by solving for two bodies on a circle directly. The quantity
compared is each body's clock: the time it keeps for each unit of the time in which the orbit turns, at a given
frequency. Unlike the energy, it needs no Hamiltonian, and it is what the model reads most directly.

The bodies were smeared into small balls, and every field was averaged over each ball. That is how the model moves a
body, with the space round it averaged. The balls were then shrunk towards points through several sizes. The orbit's
frequency came from the bodies' own averaged motion, and the energy was rebuilt from the clocks by the first law of
binary mechanics:

| Two equal masses, at the second order beyond Newton | Each body's clock, its term in $x^3$ | $e_2$ |
| --- | --- | --- |
| General relativity | $-1.04395$ | $-2.78385$ |
| Model 5.3, with the carried field, solved | $-1.04394$ | $-2.78382$ |
| Wilson and Mathews' approximation | $-0.79199$ | $-2.11198$ |
| Model 5.B, space from its flow alone, solved | $-0.79199$ | $-2.11198$ |

For masses of 1.4 and 0.35, both bodies' clocks match too, to 1 part in 10,000 or better. So without the carried field
the model's equations give Wilson and Mathews' approximation, as argued, and with it they give general relativity's.
The model's way of reading a body, as the space round it averaged, also gives at this order what general relativity's
own way of handling point bodies gives, for the clocks and for the motion.

The waves' own source at this order, which the field's energy and stress also enter, is
[the next page's](the-waves-at-the-second-order.md) subject.

??? derivation "The second order, in more detail"
    At the second order, general relativity's space near the bodies gains $4\hat W_{ij}/c^4$, where
    $\nabla^2\hat W_{ij} = -4\pi G\sigma_{ij} - \partial_iU\,\partial_jU$ for bodies at rest, $\sigma_{ij}$ being the
    bodies' momentum flux. The part of it that no change of coordinates or rescaling removes is measured by the
    Cotton–York tensor. In the model's slicing, for a body in another's tide, that tensor is 3.52 for this term (in
    units of the body's mass and the tide), and it is zero in a uniform field, as the equivalence principle requires.

    The carried field $\psi_{ij}$, with $h_{ij} = (4G/c^4)\psi_{ij}$, has the source $\sum mv_iv_j$ plus the cross
    stress $(\mathbf g_1\mathbf g_2 + \mathbf g_2\mathbf g_1 - \delta\,\mathbf g_1\cdot\mathbf g_2)/4\pi G$. Near the
    bodies it solves Poisson's equation, and $G\psi_{ij} = \hat W_{ij} - \tfrac12\delta_{ij}\hat W_{kk}$ exactly. The
    $\delta_{ij}$ term is a rescaling. The two-body cross term of $\hat W$ has a closed form,
    $-G^2m_1m_2(\partial_{1i}\partial_{2j} + \partial_{1j}\partial_{2i})\ln(r_1 + r_2 + r_{12})$, with the derivatives
    taken with respect to the bodies' positions. The field, solved mode by mode from smeared bodies and taken to point
    bodies, matches it to between $3\times10^{-5}$ and $1\times10^{-4}$.

    Without this part, the energy left out is the transverse-traceless (TT) part's. With its field equation solved and
    put back, it is

    $$
    H_{\rm TT} = -\frac{4\pi G}{c^4}\int\!\frac{d^3k}{(2\pi)^3}\,\frac{S^*\,\Pi\,S}{k^2}, \qquad
    S_{ij} = \sum mv_iv_j\,\delta + \frac{\partial_iU\,\partial_jU}{4\pi G},
    $$

    with $\Pi$ the TT projector. Each body's own stress drops out. On a circle,
    $-H_{\rm TT} = \mu c^2x^3\left(\tfrac54\nu + \tfrac38\nu^2\right)$: $\tfrac38\nu^2$ from the bodies' momentum fluxes
    against each other, $\tfrac34\nu$ from each against the stress, and $\tfrac12\nu$ from the stress against itself.
    At a given frequency the energy changes by $\delta H - \Omega\,d\delta H/d\Omega$, so $e_2$ gains
    $\tfrac52\nu + \tfrac34\nu^2$. Damour, Jaranowski and Schäfer (2000) give Wilson and Mathews' Hamiltonian at this
    order, and its difference from general relativity's is the same three terms. The orbit's separation at a given
    frequency changes by $\left(\tfrac38\nu^2 - \tfrac12\nu\right)x^2$, and the quadrupole's flux, which goes as $r^4$,
    by four times that. The orbit counts take the rate of the inspiral, $-F/(dE/dx)$, to the second order, with
    general relativity's flux there. Its coefficient, $-\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2$,
    is the standard one. [The Waves at the Second Order](the-waves-at-the-second-order.md) builds it from the
    model's parts.

    Fed back (model 5.3), the TT field's energy is found for any positions and momenta. In the centre of mass, with
    $G = M = c = 1$, $p$ the first body's momentum over $\mu$ and $n$ along the separation, the bodies' momentum fluxes
    against each other give $-\tfrac{\nu^2}{8r}\left[3p^4 + 2p^2(n\cdot p)^2 + 3(n\cdot p)^4\right]$ from the TT kernel.
    The kernel against the cross stress is, by symmetry, $T_{ij} = (Gm_1m_2/r^2)(\alpha\,\delta_{ij} + \beta\,n_in_j)$,
    which gives $-8\pi\nu(\alpha p^2 + \beta(n\cdot p)^2)/r^2$, and the cross stress against itself gives
    $-4\pi c_0\nu/r^3$. Integrating over the field gives $32\pi\alpha = 3.0000$, $32\pi\beta = -9.0000$ and
    $8\pi c_0 = 1.0000$. With these, the flow's Hamiltonian (Wilson and Mathews') plus the field's equals general
    relativity's (ADM's) term by term, to $1.5\times10^{-7}$. The orbit's turning per radial period,
    $k = K - 1$, matches general relativity's formula $k = (3/j^2)\left[1 + \tfrac54(7 - 2\nu)/j^2 + \tfrac12(5 - 2\nu)E\right]$
    as $j$ grows, and the flow alone matches Wilson and Mathews' (Damour, Jaranowski and Schäfer, eq. 59).

??? derivation "The two bodies on a circle, solved"
    In time kept by clocks falling with space, the model's clock for a body moving at $\mathbf v$ is
    $(d\tau/dT)^2 = 1 - \gamma_{ij}w^iw^j/c^2$, with $\mathbf w = \mathbf v - \mathbf u$ its speed through the
    flow. Changing only the time, from harmonic time $t$ to $T = t + S/c$, shows that this equals general relativity's
    clock at every point, divided by the rate $dT/dt$. On a circle the rate is 1 along each body.

    Without the carried field, space loses $4\hat W^{\rm TT}_{ij}/c^4$, the TT part of $\hat W$, and the clocks'
    rate loses the part $\hat X^{\rm TT}$ that it makes. So at a body the flow alone's clock is ahead of general
    relativity's by $(2\hat W^{\rm TT}_{ij}v^iv^j + 4\hat X^{\rm TT})/c^6$. The bodies' momentum and force change
    with it. All three changes come from one term in the bodies' Lagrangian, $-4\pi G\,Q(S,S)/c^4$, the TT field's
    energy, with $Q(X,Y) = \int d^3k\,X^*\Pi Y/k^2$.

    Each body is a Gaussian ball of width $w$. Each field at the body is averaged over the ball, using the ball's own
    potential as the Green's function, which turns each average into one integral over space. This is done at eight
    widths, from 0.04 to 0.008 of the separation. What depends on a body alone is an exact power of $1/w$ and is
    dropped, and the rest is fitted as $c_{-2}/w^2 + c_{-1}/w + c_0 + c_1w + c_2w^2$. The part that stays, $c_0$, is
    compared with Hadamard's finite part for point bodies (Blanchet, Faye and Ponsot, 1998):

    - the potentials at the body, to 1 part in 10⁵;
    - the clock at $c^{-6}$, to 2 parts in 10⁵;
    - the body's momentum and force at $c^{-4}$, to 4 parts in 10⁴ of their values.

    No logarithm of $w$ appears.

    On a circle each body's momentum turns rigidly, so $F_x + \Omega P_y = 0$. At this order the centre of mass sits
    $0.288\gamma^2$ of the separation away from where Newton's split puts it, for masses of 1.4 and 0.35. So the two
    bodies' conditions are solved together. The clock and the motion were found at three speeds, so that their change
    with the speed is known, and the clock was re-expanded in $x = (GM\Omega/c^3)^{2/3}$.

    The first law of binary mechanics (Le Tiec, Blanchet and Whiting, 2012), $M - 2\Omega J = m_1z_1 + m_2z_2$, with
    $dE = \Omega\,dJ$, then gives $e_2$ from the clocks. The targets for both theories come from their Hamiltonians
    through the first law. For general relativity they also come from the regularized metric (Blanchet, Detweiler,
    Le Tiec and Whiting, 2010), and the two routes agree exactly. Run on the published values instead of the smeared
    ones, the same assembly gives the targets to rounding.


*The code: engine/second_order.py. The studies: second_order_space.py (the part of space from the field's stress),
second_order_field.py (the carried field against it), second_order_energy.py (a circle's energy without it),
second_order_phasing.py (the timing) and, fed back, second_order_feedback.py, with second_order_player.py for the player; the flow's rule, second_order_flow.py,
second_order_split.py and second_order_flow_rule.py. Two bodies on a circle, solved: second_order_redshift.py (the
clocks' targets), second_order_clock_bodies.py and second_order_clock_smeared.py (the clock without the field),
second_order_clock_whole.py (each body's whole clock), second_order_motion_smeared.py (the motion),
second_order_circle_smeared.py (the clocks on the circle, with the field), second_order_alone_smeared.py (the same
without it) and second_order_cross_self.py (the stress between the bodies' fields acting on itself).*

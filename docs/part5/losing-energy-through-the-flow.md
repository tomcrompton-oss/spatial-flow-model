# Losing Energy Through the Flow

!!! abstract "Key points"
    - In flowing space nothing pushes on the bodies. The waves' pull can be put into the flow instead, which is model 5.1, and everything in the flow then feels it.
    - A binary moved by the model's motion and that flow loses energy at the right rate: the Hulse–Taylor pulsar's orbit shrinks at general relativity's rate.
    - But the pull is Burke and Thorne's formula, taken from general relativity, and one order further an inspiral's timing comes out wrong.

## Where we are

[The last page](where-waves-come-from.md) found the waves a binary sends out. They carry energy away, so the orbit must
lose it. This page asks how a body can lose energy if gravity is only space moving, and nothing pushes on it.

## The reaction, put into the flow

Waves carry energy away, so the orbit must lose it. In general relativity the waves act back on the bodies that make
them. This is called the *radiation reaction*. At its simplest it is a tiny extra gravitational potential, named
after Burke and Thorne, that changes as the orbit turns.

In flowing space nothing pushes on the bodies. They move with their space. But space itself is accelerated by the
potential, in the way a fluid is, and anything in the flow is accelerated with it. So the reaction can be put into
the flow: take the reaction's potential away from the potential that drives the flow, and the flow changes by a
little. Everything in the flow then feels the reaction. **The energy the waves carry off leaves through space's own
motion**, with no force on the bodies. Putting the reaction into the flow in this way is model 5.1. For a light body on a nearly circular orbit round a heavy one, the change is
at most about $6 \times 10^{-7}$ of the flow.

??? derivation "The reaction put into the flow"
    At leading order, general relativity's radiation reaction is the Burke–Thorne potential,

    $$
    \Phi_{RR} = \frac{G}{5c^5}\,x_i x_j\,Q^{(5)}_{ij}
    $$

    where $Q^{(5)}$ is the fifth time derivative of the quadrupole moment.

    In flowing space, space itself accelerates by Bernoulli's equation, $\tfrac12|\mathbf u|^2 - \partial S/\partial t =
    \Phi$, with $\mathbf u = -\nabla S$. Anything moving through a flow without curl then accelerates at $\nabla\Phi$,
    whatever its speed through the space. So take the reaction's potential away from $\Phi$, and the flow changes by a
    little,

    $$
    \delta\mathbf u = -\nabla\delta S, \qquad \frac{\partial\,\delta S}{\partial t} + \mathbf u\cdot\nabla\delta S = \Phi_{RR}
    $$

    and everything in the flow feels $-\nabla\Phi_{RR}$. Round a heavy body, for a light one on a nearly circular orbit,
    the change is one radial profile for every orbit.

    Peters' rate is the standard formula for how fast a circular orbit shrinks as it radiates (Peters, 1964). Peters and
    Mathews gave the matching formulas for the energy and angular momentum that an eccentric orbit loses.

!!! note "Reader's note"
    In this section the reaction's potential is taken from general relativity. It is not derived from the flow. What
    the section shows is that the reaction can be carried by the flow, and that a body moved by that flow then loses
    energy at the right rate. [Carrying the Waves](carrying-the-waves.md), the next page, reads the potential from the
    waves themselves.

The test is a body of 1 solar mass orbiting one of 10 solar masses. It is moved by the corrected flow, using the
model's own step and nothing else. Its loss of energy is compared with the quadrupole formula, and the shrinking of
its orbit is compared with the standard formula for that, which is Peters' rate (Peters, 1964).

| How deep in the field the orbit is ($GM/c^2r$) | Energy lost, against the quadrupole formula | Radius shrinking, against Peters' rate |
| --- | --- | --- |
| 0.004 | +0.60% | +1.31% |
| 0.002 | +0.30% | +0.62% |

Both differences halve when the orbit is twice as wide. That is the size of the first order beyond Newton, and it is
expected: the orbit here is general relativity's, while the two formulas assume Newton's orbit.

## A binary: the Hulse–Taylor pulsar

In 1974 Russell Hulse and Joseph Taylor found a pulsar, PSR B1913+16, in orbit with another neutron star. The two go
round each other every 7.75 hours, and the orbit is slowly shrinking. That shrinking was the first evidence that
gravitational waves carry energy away.

With two bodies of similar mass, each moves with the space round it, averaged over a small sphere. Part 4 showed that
this gives general relativity's motion to the first order beyond Newton
(see [Moving With Its Own Space](../part4/moving-with-its-own-space.md)). The reaction is carried by that flow too,
so each body feels it, whatever the masses. The binary then moves by Part 4's equations plus the reaction:

| Check | Result |
| --- | --- |
| The Hulse–Taylor pulsar: the rate at which the orbit's period shortens | $-2.40225 \times 10^{-12}$, which is **1.0000 ± 0.0001 of general relativity's rate for this orbit**. The observed rate is 0.9983 ± 0.0016 of general relativity's ([Weisberg and Huang, 2016](../references/references.md#measurements)) |
| An eccentric orbit, $e = 0.6$: the energy and angular momentum lost | Within 1.5% and 2.9% of the standard formulas (Peters and Mathews) at $GM/c^2a$ = 0.001 and 0.002. These differences are the size of the first order beyond Newton |
| Circular orbits, with $x = (GM\Omega/c^3)^{2/3}$ from 0.0005 to 0.01: how fast $x$ grows | Peters' rate × $(1 + kx)$, with $k$ between 1.33 and 1.49, and 1.497 as $x$ goes to 0. This motion and this reaction predict 1.5 |

The 0.0001 is how much the result changes when the simulation's step is changed. The motion and the reaction
in this run are both general relativity's own equations. So the run shows that the simulation loses energy at the
right rate. It is not a separate test of the flow. [Carrying the Waves](carrying-the-waves.md), the next page, runs the
pulsar again with the reaction taken from the waves.

In the last row, $x$ is a measure of how deep the orbit is in the field, taken from how fast it turns. To the leading
order it is $GM/c^2r$.

??? derivation "The binary's equations"
    The model's two-body motion is general relativity's first post-Newtonian motion, which is the technical name for the
    first order beyond Newton. Its equations are the Einstein–Infeld–Hoffmann equations, EIH for short
    (see [Moving With Its Own Space](../part4/moving-with-its-own-space.md)). Bernoulli's equation holds for that flow
    too, so a body moving with its space feels $-\nabla\Phi_{RR}$ at itself, whatever the masses. The binary on
    this page moves by EIH plus the reaction.

The binary below spirals in from 150 km apart. It is two neutron stars in their last 0.4 seconds. Beside it is a ring
of free particles in its waves. The ring is really far away along the binary's axis, and its stretching is
exaggerated so that the strain reaches 0.3. The stretching grows and quickens, which is the chirp a detector hears.

<iframe src="../../viewer/index.html?player&run=../runs/binaryWaves/binaryWaves.full.json" width="100%" height="560" loading="lazy" title="A binary's inspiral and a ring in its waves"></iframe>

*This player is an illustration. It is not the run behind the table above. Press Play: two 1.4 solar-mass bodies spiralling in (blue and orange – the same spiral, so until it plays one hides
the other), and a ring of free particles in their waves (green, the strain scaled up). The binary here moves by
Newton plus the reaction; the model's own motion adds general relativity's corrections of the first order beyond Newton.*
[Open full screen](../../viewer/index.html?run=../runs/binaryWaves/binaryWaves.full.json){ target=_blank }


## Where it falls short

Model 5.1 passes the pulsar. It has two weaknesses.

- **The pull is borrowed.** Burke and Thorne's potential is taken from general relativity. The model carries it, but
  does not make it.
- **It is only the leading order.** A detector follows a binary for thousands of orbits, so the rate of an inspiral
  matters one order further, the first order beyond Newton. There, general relativity's rate is not
  $1 + 1.5x$, as in the last row of the table above, but $1 - 2.899x$ for two equal masses. A binary moved by the
  model's motion with this reaction speeds up too slowly:

| How fast a circular orbit's $x$ grows, against Peters' rate, two bodies of 1.4 solar masses | |
| --- | --- |
| General relativity, to the first order beyond Newton | $1 - 2.899x + 4\pi x^{3/2}$ |
| Model 5.1, with Burke and Thorne's reaction | ❌ $1 + 1.497x$ |

Followed from about 830 km apart to about 210 km, the binary makes 10,794.4 orbits, where general relativity makes
11,048.4 to 11,050.3. That is about 254 orbits short. The missing part is the waves' own next order, which
Burke and Thorne's formula does not hold. To get it, the model has to carry the waves themselves, not a formula for
them. That is the next page.

*The code: engine/radiation.py. The studies: flow_reaction.py (a light body round a heavy one), binary_inspiral.py
(the pulsar, the eccentric orbit and the circular orbits' rate), binary_waves.py (the inspiral player) and
wave_field_chirp.py (the rate and the orbit counts with Burke and Thorne's reaction).*

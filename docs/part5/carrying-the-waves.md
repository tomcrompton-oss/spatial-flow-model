# Carrying the Waves

!!! abstract "Key points"
    - The model's own wave equation is solved as it stands, and the waves are carried as a field: model 5.2.
    - Read far away, the field gives the quadrupole formula. Read at the bodies, it gives Burke and Thorne's pull exactly, so the reaction now comes from the waves themselves. The Hulse–Taylor pulsar's orbit shrinks at 1.00002 of general relativity's rate.
    - With the waves' next order carried too, including the tail that the flowing space gives, an inspiral keeps general relativity's timing: 11,052 orbits where general relativity gives 11,048 to 11,050.

## Where we are

[The last page](losing-energy-through-the-flow.md) put the waves' pull into the flow and passed the pulsar. But the
pull was borrowed from general relativity's formula, and one order further the inspiral's timing came out wrong. This
page drops the formulas and carries the waves themselves.

## The waves as a field

Everything so far has used formulas for the waves. The quadrupole formula gave their strength, and Burke and Thorne's
potential gave their pull on the bodies. The model's own wave equation can do both jobs, if it is solved as it stands
instead of being replaced by a formula. The waves are then carried as a field, which is model 5.2. The shape of space is worked out on a
grid, one frequency of the orbit at a time, with the bodies and the stress in the field between them as its source.
The waves are read off far away, and the same field is read again at the bodies to find its pull on them. Nothing
about the waves is put in.

The grid is three-dimensional. The field is split into patterns round the binary, called modes, and each mode is
solved along a line outward from the centre.

- **The waves far away.** For two 1.4 solar-mass bodies on a circle at $x = 0.01$, the carried waves' power is 0.996
  of the quadrupole formula's. The difference shrinks in step with $x$, and for wide orbits it is gone to 1 part in
  10,000. It comes from the binary's size against the wavelength, which is an effect of the next order.
- **Half of the wave comes from the stress in the field.** With that stress left out of the source, the wave is half as
  strong and carries a quarter of the power. So the grid confirms what the source's sum showed in [Where Waves Come From](where-waves-come-from.md).
- **The pull at the bodies.** The part of the field that does work on the bodies is a wave standing round them. The
  grid gives it from the same reading as the waves far away. Taken into the model, it is exactly Burke and Thorne's
  potential for point bodies, and the flow carries it to the bodies as before. So the reaction now comes from the
  waves themselves.
- **The balance.** Over an orbit, the energy and the angular momentum that this pull takes from the bodies equal what
  the waves carry off far away. For an orbit with an eccentricity of 0.6, the two agree to 4 parts in 10,000, and the
  difference halves when the orbit is twice as wide. For the Hulse–Taylor pulsar they agree to 1 part in a million.

The test of the whole chain is the Hulse–Taylor pulsar again. Its two bodies move by the model's own motion, and each
is pulled by the field at itself. The rate at which its period shortens is then **1.00002 of general relativity's
rate**. That agrees with the measured 0.9983 ± 0.0016 as well as general relativity does.

??? derivation "The field, and its pull at the bodies"
    The orbit repeats, so the source is a sum of harmonics, at whole multiples $n\Omega$ of the orbit's frequency.
    Each harmonic of each mode $(\ell, m)$ of the field obeys the wave equation at its own frequency,

    $$
    \nabla^2 h + k^2 h = -\frac{16\pi G}{c^4}\,\tau, \qquad k = \frac{n\Omega}{c}
    $$

    solved outward from the centre with a wave that only leaves at the edge. Far away each mode is
    $C\,h^{(1)}_\ell(kr)$, an outgoing wave of amplitude $C$, and the power the waves carry is a sum over the modes'
    $|C|^2$.

    The part of a field that does work on its source is half the outgoing field less the incoming one. For each mode
    this is $C\,j_\ell(kr)$, a standing wave that is smooth at the centre, with the same $C$. At the leading order
    three parts of the field pull: $A = \bar h^{00}$, with the bodies' mass as its source; $B = \bar h^{0i}$, with
    their momentum; and $D$, the even stretching of $\bar h^{ij}$. A change of the time and space coordinates takes
    $B$ and $D$ into the clocks' rate, and the pull becomes one potential,

    $$
    \Phi = -\frac{c^2}{2}\left[\frac12 A + \frac2c\,\frac{\partial\beta}{\partial t} + \frac{1}{2c^2}\,\mathbf x\cdot\ddot D\cdot\mathbf x\right],
    \qquad B = \nabla\beta
    $$

    For point bodies this is Burke and Thorne's potential exactly. The three parts enter it with weights
    $+\tfrac16$, $-\tfrac53$ and $+\tfrac52$. Only the parts that are trace-free are read. The trace parts, together
    with general relativity's products of them with Newton's potential, amount to a change of coordinates.

    The pulsar's period shortens at $dP/dt = -\tfrac32\,(P/E)\,dE/dt$, where $dE/dt$ is the work the field's pull does
    over an orbit. The field gives $-2.40211\times10^{-12}$, against general relativity's $-2.40206\times10^{-12}$ for
    the same orbit.

## The waves' next order

Everything above is right at the order of the quadrupole formula. The next order matters for the timing of an
inspiral. A detector follows a binary for thousands of orbits, and over that time a small error in the rate adds up to
whole orbits.

At the first order beyond Newton, general relativity's waves gain three new pieces. The carried field gives each of
them.

- **The odd harmonics.** When the two masses differ, the waves have parts at once and at three times the orbit's
  frequency, as well as at twice it. They come from finer detail in the source than the quadrupole formula uses. The
  field carries them from the same source as before, and their power is general relativity's share.
- **The main wave's correction.** The wave at twice the orbit's frequency is corrected by the bodies' own energies, by
  their momentum, and by the orbit's size at the first order beyond Newton. With the bodies' source written to that
  order, and the model's own orbit, the field gives general relativity's correction to 1 part in a million, for three
  different mass ratios.
- **The tail.** On its way out, the wave crosses the binary's own field and is scattered by it, which adds a little to
  its power. In the model the wave crosses the flowing space round the binary. That flowing space gives general
  relativity's tail to 8 parts in 10,000. Half of it comes from the flow carrying the wave along. Without that, only
  half is left.

At this order the model's space near the bodies is general relativity's, and so is its motion. So the first two pieces
could not have come out differently. They show that the field carries the waves correctly, not that the model agrees
with general relativity where it might not have. The tail is the model's own, since it comes from the flow far from
the bodies. The first place where the model could differ from general relativity is the order after this one, which
[The Second Order](the-second-order.md) takes up.

**The inspiral.** With these waves, a binary that moves by the model's own motion loses energy at the rate the waves
carry it away. Its orbit then shrinks as general relativity's does:

| How fast a circular orbit's $x$ grows, against Peters' rate | Two bodies of 1.4 solar masses | 1.4 and 0.35 solar masses |
| --- | --- | --- |
| General relativity, to this order | $1 - 2.899x + 4\pi x^{3/2}$ | $1 - 2.651x + 4\pi x^{3/2}$ |
| Model 5.2, with the carried waves | ✅ $1 - 2.903x$, with the tail | ✅ $1 - 2.655x$, with the tail |
| Model 5.1, with the quadrupole formula's reaction | ❌ $1 + 1.497x$ | ❌ $1 + 1.677x$ |

The terms in $x$ are found from orbits with $x$ from 0.0005 to 0.002, after the tail is taken away. They change by
less than 1 part in 10⁷ when the step is halved.

Over a whole inspiral, the counts of orbits show the same thing. Two 1.4 solar-mass bodies were followed from
$x = 0.005$ to $x = 0.02$, which is from about 830 km apart to about 210 km:

| Inspiral | Orbits |
| --- | --- |
| Model 5.2, with the carried waves | 11,052.4 |
| General relativity to this order, written in its two usual ways | 11,048.4 and 11,050.3 |
| Model 5.1, with the quadrupole formula's reaction | 10,794.4 |
| Peters' rate alone | 10,902.3 |

With the carried waves, the model's count agrees with general relativity's to 2 to 4 orbits in 11,000. General
relativity's own two ways of writing the rate differ by 2 orbits, because they differ at the order after this one.
With the quadrupole formula's reaction alone, the model falls 254 orbits short. The counts change by 0.3 orbits when
the step is halved.

The player below shows the same difference at the end of an inspiral. Two neutron stars of 1.4 solar masses start
100 km apart and spiral in until they are 40 km apart, which takes them about 59 orbits and 0.44 seconds. The bright
pair moves by the model as it now stands: Part 4's motion, losing energy at the rate the carried waves take it away.
The faint dotted pair starts in step with it but loses energy through Burke and Thorne's formula, as in model 5.1. It
spirals in too fast, and by the time it is 40 km apart it is about two orbits ahead of the bright pair and 3.6 km
closer in. Beside them is a ring of free particles in the bright pair's waves, as on
[Losing Energy Through the Flow](losing-energy-through-the-flow.md).

<iframe src="../../viewer/index.html?player&run=../runs/modelInspiral/modelInspiral.full.json" width="100%" height="560" loading="lazy" title="A binary moving by the model's own rules, beside one moving by model 5.1"></iframe>

*Press Play. Blue and orange: the binary moved by model 5.2. Faint and dotted: the same binary moved by model 5.1,
which starts with it and pulls ahead. Green: a ring of free particles in model 5.2's waves, really far away along the
binary's axis, with the strain scaled up to 0.3 at the end. The ring's strain is the quadrupole formula's, which is
what the carried field gives to its leading order. The times change by about 2 microseconds when the step is
halved.*
[Open full screen](../../viewer/index.html?run=../runs/modelInspiral/modelInspiral.full.json){ target=_blank }

??? derivation "The next order's flux, and the rate of the inspiral"
    For a circular orbit, with $\nu = m_1m_2/M^2$ and $x = (GM\Omega/c^3)^{2/3}$, general relativity's flux to this
    order is

    $$
    \frac{F}{F_N} = 1 + \left(-\frac{1247}{336} - \frac{35}{12}\nu\right)x + 4\pi x^{3/2}, \qquad
    F_N = \frac{32}{5}\frac{c^5}{G}\,\nu^2x^5
    $$

    Each harmonic of the wave is its own part of the flux:

    | Harmonic | Its share of the term in $x$ | What the field carries |
    | --- | --- | --- |
    | once the orbit's frequency | $(1 - 4\nu)\,\tfrac{25}{896}$ | Newton's source, retarded across the orbit |
    | three times | $(1 - 4\nu)\,\tfrac{1215}{896}$ | Newton's source, retarded across the orbit |
    | twice | $-\tfrac{107}{21} + \tfrac{55}{21}\nu$ | the bodies' energy and momentum, and the orbit, to the first order beyond Newton |
    | twice, at $x^{3/2}$ | $4\pi$ | the wave scattered by the binary's mass on its way out |

    The odd harmonics vanish for equal masses, because $1 - 4\nu$ is then zero. The term at twice the frequency comes
    in four parts. The orbit's size for a given frequency gives $-4 + \tfrac43\nu$, the bodies' energies give
    $1 - 5\nu$, the source's size against the wavelength gives $-\tfrac47(1 - 3\nu)$, and the bodies' momentum gives
    $-\tfrac{32}{21}(1 - 3\nu)$. The field gives each part separately.

    The tail comes from the wave's equation in the binary's field. Far out, a wave of frequency $\omega$ there carries
    more power than in flat space, by a factor of about $1 + \pi\epsilon$, with $\epsilon = 2GM\omega/c^3$. At twice
    the orbit's frequency that is $4\pi x^{3/2}$. In the model, the wave's equation is that of the flowing space round
    the binary's mass.

    The orbit's energy, to this order, is $E = -\tfrac12\mu c^2x\left[1 - \left(\tfrac34 + \tfrac{\nu}{12}\right)x\right]$.
    The orbit shrinks at $dx/dt = -F/(dE/dx)$, which gives

    $$
    \frac{dx}{dt} = \frac{64}{5}\frac{c^3\nu}{GM}\,x^5\left[1 - \left(\frac{743}{336} + \frac{11}{4}\nu\right)x + 4\pi x^{3/2}\right]
    $$

    The number of orbits from $x_0$ to $x_1$ is the sum of $\Omega/2\pi$ over that time.


*The code: engine/wave_field.py. The studies: wave_field.py (the waves far away, and half from the stress),
wave_field_reaction.py (the pull at the bodies), wave_field_eccentric.py (the balance on an ellipse, and the pulsar),
wave_field_next.py (the odd harmonics), wave_field_tail.py (the tail), wave_field_pn.py (the main wave's correction),
wave_field_chirp.py (the inspiral, and the orbit counts) and model_inspiral.py (the player of the
inspiral).*

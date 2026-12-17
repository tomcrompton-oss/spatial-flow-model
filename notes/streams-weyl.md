# Two flows at once for bodies held still: what the exact solution says

December 2026. A working note, not a website page. It reports `studies/streams_weyl.py` and its run,
`logs/streamsWeyl/streamsWeyl_2026-12-16_01-17-01/`.

## The question

The two-flows picture of `notes/moving-streams-design.md` writes each body's stream in its own time,
$T_k = t - W_k$. That is the time kept by the clocks that fall from rest far away and end on body $k$. For one body it
is Gullstrand and Painlevé's time, and the space at a fixed moment of that time is flat. The design takes it that each
stream's own time does the same when there are two bodies.

General relativity has an exact solution for two bodies held still, and this note asks what it says on two points.
Is the space of each stream's own time flat, and if not, at what order does it stop being flat? And what does the
solution say about rule L, the field law that joins the two bodies' fields?

## In short

- **Rule L is exact for the clocks of bodies held still.** The logarithms of a still clock's rates add exactly. The
  spaces add to the first order beyond Newton, as rule L says. At the second order they do not, and the term that
  breaks the sum is where the strut that holds the bodies apart enters.
- **Each stream's space is curved at the first order beyond Newton.** That is the first order at which space is
  curved at all, and it is the order the model's corrections reach. The curvature is a fixed share of the tides the
  stream's clocks feel, whatever the bodies' strength, and halfway between the bodies it is larger than the tides.
- **To that order it is the curvature of model 2.2's space, stretched across the flow.** The stretch is built from
  the pair's potential and the stream's own flow. The two differ only at the second order.

So a stream's own time can be used with two bodies, but its space has to be stretched across its flow, as models 2.2
and 3.2 stretch it, and not left flat.

## The exact solution

Bach and Weyl's solution has two masses on an axis, held apart by a strut along the axis between them. In Weyl's
coordinates it reads

$$ds^2 = -e^{2U}dt^2 + e^{-2U}\left[e^{2\gamma}(d\rho^2 + dz^2) + \rho^2 d\phi^2\right].$$

$U$ obeys Laplace's equation in flat space, so the two bodies' potentials simply add, $U = U_0 + U_1$. Each is the
potential of a rod of length $2m_k$ on the axis, which is how a Schwarzschild black hole looks in these coordinates.
$\gamma$ follows from $U$ by line integrals and is quadratic in it, so it is each body's own part and a cross term,
$\gamma = \gamma_{00} + \gamma_{11} + 2\gamma_{01}$.

On the axis outside the pair, $\gamma$ is 0, and the axis is smooth there. Between the bodies the cross term leaves

$$\gamma = \ln\frac{D^2 - (m_0 + m_1)^2}{D^2 - (m_0 - m_1)^2} \approx -\frac{4m_0m_1}{D^2}.$$

That makes a cone round the axis, which is the strut. Its push is $m_0m_1/(D^2 - (m_0 + m_1)^2)$, Newton's pull
between the bodies with their distance shortened by their masses.

The run uses two equal bodies a distance $D$ apart in Weyl's $z$. Their compactness $\epsilon = Gm/(c^2D)$ is
$10^{-6}$, $10^{-5}$, $10^{-4}$, $10^{-3}$ and $10^{-2}$. For equal bodies the two streams are mirror images, so one
is run.

## How a stream's space is measured

A stream's action $W_k$ is found along its rays, the clocks' paths, followed back from the body. The slices
$T_k = $ const have a lapse of exactly 1. Their curvature follows from Gauss's equation,

$$R_{ij} = E_{ij} + B_{ik}B^k{}_j - \theta B_{ij},$$

where $E_{ij}$ is the tide the stream's clocks feel, $B_{ij}$ is how the stream spreads and shears, and $\theta$ is
the trace of $B$. In three dimensions $R_{ij}$ is the whole of the curvature, so the space is flat exactly where it
is zero. For one body $B$ cancels $E$ exactly. The study gives the share of the tide that is left, $|R|/|E|$, and
$R$'s three eigenvalues, at 21 places. They lie on the line through the bodies beyond the stream's own body, and
across that line halfway between the bodies and through each body, from 0.1 D to 4 D out. The study keeps away from
the axis between the bodies, where the strut is.

The model's own space to the first order beyond Newton is model 2.2's, stretched across the flow,
$\delta_{ij} + (2\Phi\,\delta_{ij} - u_iu_j)/c^2$. Here $\Phi$ is the pair's whole potential and $u$ is the stream's
own flow. To that order its curvature is $R_{ij} = -\partial_i\partial_j\Phi + B_{ik}B_{kj} - \theta B_{ij}$, with
Newton's stream. The study works this out at the same places, along the same kind of rays, and compares the two.

The checks hold to rounding, or nearly:

- the spacetime is empty of matter to $10^{-15}$;
- one body alone gives a flat space to $10^{-11}$ of its tides at every compactness, which tests the rays, the
  curvature and the start of the rays together;
- halving the step changes $R$ by $4 \times 10^{-11}$ of itself;
- starting the rays at half the distance from their body changes $R$ by $6 \times 10^{-6}$ of itself at
  $\epsilon = 10^{-2}$, and by $2 \times 10^{-10}$ or less at the smaller compactnesses.

The start of the rays needed care. They start on a small spheroid round their body, five of its masses out, and the
stream has to be known there. Newton's description of it is the body's own inflow with a small term for the other
body's pull. That term turned out to be 2.5 times too small so close to a black hole, and starting with it moved the
results by up to 0.5% at $\epsilon = 10^{-2}$. The study now starts the rays with general relativity's own description
to the first order in the other body's field. It is worked out along the body's own rays from its horizon outwards,
with $W$ the same all over the horizon. That is what rays that end on the body mean for a black hole, just as rays
that end on a point do in Newton's gravity.

## What it says about the field law

- **Clocks.** $U = U_0 + U_1$ exactly. A still clock's rate is $e^U = e^{U_0}e^{U_1}$, so the logarithms of the rates
  add exactly, as rule L has them. For bodies held still, rule L's clocks are exact, and not only right to the first
  order beyond Newton.
- **Spaces.** The factor $e^{-2U}$ in the space adds in the same way, but $\gamma$ does not. Both of $\gamma$'s parts
  are of the second order, so to the first order beyond Newton the spaces add, as rule L says. At the second order
  the cross term breaks the sum. In units of $m_0m_1/D^2$ it is −3.8 halfway between the bodies close to the axis,
  −2.0 at half a separation from the axis, −0.8 at one separation and −0.06 at four. Across the line through either
  body it is between −1.8 and −0.2. It is 0 on the axis outside the pair.
- **The strut.** On the axis between the bodies the whole of $\gamma$ is the cross term, and it is the strut. Two
  bodies cannot be held still in empty space without something to hold them apart, and the cross term is where the
  field records that. The model's field law is not meant to reach the second order, so this costs it nothing now. A
  field law that did reach it would have to supply the cross term. For bodies held still, it could not then avoid the
  strut. Bodies that move are a different problem, which this solution does not answer.

## Each stream's space

**It is curved at the first order beyond Newton.** The share of the tides that is left as curvature does not shrink
as the bodies get weaker. It is the same at every compactness from $10^{-6}$ to $10^{-2}$, and at $10^{-6}$ it
matches Newton's first-order value to four decimals at every place. So the space of a stream's own time stops being
flat at the first post-Newtonian order, which is the first order at which space is curved at all.

The share is large. At the first order it is:

| Where | 0.1 D | 0.25 D | 0.5 D | 1 D | 2 D | 4 D |
| --- | --- | --- | --- | --- | --- | --- |
| On the line through the bodies, beyond the stream's own body | 0.10 | 0.22 | 0.33 | 0.41 | 0.40 | 0.31 |
| Across that line, halfway between the bodies | 0.93 | 1.21 | 1.66 | 0.93 | 0.52 | 0.32 |
| Across that line, through the stream's own body | 0.12 | 0.28 | 0.53 | 0.68 | 0.49 | |
| Across that line, through the other body | | 0.94 | 0.97 | 0.84 | 0.52 | |

Halfway between the bodies, half a separation from the axis, the space is curved by more than the tides themselves.

**Close to its own body,** the curvature is that of a stream whose clocks arrive faster than the escape speed. They
have fallen through the other body's potential as well, so near body $k$ they carry an extra energy of
$\Phi_{\rm other}$ for each unit of mass. For such a stream the space across the flow is curved by
$R = -2\Phi_{\rm other}/r^2$, and along the flow it is not curved at all. The space is a cone, with a little more
room round the body than its radius allows. At 0.1 D from the body, across the line, the two eigenvalues across the
flow are −201 and −198 in units of $\epsilon/D^3$, against −199 from that formula. The tides grow as $1/r^3$, so the
share falls in proportion to the distance, and close to the body the space is nearly flat by that measure.

**Far away,** the share fades only slowly, as about the inverse square root of the distance. At Newton's first order
it is 0.22 of the tides at 8 D, 0.15 at 16 D, 0.10 at 32 D and 0.07 at 64 D, on the line beyond the body and across
it alike. A likely reason is this. Seen from far away, the pair is one body at its centre, but each stream's clocks
end on their own body, half a separation from that centre. So they carry some angular momentum about the centre, and
a stream that carries angular momentum is not the one whose space is flat. That part of the stream gives a share
that falls as $(D/r)^{1/2}$.

## The order, against the model's

**To the first order, the stream's space is model 2.2's.** At every place, the curvature of a stream's space divided
by $\epsilon$ tends to the curvature of model 2.2's space, stretched across the stream's own flow by the pair's
potential. The two differ by $\epsilon$ times a number between 0.37 and 15, largest close to the bodies. Fitted over
the five compactnesses, the difference goes as $\epsilon^{0.99}$ to $\epsilon^{1.00}$. So the curvatures themselves
differ only at $\epsilon^2$, the second order beyond Newton.

**So the premise fails at the order that matters.** The model's corrections reach the first order beyond Newton and
stop there: the design note's table of the pieces of the field ends with the second order, which neither of its routes
supplies. A stream's own time makes its space flat only for one body. With two, the space of each stream's own time is
curved at the first order, the same order as the corrections themselves. Each stream can still be written in its own
time, with a lapse of exactly 1, but its space must then be stretched across its own flow by the pair's potential, as
models 2.2 and 3.2 stretch it. The correction $\chi$ can move a stream's lapse into its flow, but it cannot make its
space flat.

**What is left is of the second order,** which the model does not claim. Part of it is $\gamma$'s cross term. Leaving
that term out moves a stream's curvature by between 0.09 and 1.8 times $\epsilon$ of itself, while the whole of the
second-order part is between 0.37 and 15 times $\epsilon$. So the strut's term is a modest part of how the exact
stream differs from model 2.2's space. The rest is the second order of the field and of the stream themselves.

## Limits

- The bodies are held still. The solution says nothing about the parts of the field that come from motion, such as
  the moving potentials or the field following its body's acceleration.
- Only equal masses were run. The study runs both streams when the masses differ (`WEYL_RATIO`).
- The two curvatures are compared at the same Weyl coordinates. Weyl's coordinates agree with harmonic ones to the
  first order, and the eigenvalues compared do not depend on the frame, so this cannot change the order found.
- The strut is not physical, but it lies on the axis between the bodies, and the study keeps away from it.

## The run

`logs/streamsWeyl/streamsWeyl_2026-12-16_01-17-01/` holds `summary.log` and `targets.log`. The rays are followed by
fourth-order Runge–Kutta, each step 0.002 of the distance to the nearer body, and checked at 0.001. They start 5 of
their body's masses out, checked at 2.5. The run takes about 2 minutes on 6 processes. It draws nothing, so it writes
no backgrounds.

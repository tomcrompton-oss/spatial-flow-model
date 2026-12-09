# Each Body in the Others' Flow

!!! abstract "Key points"
    - Moving each body in the other bodies' flow, with its own left out (model 4.A), fails: an equal-mass binary's orbit turns 17% too fast.
    - Curving space (model 4.B) makes every error bigger.
    - What is missing is a body's own field changing how the other's acts on it.

[One potential](../part3/one-potential.md) moves a light body, the Moon, with the space it is in. A body with a field
of its own sits at the centre of its own flow, where that flow is infinitely fast, so the same rule gives it no
answer. This page tries the simplest way round that, and finds that it fails. The two models here were not kept. Each
has a page of its own in [the Rabbit Holes](../rabbit-holes/discarded-models.md), and this is the short account.

## Model 4.A: leave each body's own flow out

![Two panels of the same pair of bodies. Left, A moves in B's flow: B's flow is drawn solid, A's own flow dashed and left out. Right, B moves in A's flow, its own flow left out](images/othersflow.svg)

*Left, A moves in B's flow, with A's own flow left out. Right, B moves in A's flow, with its own left out.*

Each body moves as a light body would, in the flow that the *other* bodies make. Its own flow is left out. For two
bodies, each moves in the other's flow, carried with it. Seen from the other body, that is the one-body flow of
Part 1.

**Why try it.** It is the natural first rule. It avoids the infinite speed at a body's own centre with no new
mathematics. And when one body is very light it is exactly Part 1's model, which is exact general relativity.

One potential can't be used for this, because it is one flow for the whole plane and no part of it belongs to one
body. So the model uses a flow built from each body's own, carried with it, with the other bodies' tides added.
[Bodies in Each Other's Flow](../rabbit-holes/bodies-in-each-others-flow.md) describes that flow. It has a cost of its
own: the Moon, moving in it for 90 days, turns only about half as much as it should ($k = +0.45$).

## Why it fails

It fails three tests, and each gets worse as the two masses become alike.

- **A binary's orbit turning.** General relativity's orbit of two bodies doesn't close: its closest point moves round
  a little each orbit, at a rate that is the same for any two masses with the same total
  ([Robertson, 1938](../references/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against)).
  Binary pulsars measure it precisely ([Kramer and others, 2021](../references/references.md#measurements)).
- **The pair's centre.** A pair of bodies doesn't push itself along, so its centre stays put. A binary pulsar whose
  centre accelerated would change its observed period, which the pulsars rule out
  ([Will, 2014](../references/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against)).
- **A pair falling.** A bound pair falls towards the Sun exactly as a single body of its mass does. A difference is
  measured by Nordtvedt's $\eta$, which is 0 in general relativity and (4.4 ± 4.5) × 10⁻⁴ from lunar laser ranging
  ([Williams, Turyshev and Boggs, 2004](../references/references.md#measurements)).

| Test | General relativity | 4.A Bodies in each other's flow | 4.B The same, space curved |
| --- | --- | --- | --- |
| A binary's orbit turning, equal masses | 1 | ❌ 1.166 | ❌ 1.333 |
| The same, mass ratio 0.1 | 1 | ❌ 1.055 | ❌ 1.110 |
| The same, mass ratio 0.01 | 1 | 1.007 | 1.013 |
| The pair's centre, mass ratio 0.1 | stays put | ❌ accelerates at 0.17 m/s² | ❌ 0.18 m/s² |
| Nordtvedt's $\eta$ for a falling pair | 0 | ❌ −0.76 | ❌ −1.56 |

With one body light the model is general relativity, as it has to be. At equal masses the orbit turns 17% too fast.

**Model 4.B: the same, with space curved.** Curving space across the flow cured Part 2's failures and one of Part 3's,
so it was tried here too. It makes every error bigger, and doubles two of them.
[Bodies in Each Other's Flow, Curved](../rabbit-holes/bodies-in-each-others-flow-curved.md) has the account.

## Why: each field needs the other

General relativity's equations for two bodies moving each other, to the first order beyond Newton (Einstein, Infeld
and Hoffmann's), have terms in the product of the two masses. In them, one body's own field changes how the other's
acts on it. They vanish when one body is light, which is why the Moon passed, and they are largest at equal masses.

Moving each body in the others' flow alone leaves them out by design: nothing lets a body's own field act on the
other's. All three tests show it, growing with how alike the masses are.

## Where it stops

The bodies' own flows can't simply be left out. The [next page](moving-with-its-own-space.md) keeps them, and asks how
a body moves in a flow that holds its own.

*The code: studies/carried_bodies.py (the binary and the pair falling); the bodies: engine/carried.py's
CarriedBodies. The runs, the players and the Moon in this flow are on the two Rabbit Holes pages.*

!!! example "Going further"
    - [4.A Bodies in Each Other's Flow](../rabbit-holes/bodies-in-each-others-flow.md): the runs and the players.
    - [4.B Bodies in Each Other's Flow, Curved](../rabbit-holes/bodies-in-each-others-flow-curved.md): the same with space curved.
    - [Each Body Separately](../rabbit-holes/each-body-separately.md): a close relation that fails the same way.

# Two Checks on Every Model

!!! lookout "Lookout"
    Not a path, but a place to see the others from. Two quick checks, on what a model keeps and on whether its space falls at Newton's pull, sort the candidate models before any measurement is simulated.

Two quick checks tell a lot about a candidate model before any measurement is simulated.

1. **Conserved quantities.** A particle in a field that doesn't change with time keeps its energy; in a field the same
   all round a point, its angular momentum; in a field steady in a turning frame, the Jacobi constant. Does the model
   keep them?
2. **The flow against $g$.** Space moving with the flow should speed up at Newton's $g$, so the flow's change along
   itself should be $g$. Is it?

Measured for the models of Part 2 and the [split model](each-body-separately.md):

| Model | Conserved quantities: how far the energy wanders | The flow against $g$: the typical error |
| --- | --- | --- |
| One body | 2 parts in 10⁷ | 3 parts in 10¹² |
| Flows added as vectors | 1 part in 10⁵ | 70% |
| Speed from the potential, along $g$ | 6 parts in 10⁷ to 5 parts in 10⁶ | 17% |
| The potential flow | 1 to 7 parts in 10⁶ | 6 parts in 10¹² |
| Each body carrying its flow (turning) | 1 part in 10⁶ | 8%, and it covers under half the plane |
| Each body separately, any frame rule | 0.2 to 58 times | under 1 part in 10¹¹ |

*(The first column is how far a particle's energy wanders over a run of five orbits, taken to zero step, as a share of the size of general relativity's first correction to that energy. A model that keeps the energy at that order wanders by far less than 1. For the turning flow the quantity is the Jacobi constant. The second column is the typical error in how fast space speeds up, as a share of the bodies' combined pull, round two equal bodies.)*

The two checks pull opposite ways. A model with one flow is one spacetime, $ds^2 = -c^2dt^2 + |d\mathbf x - \mathbf u\,dt|^2$,
and anything following its paths keeps whatever its symmetries say, whatever the flow. So every single-flow model
passes the first check, and the second is what tells them apart: only a flow with no swirl and the escape speed falls
at $g$, which is how [Potential Flow](../part2/potential-flow.md) chooses its flow. The split model has no one flow, so
each body's flow gives that body's $g$ exactly, but there is no spacetime whose energy it keeps.

*The code: studies/conserved_quantities.py, studies/flow_gravity.py; every run logs E, L, J and b as it goes (see
[File Formats](../appendix-a/formats.md)).*

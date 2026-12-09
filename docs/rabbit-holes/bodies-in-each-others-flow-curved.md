# 4.B Bodies in Each Other's Flow, Curved

!!! dead-end "Dead end"
    Model 4.A with space stretched across the flow. It makes every one of 4.A's errors bigger: the same binary turns 33% too fast.

*A model that was not kept. It is introduced in [Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md).*

## The idea

[Bodies in each other's flow](bodies-in-each-others-flow.md), model 4.A, moves each body in the other bodies' flow
through flat space. This model is the same, with space stretched across the flow by $u^2/c^2$, as
[curved space](../part2/curved-space.md), model 2.2, stretches it.

## Why it was worth trying

Parts 2 and 3 both found that a flow in flat space fails and the same flow with space curved passes. Curved space was
the cure for lunar laser ranging, for light past Jupiter and for light past the Sun. So when model 4.A failed a
binary, curving its space was the first thing to try.

## Why it fails

It makes every one of model 4.A's errors bigger. For the orbit's turning and for a falling pair it doubles them.

| Test | Flat space (4.A) | Space curved (4.B) | General relativity |
| --- | --- | --- | --- |
| A binary's orbit turning, equal masses | 1.166 | 1.333 | 1 |
| The same, mass ratio 0.1 | 1.055 | 1.110 | 1 |
| The same, mass ratio 0.01 | 1.007 | 1.013 | 1 |
| The pair's centre, mass ratio 0.1 | accelerates at 0.17 m/s² | 0.18 m/s² | stays put |
| The pair's centre, mass ratio 0.01 | accelerates at 0.07 m/s² | 0.07 m/s² | stays put |
| Nordtvedt's $\eta$ for a falling pair | −0.76 | −1.56 | 0 |

The runs are the same as model 4.A's: a binary followed for 12 orbits and taken to zero step, and a pair of 0.01
solar masses each let fall towards the Sun.

## The reason

Curved space cured the earlier failures because they were errors in how light, or a light body, moves through a flow
that was itself right. Here the flow each body moves in is wrong from the start: it has the other body's field and
none of its own. General relativity's two-body equations have terms in which one body's own field changes how the
other's acts on it, and those terms are missing. Curving space adds a further effect of the other body's field alone,
on top of an answer that was already missing a piece, and the sum moves further from general relativity. That is a reading of the equations. No run separates the two effects.

The lesson is that curved space is not a cure by itself. It is right only on top of the right flow.

## What replaced it

[Moving With Its Own Space](../part4/moving-with-its-own-space.md), model 4.1, which keeps each body's own flow.

*The code: studies/carried_bodies.py with `--curved`; the bodies: engine/carried.py's
`CarriedBodies(..., transverse='source')`.*

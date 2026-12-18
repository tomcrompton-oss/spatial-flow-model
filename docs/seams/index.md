# Seams

!!! abstract "Key points"
    - A flow with no swirl round two bodies must have a seam between their regions.
    - Round two bodies, clocks falling from rest far away pass every place in two families, one falling into each body. The model uses one family on each side of the seam, and changes to the other at the seam.
    - A clock carried across a seam runs on smoothly, and only the falling clocks it is compared with change. With the crossing rule, a path that crosses a seam follows general relativity's path as closely as one that does not.
    - The seam can be put almost anywhere, and moving it changes nothing that can be measured.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md): whose clocks set the time, and what does not depend on the choice.

[Potential Flow](../part2/potential-flow.md) gave each body a region of its own, and a seam where the regions meet.
Across the seam the flow's direction jumps, and something crossing it changes reference frame, as at the
[Hollow Sphere](../part2/hollow-sphere.md)'s boundaries. Every model from here on has seams, so this section stops to
look at them closely before the bodies start to move.

!!! note "Reader's note"
    Everywhere else, flowing space can be pictured directly: space moves, and things move with it or through it. At a
    seam the picture has to give way to something less direct, the choice of whose clocks set the time. If space
    really flowed, a seam would be a place where space is made. This section finds instead that a seam belongs to how
    the clocks are set, and that no measurement could find it. So the flow is a faithful way of describing gravity,
    but not every feature of it is a physical thing. This page gives the whole answer, and the three pages after it
    give the evidence.

## Why there is a seam

Round a single body, space flows down the paths of things falling from rest far away, and every point is on exactly
one such path. Round two bodies, every point is on two: one that ends at the left body, and one that ends at the right,
each falling in the pull of both.

![Left: two families of paths of things falling from rest far away, in the pull of two equal bodies. Blue paths end at the left body, red ones at the right body, and they cross everywhere; at a point P, one blue and one red path pass through, pointing in different directions. Right: the flow following one path at each point. Each body's region is filled by the paths into it, and a dashed seam runs up between the bodies, where the flow switches from one family to the other; between the bodies the flow leaves the seam on both sides](../part2/images/seamwhy.svg)

*Left, the paths of things falling from rest far away into each of two bodies: they cross everywhere. Right, the flow follows one path at each point, and a seam runs where it switches from one family to the other.*

The flow can only go one way at a point, so it has to pick one. Each body's path has its own $S$, the flow's speed
added up along the path from that body out to the point. It grows with distance from the body. The flow takes the
path with the smaller $S$. That keeps each body in a region of its own, filled by the paths that run into it, and the
seam is where the choice changes.

There is no way round it. On the line between two equal bodies, the flow must run towards the left body near the left
body, and towards the right body near the right. By symmetry it can't turn sideways on that line, and it can't slow to
a stop, because its speed has to be the escape speed, $\sqrt{2GM_1/r_1 + 2GM_2/r_2}$, which is never zero. So
somewhere it must reverse, all at once. A flow with no swirl and the right speed round two bodies has a seam.

## What a seam is

Each of those paths is also the path of a clock let go from rest far away. So round two bodies there are two families
of falling clocks, one falling into each body, and both pass every place. The model's time is the time that falling
clocks keep, and the flow is the velocity at which they pass clocks held still. On each side of the seam the model
uses one family, the one falling into that side's body. At the seam it changes to the other.

Nothing physical happens at the seam. A clock carried across it runs on as before. What changes is which family of
falling clocks it is compared with, and the flow changes with it, because the flow is now the other family's velocity.
Read as a flow of space, that change looks like space appearing at the seam. Read as clocks, it is a change from one
set of reference clocks to another, like the change between two observers in special relativity. The rule for
crossing a seam is what that change does to a moving thing's energy and momentum.

## The seam in one picture

The view below shows every seam that two equal bodies can have. Its slider runs through the one free choice in the
flow, a constant added to one body's $S$, and each position of the slider is a different flow for the same two
bodies. As the slider moves from 0 to 100, the seam starts as a single line behind the left body, opens into a closed
curve round it, swings out into an open curve between the bodies, and then closes round the right body.

<iframe src="../viewer/seams.html?player&equal" width="100%" height="600" loading="lazy" title="The seam moved from one body to the other, two equal bodies"></iframe>

*The flow round two equal bodies (arrows) and its seam (dashed), with each body's region shaded. The slider is the
constant as a percentage of its range. Moving the seam turns the arrows that it passes, but it does not change their
length, because the flow's speed is the escape speed whichever body it runs to. The pink dot marks where the seam
crosses the line between the bodies, and the button puts the seam back where the simulation has it.*
[Open full screen](../viewer/seams.html?equal){ target=_blank }

## In brief

| Question | Answer |
| --- | --- |
| Why is there a seam? | Every point is on two paths of things falling from rest far away, one into each body. The flow must follow one, and can't turn round smoothly between the bodies |
| What happens to something that crosses it? ([Crossing a Seam](crossing.md)) | It keeps its energy, and the part of its momentum at right angles to the flow's jump. To first order that keeps its velocity, and paths match general relativity's to a few parts in 10⁸. Without the rule, light kinks by up to 10⁻² radians and particles by up to 0.3 radians |
| Where can it be? ([Where a Seam Can Be](where.md)) | Anywhere that the two bodies' $S$ differ by a constant. The simulation's constant puts it through the point where $g = 0$. It can be moved until it closes round either body, at any size down to nothing, and a closed seam has a tail behind its body |
| Does moving it cost anything? | Moving it 23,000 km changes each path by tens of metres in a million kilometres. Closing it round a body costs about a kilometre in 1.4 million in Part 2's model, through a shortcut in that model, not through the seam. With the flow corrected, light follows general relativity's path wherever the seam is |
| What is it? ([What a Seam Means](meaning.md)) | A fold in the flow's time, where the model hands over from one body's falling clocks to the other's. The space it appears to make is bookkeeping: with both bodies' flows kept everywhere as streams, none is made there |
| How does the flow change across it? | It keeps its speed and is mirrored in the seam, as a velocity changes between frames in special relativity |
| What does it need of space? | Space stretched across the flow, as model 2.2 stretches it. Without the stretch, rulers held still would see the seam. With Part 1's flat space round one body, that requirement fixes the stretch |
| Is the flow physical? | Its speed, and its swirl round a spinning body, are physical. Its direction and its seams belong to the choice of clocks |

*The code: web/seams.html (the view on this page, which follows each body's paths itself), and
studies/seam_sweep.py (the values at which the seam closes, which the view gives). Each page of this section lists
its own.*

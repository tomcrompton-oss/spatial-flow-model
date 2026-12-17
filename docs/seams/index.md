# Seams

!!! abstract "Key points"
    - A flow with no swirl round two bodies must have a seam between their regions.
    - The seam can be put almost anywhere. It can lie between the bodies, or close round either of them at any size.
    - With the crossing rule, a path that crosses a seam follows general relativity's path as closely as one that does not.
    - A seam is a fold in how the flow's time is kept. Moving it changes nothing that can be measured.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md): whose clocks set the time, and what does not depend on the choice.

[Potential Flow](../part2/potential-flow.md) gave each body a region of its own, and a seam where the regions meet.
Across the seam the flow's direction jumps, and something crossing it changes reference frame, as at the
[Hollow Sphere](../part2/hollow-sphere.md)'s boundaries. Every model from here on has seams, so this section stops to
look at them closely before the bodies start to move.

!!! note "Reader's note"
    This is conceptually the hardest part of the whole flow model. Everywhere else, flowing space can be
    pictured directly: space moves, and things move with it or through it. At a seam the picture has to give way to
    something less intuitive, the choice of whose clocks set the time. It is also the part that matters most for what
    the model says about the real world. If space really flows, a seam would be a place where space is created. This
    section finds instead that a seam is a feature of how the clocks are set, with no effect that any measurement could
    find. That shapes how the rest of the model should be read: the flow is a faithful way of describing gravity, but
    not every feature of it is a physical thing. It is worth taking this section slowly, and coming back to it.

Some of the comparisons here use the curved space of [Curved Space](../part2/curved-space.md). With it, for light, the
model *is* general relativity to the first order beyond Newton, only with its clocks set differently. So a path's shape
in space should be general relativity's to that order, seam or no seam. That makes it the sharpest test of what a seam
does to a path.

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

## The seam in one picture

The view below shows every seam that two equal bodies can have. Its slider runs through the one free choice in the
flow, a constant added to one body's $S$, and each position of the slider is a different flow for the same two
bodies. As the slider moves from 0 to 100, the seam starts as a single line behind the left body, opens into a closed
curve round it, swings out into an open curve between the bodies, and then closes round the right body.
[Where a Seam Can Be](where.md) explains each stage.

<iframe src="../viewer/seams.html?player&equal" width="100%" height="600" loading="lazy" title="The seam moved from one body to the other, two equal bodies"></iframe>

*The flow round two equal bodies (arrows) and its seam (dashed), with each body's region shaded. The slider is the
constant as a percentage of its range. Moving the seam turns the arrows that it passes, but it does not change their
length, because the flow's speed is the escape speed whichever body it runs to. The pink dot marks where the seam
crosses the line between the bodies, and the button puts the seam back where the simulation has it.*
[Open full screen](../viewer/seams.html?equal){ target=_blank }

## What this section covers

| Page | What it answers |
| --- | --- |
| [Where a Seam Can Be](where.md) | Where the simulation puts the seam, how far it can be moved, what a closed seam and its tail are, and what moving it costs |
| [Crossing a Seam](crossing.md) | What happens to light and matter that cross a seam, with the rule and without it |
| [What Makes a Seam](conditions.md) | The conditions a seam must meet, the same rule on boundaries that are not seams, and seams as other observers would draw them |
| [A White Body Beside a Black Body](white-and-black.md) | A seam that space flows through, where the two regions' clocks cannot be made to agree |
| [What a Seam Means](meaning.md) | Whether space is made at a seam, what the seam is, how the flow changes across it, the shape of space either side of it and the stretch it needs, what in the flow is physical, what is known elsewhere, and what is still open |

## In brief

| Question | Answer |
| --- | --- |
| Why is there a seam? | Every point is on two paths of things falling from rest far away, one into each body. The flow must follow one, and can't turn round smoothly between the bodies |
| Where is it? | Where the two bodies' $S$ are equal, up to a constant. The simulation's constant puts it through the point where $g = 0$ |
| Could it be elsewhere? | Yes: any constant works, and moving it 23,000 km changes each path by tens of metres in a million kilometres |
| How far can it be moved? | Until it closes round one body, at any size down to nothing. A closed seam has a tail behind its body, a second seam with the same crossing rule |
| Does moving it far cost anything? | In Part 2's model, yes. Light passing a body that sits in the other body's flow is out by about a kilometre in 1.4 million. The cause is a shortcut in that model, not the seam |
| What happens crossing it? | The crosser keeps its energy and the part of its momentum at right angles to the flow's jump. To first order that keeps its velocity, and paths match general relativity's to a few parts in 10⁸ |
| Without the rule? | Paths kink, light by up to 10⁻² radians and particles by up to 0.3 radians |
| What makes a seam? | With bodies that move, the two regions' times must agree on it, unless the crosser carries general relativity's time across. The rule must use the direction of the flow's jump, and each body must stay in its own region |
| Only at seams? | No: the rule works on any boundary between two ways of setting clocks, under the same conditions |
| A white body beside a black one? | Space flows through their seam and slides along it. The two regions' clocks disagree there by milliseconds, and no seam can make them agree. Paths still match general relativity's, and times do once the static time is carried across. With the bodies moving, carrying general relativity's time across keeps light as near general relativity's as for two black bodies |
| In other frames? | The seam moves with bodies that carry their space. Observers arriving from one direction put seams elsewhere, even round one body |
| What is it? | A fold in the flow's time, where it hands over from one body's observers to the other's. The space it appears to make is bookkeeping, and no conservation law is broken |
| How does the flow change across it? | It keeps its speed and is mirrored in the seam. Its part along the seam stays the same, and its part across the seam reverses, as a velocity changes between frames in special relativity |
| What does it need of space? | Space stretched across the flow, as model 2.2 stretches it. Without the stretch, rulers held still would see the seam. With Part 1's flat space round one body, that requirement fixes the stretch, without taking it from general relativity |
| Is the flow physical? | It is a real velocity, of falling clocks past rulers held still, but which falling clocks stand for space is a choice. Its speed, and its swirl round a spinning body, are physical. Its direction and its seams belong to the choice of clocks |

*The code: web/seams.html (the view on this page, which follows each body's paths itself), and
studies/seam_sweep.py (the values at which the seam closes, which the view gives). Each page of this section lists
its own.*

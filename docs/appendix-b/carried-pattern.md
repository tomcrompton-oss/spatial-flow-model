# 3.A Carried Pattern

!!! dead-end "Dead end"
    A moving body takes the pattern of its flow along, but not the space. A ball let go beside the moving Earth then drifts 575 km sideways, which breaks the oldest rule in mechanics.

*A model that was not kept. It is introduced in [Carrying the Flow](../part3/carrying-the-flow.md).*

## The idea

Part 2 held every body still. When a body moves, something has to happen to its flow. The simplest answer is that the
flow's *pattern* goes with the body. Wherever the Earth is now, space falls straight in towards that place, at the
escape speed, exactly as it does round an Earth at rest. The pattern is taken along. The space itself does not move
with the Earth.

## Why it was worth trying

It needs nothing new. The flow round a body at rest is already known, and this rule only moves its centre. It is how
one would first draw a moving body's flow: the same picture, a little further along.

## Why it fails

It breaks the oldest rule in mechanics: moving at a steady speed changes nothing that can be measured nearby. Someone
standing on the moving Earth should see a ball fall straight down, just as on an Earth at rest.

With only the pattern taken along, they do not. Seen from the Earth, the space round it is not falling straight in.
It is streaming past at the Earth's speed, 29.8 km/s, bent a little towards the Earth as it goes. A ball let go at
rest beside the Earth is carried off by that stream.

![Two panels, each seen from the Earth, which moves up the page at V. Left, the flow's pattern taken along: the space streams down past the Earth, bent in towards it, and a ball let go at rest beside the Earth is thrown forward and over the top. Right, the space carried: from the Earth, space falls straight in from every side, and the ball falls straight down](../part3/images/carrying.svg)

*Seen from the moving Earth. Left, with the flow's pattern taken along, a ball let go beside the Earth is thrown forward and over the top. Right, with the space carried, the ball falls straight down.*

## The tests

The Earth moves at its orbital speed, 29.8 km/s.

| Test | Carried pattern | Expected |
| --- | --- | --- |
| A ball let go 100 km up | drifts up to 575 km sideways in two and a half minutes | falls 100.6 km straight down in 145 s |
| How fast space falls beside the Earth | out by 26–52 m/s² | Newton's $g$ |
| Clocks at rest on the Earth, one pulsing to another | out by 3.7 parts in 10⁹ | agree |

<iframe src="../../viewer/index.html?player&run=../runs/movingBodies/multiBody_moving.full.json" width="100%" height="600" loading="lazy" title="Balls let go beside the moving Earth, with the pattern taken along and with the space carried"></iframe>

*Balls let go at rest one Earth radius above the moving Earth, from eight places round it, seen from the Earth, until
they land. Orange: the flow's pattern taken along. The balls are thrown off, some forward over the top and some away
altogether. Blue (dashed): the space carried with the Earth, model 3.1. Every ball falls straight down and lands
after 35 minutes.*
[Open full screen](../../viewer/index.html?run=../runs/movingBodies/multiBody_moving.full.json){ target=_blank }

## What replaced it

[Carried space](../part3/carrying-the-flow.md), model 3.1. A body carries its space with it, not just the pattern.
The space round the Earth moves at the Earth's velocity plus its fall towards the Earth. Seen from the Earth, that is
exactly the flow round an Earth at rest.

*The code: studies/moving_bodies.py; the flow: `SpecialFlowCalculator(bodies, 2, carried=False)`.*

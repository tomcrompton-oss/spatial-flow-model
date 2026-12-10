# Dark Energy Round a Galaxy

!!! open-passage "Open passage"
    The flow round a body in dark energy, taken to the scale of galaxies. Orbits behave as general relativity says, and no orbit can be steady in the outer part of a galaxy's reach. Three further ideas were tried. The flow that starts from rest is not the flow of the galaxies round us. The space made at the seam cannot be dark matter. With two galaxies, the outward flow can begin at a seam that the model's rule allows, close to where pull and push balance, with one number left to choose.

!!! abstract "Key points"
    - A circular orbit round a galaxy is possible only inside the zero-gravity radius, and is steady only inside 0.63 of it. For the Milky Way that is 770,000 parsecs, where one orbit would take 64 billion years.
    - The simulator's orbits in this flow agree with Newton's gravity with dark energy's push added. An oval orbit turns slowly forward, by the amount a known formula gives.
    - The galaxies near our own are moving out much faster than the flow that starts from rest. They still carry the speed that the Big Bang gave them. Shells of matter thrown out at the Big Bang and slowed by the Local Group's pull fit them well.
    - Round two galaxies the outward flow cannot be the inward flow turned round. Given paths of its own, which run straight out far away, it meets the galaxies' inflow at a seam that the model's rule allows. That seam is within 7% of the surface where pull and push balance, and one number is left to choose, as it is round one body. The simulator runs bodies through this flow and across both of its seams, and they move as Newton's gravity with dark energy's push says.
    - The Milky Way and Andromeda are not at rest. Their closing speed, 109 km/s, asks for two and a half times the mass that the galaxies round them give.
    - If the space made at the seam piled up as it fell in, it would bring a twentieth of the inflow that the Milky Way's halo needs, and it would make every body grow without limit.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Newtonian Gravity](../explanatory-notes/newtonian-gravity.md): orbits, and the speed a circular one needs.
    - [Reading a Flow](../explanatory-notes/reading-a-flow.md): what a flow's speed and direction say.

## The question

[If Space Were Dark Energy](dark-energy-space.md) found the flow round one body in a universe with dark energy,

$$
u^2 = \frac{2GM}{r} + H^2 r^2
$$

It is slowest at the zero-gravity radius $r_0 = (GM/H^2)^{1/3}$, where the body's pull and dark energy's push are
equal. That page settled how the flow can run inward near the body and outward far away. This page asks what the
flow does at the scale where the zero-gravity radius matters, which is the scale of galaxies. For the Milky Way,
taken as one point of 1.3 × 10¹² solar masses, it is 1.2 million parsecs.

There are four parts, and they come out differently.

| | What was asked | What was found |
| --- | --- | --- |
| Orbits | What orbits are possible near the zero-gravity radius? | The model agrees with general relativity |
| The galaxies round us | Is the flow from rest the flow of the nearby galaxies? | No |
| Two galaxies | Where does the outward flow begin round two bodies? | At a seam close to the surface of balance, with one number left to choose |
| Feeding a halo | Could the space made at the seam be dark matter? | No |

## Orbits near the zero-gravity radius

A thing at rest in space is pulled inward at $GM/r^2$ and pushed outward at $H^2r$. For a circular orbit the
speed has to make up the difference:

$$
v^2 = \frac{GM}{r} - H^2 r^2
$$

Close to the galaxy the second term does nothing. Further out it slows the orbit, and at the zero-gravity
radius the speed is zero. Beyond that radius there is no pull to orbit in.

| Distance from the Milky Way | Speed of a circular orbit | With no dark energy | Time for one orbit |
| --- | --- | --- | --- |
| 122,000 parsecs, a tenth of $r_0$ | 214.4 km/s | 214.5 km/s | 3.5 billion years |
| 304,000 parsecs, a quarter of $r_0$ | 134.6 km/s | 135.6 km/s | 13.9 billion years |
| 608,000 parsecs, half of $r_0$ | 89.7 km/s | 95.9 km/s | 41.6 billion years |
| 766,000 parsecs, 0.63 of $r_0$ | 74.0 km/s | 85.4 km/s | 63.6 billion years |

The last row is a limit. A circular orbit is steady only if a small push leaves it close to where it was.
Further out than $r_0/4^{1/3}$, which is 0.63 of the zero-gravity radius, a circular orbit still exists, but it
is balanced like a pencil on its point: the smallest push sends the body away for good or drops it far inward.
This is a known result for a body in a universe with dark energy
([Boonserm and others](https://arxiv.org/abs/1909.06755) give it, after Stuchlík and Hledík). One orbit at that
limit takes 4.6 times the age of the universe, so nothing has ever been round it.

The player shows five bodies in the flow round the Milky Way, followed by the model's simulator for 150 billion
years. The outer dashed circle is the zero-gravity radius and the inner one is the last steady orbit. The arrows
are the flow of space.

<iframe src="../../viewer/index.html?player&run=../runs/darkEnergyRuns/darkEnergyRuns_orbits.full.json" width="100%" height="560" loading="lazy" title="Orbits round a galaxy in dark energy"></iframe>

*Five bodies round the Milky Way, taken as one point, in the real dark energy. Press play.*

| Body | How it starts | What it does |
| --- | --- | --- |
| Blue | On a circle at half of $r_0$ | Stays on it, for three and a half orbits |
| Orange | On a circle at 0.8 of $r_0$, 1% too fast | Spirals out and leaves, passing 3 $r_0$ after 81 billion years |
| Gold | On the same circle, 1% too slow | Drops in to 0.31 of $r_0$, climbs back almost to where it started, and goes round again |
| Green | At rest, at 0.97 of $r_0$ | Falls into the galaxy, taking 37 billion years |
| Purple | At rest, at 1.03 of $r_0$ | Drifts away, passing 3 $r_0$ after 54 billion years |

The two bodies let go at rest show what the zero-gravity radius is: a watershed. They start 6% apart and end on
opposite sides of the universe's future.

Each path was also worked out directly from Newton's gravity with the push $H^2r$ added. The simulator's paths
end within two parts in ten thousand of $r_0$ of those, after as long as 150 billion years. Speeds here are so far
below the speed of light that Newton's gravity with the push is all that general relativity amounts to.

Dark energy also turns an oval orbit slowly round, forward, in the same sense as the turning of Mercury's orbit.
[Kerr, Hauck and Mashhoon](https://arxiv.org/abs/gr-qc/0301057) give the angle for each orbit as
$3\pi\,(a/r_0)^3\sqrt{1-e^2}$, where $a$ is the orbit's half-width and $e$ measures how oval it is. Their formula
is for orbits much smaller than $r_0$. The study measured the turning for three sizes of orbit, with $e = 0.3$.

| The orbit's half-width | Measured turning in one orbit | The formula |
| --- | --- | --- |
| 0.05 of $r_0$ | 0.064° | 0.064° |
| 0.1 of $r_0$ | 0.519° | 0.515° |
| 0.2 of $r_0$ | 4.41° | 4.12° |

They agree for small orbits and part as the orbit grows, as they should. For the Earth round the Sun the formula
gives 8 × 10⁻²² of a radian for each orbit, which could never be seen.

## The galaxies round us

The flow that starts from rest makes a bold claim. Put in one number, the mass of a group of galaxies, and it
gives the speed of space at every distance from the group:

$$
u = H\,(r - r_0)\sqrt{\frac{r + 2r_0}{r}}
$$

It is zero at the zero-gravity radius, inward inside it and outward outside. If small galaxies near a group
simply move with space, this would be their speed.

The Local Group is the place to test it. It is our own galaxy, the Andromeda galaxy and their companions, and
the speeds and distances of the small galaxies just outside it have been measured well.
[Karachentsev and others](https://arxiv.org/abs/0811.4610) list 30 of them, from 0.8 to 2.9 million parsecs from
the Group's centre. They find that the galaxies are at rest, on average, at 0.96 million parsecs, and from that
they work out the Group's mass as 1.9 × 10¹² solar masses.

The study sets four accounts against those 30 galaxies. The figure for each is the typical size of the
difference between a galaxy's measured speed and the account's. The galaxies scatter about any smooth curve by
about 25 km/s, so no account can do better than that.

| Account | Typical miss |
| --- | --- |
| The flow from rest, for 1.9 × 10¹² solar masses | 72 km/s |
| The outward flow, $u^2 = 2GM/r + H^2r^2$, for the same mass | 76 km/s |
| Hubble's law alone, with no Local Group | 46 km/s |
| Shells of matter thrown out at the Big Bang, for the same mass | 31 km/s |

The flow from rest does worse than ignoring the Local Group altogether. This is where it goes wrong:

| Distance, million parsecs | Measured, km/s | The flow from rest | Shells from the Big Bang |
| --- | --- | --- | --- |
| 1.0 | 4 | −41 | 1 |
| 1.5 | 95 | 11 | 69 |
| 2.0 | 94 | 53 | 125 |
| 2.5 | 169 | 91 | 177 |
| 2.8 | 207 | 112 | 206 |

*The measured column is the average over the galaxies within a quarter of a million parsecs of each distance.*

The flow from rest has space at rest at 1.38 million parsecs, and the galaxies are at rest at about 1.0. Beyond
that the galaxies move out about twice as fast as the flow. No choice of mass mends it. The best the flow from
rest can do is a miss of 44 km/s, for a mass of 8 × 10¹⁰ solar masses, which is a twentieth of the
Group's measured mass.

The reason is plain once it is said. The flow from rest is the flow of things that have always been where dark
energy and the Group's pull would leave them. The galaxies have not. They were thrown outward at the Big Bang,
the Group's pull has been slowing them for 13.8 billion years, and they still carry much of that first speed.
The last account in the table is exactly that, and it is the standard one. Each shell of matter starts at the
Big Bang with its own energy, moves under the Group's pull and dark energy's push, and is looked at today. With
Karachentsev's mass its shells are at rest at 0.99 million parsecs, where the galaxies are at rest at 0.96, and
its miss is close to the galaxies' own scatter.

In the flow's terms those shells are neither the seamed flow nor the flow from rest. They are not the flow at
all. They are matter that moves through it. Space flows outward at the escape speed from the mass inside, the
shells were thrown out with less than that, and they have been moving back through space ever since. Shells with
no weight need nothing more than that. [A Halo That Forms](forming-halo.md) gives the shells their weight, and
finds that space can still stay flat, with the clocks running at slightly different rates from place to place.

So the zero-gravity radius and the place where the galaxies are at rest are different things. The first is where
forces balance, 1.38 million parsecs for this mass. The second is where speeds are zero today, 0.96 million
parsecs, and it is still moving outward.

## Two galaxies

The Local Group is not one body. Nearly all its mass is in two galaxies, the Milky Way and Andromeda, 780,000
parsecs apart ([McConnachie](https://arxiv.org/abs/1204.1562)), with Andromeda the heavier by about 55 to 45.
The study holds the two at rest where they are today, shares 1.9 × 10¹² solar masses between them, and adds dark
energy to the model's rule for two bodies, that the squares of the flows add:

$$
u^2 = \frac{2GM_1}{d_1} + \frac{2GM_2}{d_2} + H^2 r^2
$$

Here $d_1$ and $d_2$ are the distances from the two galaxies and $r$ is the distance from their centre of mass.

**The surface where pull and push balance.** Round one body this is a sphere. Round two it is the surface on
which a thing at rest is pulled neither towards the centre of mass nor away from it. That is also where the flow
is slowest along each line out from the centre.

| Direction from the centre of mass | Distance to the surface |
| --- | --- |
| Straight beyond Andromeda | 1.47 million parsecs |
| Across the line through the two galaxies | 1.32 million parsecs |
| Straight beyond the Milky Way | 1.49 million parsecs |
| One body of the whole mass, any direction | 1.38 million parsecs |

The surface is drawn out along the line through the two galaxies, 12% longer than it is wide. It is not a
surface of true balance. A thing at rest on it feels no pull in or out, but it is still pulled sideways, round
towards the nearer galaxy, by up to 12% of dark energy's push there.

There are only three places where a thing at rest feels no pull at all. One is between the galaxies. The other
two are on the line through them, 1.47 million parsecs from the centre of mass beyond Andromeda and 1.49 beyond
the Milky Way.

**Why the flow cannot simply turn round.** Round one body the seam was put on the sphere of balance, and the
flow turned round there: the outward flow ran along the inward flow's paths, in the opposite direction. Round
two bodies that does not work, and the reason is in the model's rule for a seam. The flow may jump at a seam only
in its part across the seam. Its part along the seam has to be the same on both sides. If the flow turned round
on its own paths, the whole flow would jump, so the paths would have to meet the seam squarely.

The earlier study works out the paths of the flow into the two galaxies with dark energy included, on a grid,
and finds the angle at which they cross the surface of balance. They cross it at up to 23 degrees away from
square. The surfaces that those paths do cross squarely are longer and thinner than the surface of balance. The
one that passes through the point of balance beyond Andromeda is 1.03 million parsecs from the centre across
the line through the galaxies, where the surface of balance is at 1.32.

**The outward flow has paths of its own.** The outward flow belongs to the universe, and not to the galaxies.
Far away it runs straight out from the Group, whatever the two galaxies are doing, as the flow round one body
does. So a second study treats the far universe as the model treats a body: as a place that space flows to.
There are then three such places, the two galaxies and the far universe, and each has its own family of paths.
The paths to the far universe are found in the same way as the paths to a galaxy. They start far out, where
they are straight, and are worked inward. This was done twice. The second study works all three families out on
a grid, as the earlier study did. A third study traces each path on its own, which is closer, and the figures
below are its figures.

Between two flows of this kind the seam rule takes a simple form. Each flow has its own $S$, the flow's speed
added up along its path, as on the page [Seams](../seams/index.md). The two flows agree along a surface exactly
where their two sums differ by the same amount all over it. Each such surface is a seam that the rule allows,
and there is one for each value of the difference.

| Direction from the centre of mass | The surface of balance | A seam the rule allows |
| --- | --- | --- |
| Straight beyond Andromeda | 1.47 million parsecs | 1.47 million parsecs |
| Across the line through the two galaxies | 1.32 million parsecs | 1.25 million parsecs |
| Straight beyond the Milky Way | 1.49 million parsecs | 1.49 million parsecs |

*The seam in the last column is the one that passes through the point of balance beyond Andromeda. Beyond the
Milky Way it is 9,000 parsecs further out than the surface of balance, which the rounding hides. The grid put it
at 1.47, 1.25 and 1.51 million parsecs. The grid is rough close to the galaxies, and that moved its seam beyond
the Milky Way by 14,000 parsecs.*

On this seam the flow along it is the same from the two sides to a part in 70,000 of the flow's speed, where the
grid could say only a part in a thousand. The flow does not cross the seam squarely. It is up to 12 degrees off,
and nothing in the rule asks it to be square, now that the two sides have different paths. The seam is within 7%
of the surface of balance everywhere. Its greatest distance from the centre, along the line through the
galaxies, is 21% more than its least, where the surface of balance is 12% longer than it is wide.

The flow's speed on the seam is between 132 and 137 km/s, and it leaves the seam on both sides, so the jump
across it is about 270 km/s. Space is made there at 0.96 of the rate at which it is made on the seam round one
body of the whole mass.

**Which seam.** The rule allows a whole family of seams, and something else has to pick one. Round one body it
was the same. A seam could be put at any radius, and the zero-gravity radius was chosen because the flow is
slowest there. For the seam between two bodies the model makes the matching choice: the seam passes through the
point of balance between them.

The matching choice for the outer seam would be to pass through the point of balance beyond each galaxy. That
is two conditions, and there is only one number to choose. For two equal galaxies both are met, by symmetry.
For two unequal ones they are not quite met.

| The heavier galaxy's share of the mass | The seam through one point misses the other by |
| --- | --- |
| 0.50 | nothing |
| 0.55, the Milky Way and Andromeda | 9,000 parsecs |
| 0.60 | 18,000 parsecs |
| 0.70 | 37,000 parsecs |
| 0.80 | 57,000 parsecs |

For the Milky Way and Andromeda the miss is 9,000 parsecs in 1.48 million, which is 0.6%. So where the outward
flow begins is settled to about that much, and no closer. The model's rule gives the shape of the seam. It does
not give the last number, and the natural way of choosing it cannot be met exactly.

**The seam between the two.** Each galaxy has its own region of inward flow, and the two regions meet at a
seam, as in [The Two Body Problem](../part2/two-body-problem.md). It passes through the point of balance between the galaxies, which is
371,000 parsecs from the Milky Way, a little less than half way. That seam meets the outer one on a ring about
95 degrees round from the direction of Andromeda, 1.23 million parsecs from the centre of mass. Three flows
meet on that ring: Andromeda's, the Milky Way's and the universe's. Dark energy moves the seam between the
galaxies by less than half a degree.

**In the simulator.** The traced paths give the flow's direction smoothly enough for the model's simulator, which
the grid's did not. Space that moves with the traced flow falls at Newton's gravity with the push added, to a
part in 3,000 or better at every one of 3,000 places tried, and to two parts in a million or better at half of
them. So the simulator was given this flow, with its three regions and its two seams. A body that crosses either
seam crosses it by the rule that the model uses at every seam: it keeps its energy and its momentum along the
seam.

The player shows six bodies in this flow, followed for 150 billion years. The Milky Way is on the left and
Andromeda on the right. The closed dashed line is the outer seam, and the dashed line between the galaxies is
the seam where their two inflows meet. The second closed line, just outside the outer seam above and below the
galaxies, is the surface of balance. The arrows are the flow of space.

<iframe src="../../viewer/index.html?player&run=../runs/darkEnergyPairRuns/darkEnergyPairRuns.full.json" width="100%" height="560" loading="lazy" title="Six bodies round two galaxies in dark energy"></iframe>

*Six bodies round the Milky Way and Andromeda, held still, in the real dark energy. Press play.*

| Body | How it starts | What it does |
| --- | --- | --- |
| Blue | At rest beyond Andromeda, at 0.97 of the distance to the seam | Falls into Andromeda, taking 33 billion years |
| Purple | At rest beyond Andromeda, at 1.03 of the distance to the seam | Drifts away, passing 3 million parsecs after 44 billion years |
| Orange | At rest across the line through the galaxies, 1.29 million parsecs out, which is outside the seam and inside the surface of balance | Falls inward through the outer seam after 14 billion years, passes between the galaxies after 89 billion, and goes out through the outer seam on the far side after 131 billion |
| Green | At rest across the line, 1.36 million parsecs out, which is outside both | Drifts away, passing 3 million parsecs after 51 billion years |
| Red | At rest beyond the Milky Way, 1.490 million parsecs out, which is inside the seam and outside the point of balance | Drifts outward through the seam after 13 billion years, and passes 3 million parsecs after 66 billion |
| Gold | Thrown at 250 km/s from beside the Milky Way | Crosses the seam between the galaxies after 2.7 billion years and the outer seam after 6.0 billion, and passes 3 million parsecs after 14 billion |

The orange and red bodies show that the seam is not the watershed. The orange body starts in space that is
flowing outward, and it falls inward all the same. The red body starts in space that is flowing inward, and it
drifts away. What a body at rest does is settled by the pull and the push where it is. The seam is only where the
flow changes from one family of paths to another, and a slow body that crosses it keeps its speed and its
direction.

Each path was also worked out directly from Newton's gravity with the push $H^2r$ added. Five of the
simulator's paths end within 5 parsecs of Newton's, after as much as 66 billion years. The orange body ends
within 1,000 parsecs of Newton's after 150 billion years, at 1.9 million parsecs from the centre. It passes
8,000 parsecs from the point of balance between the galaxies, where the smallest difference between two paths
grows.

**The galaxies are not at rest.** All of this holds the two galaxies still, and they are closing at 109 km/s
([van der Marel and others](https://arxiv.org/abs/1205.6864)). That is not much less than the flow's speed at
the outer seam. Their own motion can be worked out without the flow. Start the two together at the Big Bang,
let them fly apart and fall back under their pull on each other and dark energy's push, and ask that they be
780,000 parsecs apart today. This is the timing argument of Kahn and Woltjer, from 1959, with dark energy added.

| Mass of the two together, in solar masses | Closing speed today | Furthest apart |
| --- | --- | --- |
| 1.9 × 10¹², from the galaxies round the Group | 36 km/s | 0.84 million parsecs, at 10.2 billion years |
| 3.2 × 10¹², van der Marel and others' figure | 71 km/s | 0.94 million parsecs, at 9.1 billion years |
| 4.9 × 10¹² | 109 km/s, as measured | 1.04 million parsecs, at 8.5 billion years |

The measured closing speed asks for two and a half times the mass that the galaxies round the Group give.
Without dark energy the same sum asks for 4.3 × 10¹² solar masses, so dark energy's push raises the answer by
14%. This gap between two ways of weighing the Local Group is well known, and nothing here closes it.

For the seam it means that the figures above are a rough guide. They are for one moment, with the galaxies
held still, and with the smaller of the masses.

## Could the seam feed a halo?

[If Space Piled Up](dense-space.md) found that space falling steadily into a galaxy, with weight, and piling up
as it goes, makes a halo with flat orbit speeds, as dark matter does. It needs a supply of space from outside:
4,000 solar masses a year for the Milky Way.

The seam looks like a supply. Space is made there, and half of it flows inward. Suppose the space made at the
seam has dark energy's density, and that once it is moving inward it piles up as the other page's space does.
Then the inflow is dark energy's density, times the area of the seam, times the speed of the flow there, which
comes to

$$
\frac{3\sqrt3}{2}\,M H \approx 2.6\,M H
$$

where $M$ is all the mass inside the seam. It is the same share of any body's mass each year, 1.5 parts in
10 billion.

| For the Milky Way | Inflow, solar masses a year | The flat orbit speed it would hold |
| --- | --- | --- |
| What the halo needs | 4,038 | 229 km/s |
| From the seam, counting the whole mass, 1.3 × 10¹² solar masses | 193 | 83 km/s |
| From the seam, counting the stars alone, 5.4 × 10¹⁰ solar masses | 8 | 29 km/s |

The seam brings a twentieth of what is needed, and that is with the dark matter it is meant to explain already
counted in the mass. Counting only the stars it brings one part in 500. The halo it would make is also in the
wrong place. Fed by the stars' inflow, the halo adds 0.3% to the mass inside the Sun's orbit and raises the
orbit speed there by 0.3 km/s. It becomes as heavy as the stars only near the seam itself, half a million
parsecs out.

Two more things go wrong.

**There is no steady halo.** The halo adds to the mass inside the seam, and so to the inflow, which makes more
halo. The study looks for an inflow that makes a halo whose seam brings just that inflow. There is none. Whatever
inflow a halo was made by, its seam brings more than one and a half times as much.

**Everything grows.** What falls in adds to the body. If it stays, every body's mass doubles every 4.7 billion
years, and is 7.7 times larger at the end of the universe's age than at the start. The Sun would take in
1.5 × 10⁻¹⁰ of its mass each year, which is 2.4 times the most that the planets' orbits allow
(the limit that [If Space Piled Up](dense-space.md) takes from Saturn's orbit).

The idea also has a fault at its root. It asks space to be one kind of fluid at the seam, where its density
stays the same as it is made, and another kind inside, where its amount is kept as it falls. Nothing in the
model says where it would change over.

## What to make of it

**The flow gives the right orbits.** Near the zero-gravity radius the model's simulator, Newton's gravity with
the push added, and the known results for a body in a universe with dark energy all agree.

**The flow from rest is not what the galaxies are doing.** It is an exact solution, and it describes a universe
that has had for ever to settle. Ours is 13.8 billion years old, and at the scale of the Local Group that is not
long. One orbit at half the zero-gravity radius takes three times as long.

**Two bodies ask a question that one body hides.** Round one body, the place where forces balance, the place
where the flow is slowest and a place where a seam can lie are all the same sphere, and the outward flow is the
inward flow turned round. Round two bodies none of that holds. The outward flow needs paths of its own. With
them, the model's rule allows a seam close to the surface of balance, and leaves one number free. The natural
way to fix that number can be met to 0.6% for the Milky Way and Andromeda, and not exactly.

**The seam is not a source of dark matter.** The supply is too small, the halo is in the wrong place, and the
idea needs space to be two kinds of fluid at once.

## What was not done

- **The flow round galaxies that move.** The two galaxies' own motion was worked out, and the flow was not
  worked out round them as they move. The seams above are for the Milky Way and Andromeda held still.
- **Light across the outer seam.** The traced flow round the two galaxies is part of the study that made the
  player, and the simulator's own two-body flow still does not include dark energy. Only slow bodies were run
  through it. Light was not sent across the outer seam.
- **A seam that moves.** The seam was found for today. [A Halo That Forms](forming-halo.md) follows the place
  where the flow can turn round one body over the whole age of the universe. That was not done for two.
- **Other groups.** The outward flow's paths were taken to be straight far away, as if the Local Group were
  alone. The nearest other groups of galaxies are a few million parsecs away.
- **Galaxies as more than points.** Every galaxy here is a single point. The Milky Way's dark halo reaches a
  good part of the way to the distances in the orbit table.
- **Each galaxy on its own.** The 30 galaxies were set against a flow that is the same in every direction. Their
  directions on the sky, and the pull of other groups nearby, were not used.

!!! example "Going further"
    - [If Space Were Dark Energy](dark-energy-space.md): the flow this page uses, and its seam.
    - [If Space Piled Up](dense-space.md): the halo that a steady inflow of space would make.
    - [Seams](../seams/index.md): the flow's speed added up along a path, and the choice it leaves.
    - [What a Seam Means](../seams/meaning.md): why the flow may jump only across a seam.
    - [Karachentsev and others, The Hubble flow around the Local Group](https://arxiv.org/abs/0811.4610): the 30 galaxies, and the Group's mass from where they are at rest.
    - [Chernin and others](https://arxiv.org/abs/0902.3871): the zero-gravity radius of the Local Group.

*The code: studies/dark_energy_runs.py, part 2, for the orbits and the player. Its runs use the model's
second-order momentum step, with each step a thousandth of a radian of the motion, and agree with the runs at
half that step. studies/dark_energy_checks.py, parts 3, 4 and 5, for the halo, the Local Group and the surface
of balance round two galaxies. The paths of the flow into the two galaxies are found there by the fast marching
method on a grid 10,000 parsecs across each square. With no dark energy that method puts the seam between the
galaxies about one degree from where the simulator's exact two-body flow puts it, and a grid twice as fine gives
the same answers to within a degree. studies/dark_energy_pair.py for the outward flow's own paths, the seams the
rule allows and the two galaxies' motion. It uses the same method on a grid of 5,000 parsecs. Round one body,
where every such seam should be a sphere, its seam is round to 1.5%, and on a grid twice as coarse the seam
round the two galaxies moves by at most 0.5%. The table of misses uses no grid: it is made from integrals along
the line through the galaxies. studies/dark_energy_pair_runs.py for the traced paths, the seam in the table and
the player. It traces 4,096 paths out of each galaxy and 4,096 inward from a circle 30 million parsecs out, by
fourth-order Runge–Kutta steps, into tables with 100 rows for each factor of ten in distance. With tables twice
as fine the seam moves by less than a tenth of a parsec, and with the far circle at 3 million parsecs, where the
grid has its own, by at most 1,500 parsecs. Its bodies use the model's second-order momentum step, with each
step a thousandth of the distance to the nearer galaxy divided by the faster of the body's speed and the flow's.
At half that step the five paths again end within 5 parsecs of Newton's. The orange body's difference does not
shrink steadily with the step: it is 185 parsecs at the full step and 731 at half, and with tables twice as fine
108 and 37. The galaxies' own motion is stepped by a fourth-order Runge–Kutta rule, and steps
half as long give the same closing speed.*

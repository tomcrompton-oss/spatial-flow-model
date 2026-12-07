# Newton's Gravity

!!! abstract "Key points"
    - The **pull** of gravity at a place is how quickly a dropped thing gains speed there. It falls as the square of the distance.
    - The **potential** at a place is the energy it takes to lift a kilogram from there to far away. It falls as the distance.
    - The **escape speed** at a place is the speed a thing needs there to coast away and never fall back. It falls as the square root of the distance.
    - The three are linked, but they are not the same, and one can be large where another is small.
    - This site's model is built on the escape speed.

## The force

Newton's law says that any two masses pull on each other. For masses $M$ and $m$ whose centres are a distance $r$
apart, the force on each is

$$
F = \frac{GMm}{r^2}
$$

Here $G$ is a fixed number, Newton's constant of gravitation. Three things are worth noticing.

- **It falls as the square of the distance.** At twice the distance the force is a quarter as strong, and at ten
  times the distance it is a hundredth.
- **It never reaches zero.** However far apart the masses are, there is still some force.
- **It acts along the line between the centres.** A round body pulls as if all its mass were at its centre.

## The pull: force on each kilogram

The force on a thing is in proportion to the thing's own mass $m$. A heavy thing is pulled harder, but it is also
harder to move, by exactly the same factor. So every dropped thing gains speed at the same rate, whatever it is made
of. That rate is called the *pull* on this site, or the acceleration of gravity, and is written $g$:

$$
g = \frac{GM}{r^2}
$$

At the Earth's surface $g$ is 9.8 metres per second, every second. A dropped stone is moving at 9.8 m/s after one
second, 19.6 m/s after two, and so on. The pull is a property of the place, not of the thing dropped there. It has a
direction as well as a size: it points towards the body.

## The potential: energy for each kilogram

Lifting a thing against gravity takes energy, and a falling thing gets that energy back as speed. The *potential* at
a place, written $\Phi$, keeps account of this. It is the energy that each kilogram has there because of gravity,
counted from zero far away:

$$
\Phi = -\frac{GM}{r}
$$

- **It is negative.** A thing far away has zero, and a thing nearer the body has less than zero, because energy
  would have to be put in to take it back out. The size of the potential is how much energy that is, for each
  kilogram.
- **It falls as the distance, not its square.** At twice the distance the potential is half as deep. So the
  potential reaches much further out than the pull does.
- **It has no direction.** It is a single number at each place, like a height on a map.

The map is a good picture. If the potential is the height of the land, the pull is its slope. Where the land is
steep the pull is strong, and it points downhill. Where the land is level the pull is zero, however high or low
that land is.

The main pages of this site count the potential the other way, as a positive number that is larger nearer a body,
so on those pages $\Phi = GM/r$ ([Mechanics of Spatial Flow](../part1/mechanics/index.md)). It is the same
quantity with its sign changed.

![A curve rising from the Earth's surface towards a dashed line far above, which is potential zero. A ball sits on the curve at two Earth radii. A short blue line touches the curve at the ball: the slope there is the pull. A red arrow from the ball up to the dashed line is the depth there, the potential. A green arrow runs up along the curve away from the ball: the speed needed to climb out from there is the escape speed](images/gravitywell.svg)

*Newton's gravity round the Earth, drawn as a well. At any place, the slope of the well is the pull, the depth of the well is the potential, and the speed needed to climb out is the escape speed.*

## The escape speed

Throw a ball upwards and it comes back. Throw it faster and it goes higher before it comes back. There is a speed
at which it never comes back: it keeps slowing down but never quite stops. That is the *escape speed*.

It follows from the potential. A thing moving at speed $v$ has energy of motion $\tfrac12 v^2$ for each kilogram.
To escape, that must be at least the energy needed to climb out, which is the depth of the potential:

$$
\tfrac12 v^2 = \frac{GM}{r}
\qquad\text{so}\qquad
v_{\text{escape}} = \sqrt{\frac{2GM}{r}}
$$

- **It does not depend on the thing's mass.** A pebble and a spacecraft need the same speed.
- **It does not depend on the direction**, so long as the path misses the ground. Thrown straight up or nearly
  sideways, the same speed is enough.
- **It is the speed of falling in, as well as of climbing out.** A thing dropped from rest very far away arrives
  at each place moving at exactly the escape speed for that place.
- **It falls as the square root of the distance.** At four times the distance it is half as large.

The last of these is why the escape speed reaches so far. The pull and the potential fall away faster.

![Three small graphs against distance from a body's centre, each starting at 1 at the surface. The pull falls as one over the distance squared, and is a quarter at twice the distance. The depth of the potential falls as one over the distance, and is a half at twice the distance. The escape speed falls as one over the square root of the distance, and is 0.71 at twice the distance](images/gravitycurves.svg)

*How each of the three falls with distance. At twice the distance from the centre, the pull is a quarter, the potential is half as deep, and the escape speed is still 71% of what it was.*

## The three side by side

| Place | The pull, $g$ (m/s²) | The potential, $\Phi$ (million joules per kg) | The escape speed (km/s) |
| --- | --- | --- | --- |
| The Earth's surface | 9.8 | −62.6 | 11.2 |
| The Space Station, 400 km up | 8.7 | −58.9 | 10.9 |
| A navigation satellite, 20,200 km up | 0.56 | −15.0 | 5.5 |
| The Moon's distance from the Earth | 0.0027 | −1.04 | 1.44 |
| The Sun's surface | 274 | −191,000 | 618 |
| The Earth's distance from the Sun | 0.0059 | −887 | 42.1 |

*(The first four rows count the Earth's gravity alone, and the last two the Sun's alone.)*

Some things in this table are worth a second look.

- **A strong pull does not mean a deep potential.** The Sun's pull at the Earth's distance is 1,650 times weaker
  than the Earth's pull at its own surface. Yet the escape speed from the Sun there is 42 km/s, nearly four times
  the 11 km/s needed to leave the Earth. The Sun's pull is feeble but it goes on for a very long way, and the
  potential adds up the pull over the whole way out.
- **Astronauts in orbit are not beyond gravity.** At the Space Station the pull is still nine tenths of what it is
  on the ground. The crew float because they and the station are falling together, not because the pull has gone.
- **The pull can be zero where the potential is deep.** At the point between the Earth and the Moon where their
  pulls cancel, a thing feels no pull at all. It is still deep inside both bodies' potentials, and would need a
  good speed to escape. Inside a hollow shell of matter the pull is zero everywhere, and the potential is the same
  everywhere, and not zero. [Hollow Sphere](../part2/hollow-sphere.md) turns on this.

## Orbits

A thing in a circular orbit is moving sideways just fast enough that, as it falls, the ground curves away beneath
it. Its speed is

$$
v_{\text{orbit}} = \sqrt{\frac{GM}{r}}
$$

That is the escape speed divided by $\sqrt 2$, at every distance. So a thing in a circular orbit that gains 41% more
speed escapes. The Earth goes round the Sun at 29.8 km/s, and the escape speed from the Sun at the Earth's distance
is 42.1 km/s.

## More than one body

With two or more bodies, the three quantities combine in three different ways.

- **Pulls add as arrows.** Each body pulls towards itself, and the pulls can work against each other. Between two
  bodies there is a point where they cancel.
- **Potentials add as plain numbers.** Each is negative, so they always deepen each other and never cancel.
- **Escape speeds do not add at all.** The escape speed comes from the total potential, so it is the squares of
  the speeds that add: $v_{\text{escape}}^2 = 2GM_1/r_1 + 2GM_2/r_2$.

For example, at a place where the escape speed from one body alone would be 3 km/s and from another alone 4 km/s,
the escape speed from both together is 5 km/s, not 7.

## Where the site uses this

The site's model is that space falls into a body at the escape speed
([Hypothesis](../part1/hypothesis.md)). In that picture each of the three quantities has a plain meaning.

- **The escape speed is the speed of the flow of space.**
- **The pull is how quickly the flow gains speed** as it goes in ([Newtonian](../part1/mechanics/newtonian.md)).
- **The potential sets how slowly a clock runs** when it is held still, because a clock held still is moving
  through the space that flows past it.

With several bodies the flow's speed is the escape speed from all of them together, by the rule above, and its
direction is the harder question that [Part 2](../part2/two-body-problem.md) is about.

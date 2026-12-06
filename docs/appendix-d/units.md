# Units, Angles and Small Numbers

!!! abstract "Key points"
    - The site uses a few units suited to astronomy: the solar mass, the astronomical unit, the light-second and the Schwarzschild radius.
    - Small angles are given in seconds of arc and their thousandths and millionths.
    - Small differences are often given as "parts in" a power of ten.
    - This page puts each of them on a scale you can picture.

## Powers of ten

Very large and very small numbers are written with powers of ten. $10^6$ is a 1 followed by six noughts, a
million. $10^{-6}$ is one millionth. So $3\times10^{8}$ is 300 million, and $2\times10^{-6}$ is two millionths.

| Written | In words | Prefix |
| --- | --- | --- |
| $10^{-3}$ | a thousandth | milli (m) |
| $10^{-6}$ | a millionth | micro (µ) |
| $10^{-9}$ | a billionth | nano (n) |
| $10^{3}$ | a thousand | kilo (k) |
| $10^{6}$ | a million | mega (M) |

## Mass, distance and speed

| Unit | What it is | Its size |
| --- | --- | --- |
| Solar mass | The mass of the Sun | 2 × 10³⁰ kg, about 333,000 Earths |
| Astronomical unit (AU) | The average distance from the Earth to the Sun | 149.6 million km |
| Light-second | The distance light travels in a second | 299,792 km, about three quarters of the way to the Moon |
| Schwarzschild radius, $r_s$ | The radius of the horizon of a black hole of a given mass, $2GM/c^2$ | 3 km for the Sun's mass, 9 mm for the Earth's |
| $c$ | The speed of light | 299,792 km every second |

Some distances in these units:

- The Moon is 1.3 light-seconds from the Earth.
- The Sun is 499 light-seconds from the Earth, a little over eight minutes for light.
- Many of the site's test runs use two bodies of a solar mass each, 200,000 km apart. That is two thirds of a
  light-second, about half the distance from the Earth to the Moon, and far closer than real stars of that mass
  could be. It is chosen to make the effects of gravity large enough to see.

Distances near a black hole are usually given in Schwarzschild radii, because everything about a black hole scales
with its mass. "At 3 $r_s$" means the same thing for a black hole of any size.

Speeds are often given as a fraction of the speed of light. A flow of space at 0.8% of $c$, which is what the
test bodies above produce between them, is 2,400 km every second.

## Small times

Light crosses distances so fast that small times correspond to useful lengths.

| Time | Light travels |
| --- | --- |
| a millisecond (ms), a thousandth of a second | 300 km |
| a microsecond (µs), a millionth of a second | 300 m |
| a nanosecond (ns), a billionth of a second | 30 cm |

So when a page says two clocks differ by 8 milliseconds, light would cross 2,400 km in that time. And a satellite
navigation receiver that needs positions good to a metre needs times good to about 3 nanoseconds.

## Angles

A full turn is 360 degrees. Astronomers divide the degree further.

| Unit | What it is | How big it looks |
| --- | --- | --- |
| Degree (°) | 1/360 of a full turn | Two full Moons side by side |
| Minute of arc (′) | 1/60 of a degree | About the smallest gap a sharp eye can make out |
| Second of arc, or arcsecond (″) | 1/60 of a minute of arc, so 1/3,600 of a degree | A small coin seen from 4 km |
| Milliarcsecond (mas) | A thousandth of an arcsecond | That coin seen from 4,000 km |
| Microarcsecond (µas) | A millionth of an arcsecond | The thickness of that coin, seen on the Moon from the Earth |

The effects of general relativity in the solar system are in this range. Light grazing the Sun is bent by 1.75
arcseconds. Mercury's orbit turns by 43 arcseconds in a century. The effect of a moving Jupiter on passing light,
which Part 3 tests, is measured in microarcseconds.

The site's formulas and simulations work in *radians*. One radian is the angle at which the arc of a circle is as
long as its radius, about 57.3 degrees. It is convenient because, for a small angle, the angle in radians is
simply the sideways distance divided by the distance away. An arcsecond is about 4.85 × 10⁻⁶ radians, so:

- a path that is turned by 10⁻⁶ radians ends up 1 metre to the side after a thousand kilometres;
- an angle of 10⁻⁸ radians is about 2 milliarcseconds.

## Parts in a power of ten

A difference is often given as a share of the whole. "One part in 10⁸" means one hundred-millionth of the
quantity in question.

| Stated as | For a path a million kilometres long, that is |
| --- | --- |
| 1 part in 10⁶ (one part in a million) | 1 km |
| 1 part in 10⁸ | 10 m |
| 1 part in 10¹⁰ | 10 cm |

So when a page says that light crossing a seam stays within tens of metres of general relativity's path over a
million kilometres, it is saying that the two agree to a few parts in 10⁸. Over the distance from the Earth to the
Sun, one part in 10⁸ is 1.5 km.

For clocks, a part in 10⁹ is about 32 thousandths of a second in a year.

## Strain

Gravitational waves are measured by *strain*: the amount by which a wave stretches a length, as a share of that
length. A strain of 10⁻²¹ changes the length of a detector's 4 km arm by 4 × 10⁻¹⁸ metres, a few thousandths of the
width of a proton ([Part 5](../part5/index.md)).

## Where the site uses this

- **The players** let you choose the unit for their axes: metres, kilometres, astronomical units or light-seconds
  ([Using the Players and the Simulator](../preface/players.md)).
- **Tables** give differences from general relativity in metres or kilometres over a stated path length, or as
  angles.
- **[Orders of Approximation](orders.md)** explains why those differences have the sizes they do.

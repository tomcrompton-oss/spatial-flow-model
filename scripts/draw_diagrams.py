"""
the website's diagrams, each drawn once as a list of shapes and written as an SVG in each of three styles, so a style
can be chosen for the whole site:

  formal     thin black lines on white, serif italic labels: a textbook figure
  sketchy    a hand-drawn look: wobbly doubled pencil strokes, hatched fills, handwritten labels, on off-white paper
  blueprint  light technical lines on a blue grid

the site uses formal (CHOSEN); the other two are kept so a page can be tried in them

run: python3 scripts/draw_diagrams.py [--all] [names]     (writes docs/part1/mechanics/images/<diagram>.svg, and the tests'
                                                    diagrams to docs/part1/tests/images/, the black holes page's to docs/part1/images/)
"""
import math
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', 'part1', 'mechanics', 'images')

CHOSEN = 'formal'     #the site's style (chosen 2026-11-23); --all also writes the others, as <diagram>-<style>.svg

STYLES = {
  'formal': {'bg': '#ffffff', 'edge': '#d0d0d0', 'ink': '#1a1a1a', 'faint': '#b8b8b8', 'fill': '#f4f1ea',
             'u': '#1f63c4', 'w': '#1b8a4f', 'v': '#c4362a', 'grid': None, 'width': 1.4,
             'leaf': '#e3ecd9', 'bark': '#e2d3b8', 'apple': '#c4362a', 'skin': '#f3e1cf', 'sun': '#f6d98a',
             'font': "'STIX Two Text', 'Times New Roman', Times, serif", 'mathfont': "'STIX Two Math', 'Times New Roman', serif",
             'size': 15, 'caps': False},
  'sketchy': {'bg': '#fbf8ef', 'edge': None, 'ink': '#2b2b2b', 'faint': '#9a968c', 'fill': '#e9dfc4',
              'u': '#2f6fd0', 'w': '#2c9a5c', 'v': '#d0453a', 'grid': None, 'width': 1.6,
              'leaf': '#cfe0bf', 'bark': '#d8c3a0', 'apple': '#d0453a', 'skin': '#f0dcc8', 'sun': '#f2cf6b',
              'font': "'Bradley Hand', 'Segoe Print', 'Chalkboard SE', 'Comic Sans MS', cursive",
              'mathfont': "'Bradley Hand', 'Segoe Print', 'Chalkboard SE', 'Comic Sans MS', cursive", 'size': 17, 'caps': False},
  'blueprint': {'bg': '#17467d', 'edge': None, 'ink': '#e9f2ff', 'faint': '#7fa3cf', 'fill': '#1f5591',
                'u': '#7fd4ff', 'w': '#9df0b4', 'v': '#ffd27a', 'grid': '#245a96', 'width': 1.5,
                'leaf': '#1f5591', 'bark': '#1f5591', 'apple': '#ffd27a', 'skin': '#1f5591', 'sun': '#2a6bb0',
                'font': "'Avenir Next Condensed', 'Arial Narrow', 'Helvetica Neue', Arial, sans-serif",
                'mathfont': "'Avenir Next Condensed', 'Helvetica Neue', Arial, sans-serif", 'size': 14, 'caps': True},
}


# --- the shapes: each diagram is a list of these, in its own pixel coordinates (y down) ---------------------------

def line(a, b, colour='ink', dash=False, width=1.0):
  return ('line', a, b, colour, dash, width)

def arrow(a, b, colour='ink', width=2.0, dash=False):
  return ('arrow', a, b, colour, width, dash)

def rect(x, y, w, h, fill=None, dash=False, colour='ink', radius=0):
  return ('rect', x, y, w, h, fill, dash, colour, radius)

def ellipse(cx, cy, rx, ry, fill='ink', angle=0, colour='ink'):
  return ('ellipse', cx, cy, rx, ry, fill, angle, colour)

def text(x, y, s, colour='ink', size=1.0, anchor='start', math_=False, bold=False):
  return ('text', x, y, s, colour, size, anchor, math_, bold)

def poly(points, colour='ink', width=1.0, dash=False):
  """a curve through points, drawn as short straight pieces"""
  return [('poly', points, colour, width, dash)]

def circle_points(cx, cy, r, a0, a1, n=60):
  return [(cx + r*math.cos(a0 + (a1 - a0)*k/n), cy + r*math.sin(a0 + (a1 - a0)*k/n)) for k in range(n + 1)]

def clock(x, y, r=13, hour=None):
  """a clock face: a ring and two hands; with hour, the short hand points at that hour (the long one at twelve)"""
  a = None if hour is None else 2*math.pi*(hour % 12)/12
  hand = (x + r*0.5, y + r*0.2) if a is None else (x + r*0.54*math.sin(a), y - r*0.54*math.cos(a))
  return [ellipse(x, y, r, r, 'ink', 0, 'ink'), ellipse(x, y, r - 1.6, r - 1.6, 'bg', 0, 'bg'),
          line((x, y), (x, y - r*0.7), 'ink', width=1.0), line((x, y), hand, 'ink', width=1.0)]

def near(points, gap):
  """a test for inflow's skip: is (x, y) within gap of any of the points?"""
  return lambda x, y: any(abs(x - px) < gap and abs(y - py) < gap and math.hypot(x - px, y - py) < gap for px, py in points)

def inflow(cx, cy, body, boxes, skip=lambda x, y: False, step=64, length=30, colour='faint'):
  """arrows (faint by default) of space flowing in towards a body at (cx, cy), shorter further out (as 1/sqrt r)"""
  out = []
  (x0, y0, x1, y1) = boxes
  for x in range(x0, x1 + 1, step):
    for y in range(y0, y1 + 1, step):
      dx, dy = cx - x, cy - y
      r = math.hypot(dx, dy)
      if r < body + 40 or skip(x, y):
        continue
      n = min(length*math.sqrt(160/r), 34)
      out.append(arrow((x, y), (x + dx/r*n, y + dy/r*n), colour, 1.0))
  return out

def ant(x, y, heading=0.0, colour='ink', scale=1.7):
  """an ant at (x, y) facing heading (radians, 0 = +x): three body segments, six legs and two feelers"""
  c, s = math.cos(heading), math.sin(heading)
  at = lambda f, g: (x + scale*(f*c - g*s), y + scale*(f*s + g*c))       #f forward, g to the side
  shapes = []
  for f1, g1, f2, g2 in ((-1, 0, -6, -7), (-1, 0, -6, 7), (1, 0, 1, -8), (1, 0, 1, 8), (2, 0, 7, -7), (2, 0, 7, 7)):
    shapes.append(line(at(f1, g1), at(f2, g2), colour, width=0.8))
  for f, rx, ry in ((-7, 5.0, 3.4), (1, 3.0, 2.4), (7, 2.8, 2.6)):
    cx, cy = at(f, 0)
    shapes.append(ellipse(cx, cy, rx*scale, ry*scale, colour, math.degrees(heading), colour))
  for g in (-1.2, 1.2):
    shapes.append(line(at(9, g), at(13, 3*g), colour, width=0.7))
  return shapes


def key(y, items):
  """a row of coloured arrows across the foot of a diagram, each with its symbol and a few words: (x, symbol,
  colour, words)"""
  shapes = []
  for x, sym, col, words in items:
    shapes.append(arrow((x, y - 5), (x + 34, y - 5), col, 2.2))
    shapes.append(text(x + 44, y, sym, col, 1.2, math_=True))
    shapes.append(text(x + 44 + 9.5*len(sym) + 8, y, words, 'ink', 0.9))
  return shapes


def ants():
  """the ants on a sheet of paper: still, then moved - each ant keeps its own w, and is seen moving at u + w"""
  W, H = 760, 340
  shapes = []
  sheet = (230, 160)
  walkers = [((50, 45), (0, 0)), ((70, 112), (55, 0)), ((165, 48), (20, 45))]     #(position on the paper, w)
  u = (62, 36)
  left, ghost = (45, 66), (420, 58)
  right = (ghost[0] + u[0], ghost[1] + u[1])
  shapes.append(text(left[0] + sheet[0]/2, 40, 'The paper still', anchor='middle', bold=True))
  shapes.append(text(right[0] + sheet[0]/2 - 30, 40, 'The paper moved', anchor='middle', bold=True))
  shapes.append(rect(left[0], left[1], *sheet, fill='fill'))
  shapes.append(rect(ghost[0], ghost[1], *sheet, dash=True, colour='faint'))
  shapes.append(rect(right[0], right[1], *sheet, fill='fill'))
  shapes.append(arrow((ghost[0] - 10, ghost[1] + 22), (ghost[0] - 10 + u[0], ghost[1] + 22 + u[1]), 'u', 2.4))
  shapes.append(text(ghost[0] - 14, ghost[1] + 62, 'u', 'u', 1.3, anchor='end', math_=True))
  for (px, py), (wx, wy) in walkers:
    heading = math.atan2(wy, wx) if (wx or wy) else -0.6
    for (ox, oy), moved in ((left, False), (right, True)):
      x, y = ox + px, oy + py
      if moved:
        shapes.append(arrow((x, y), (x + wx + u[0], y + wy + u[1]), 'v', 2.2))
      if wx or wy:
        shapes.append(arrow((x, y), (x + wx, y + wy), 'w', 2.2))
      shapes += ant(x, y, heading)
  shapes += key(305, ((45, 'w', 'w', 'the ant, on the paper'), (290, 'u', 'u', 'the paper'),
                     (450, 'v = u + w', 'v', 'the ant, from outside')))
  return W, H, shapes


def vectors():
  """a particle in a patch of flowing space: u, then w from its tip, and v = u + w"""
  W, H = 760, 330
  shapes = []
  x0, y0, w, h = 40, 40, 330, 250
  shapes.append(rect(x0, y0, w, h, fill='fill', radius=18))
  u = (35, 120)
  for sy, xs in ((x0 + 10, range(75, 330, 60)), (y0 + 122, range(45, 300, 60))):   #the space's flow, the same as u
    for sx in xs:
      shapes.append(arrow((sx, sy), (sx + u[0], sy + u[1]), 'faint', 1.0))
  p = (120, 95)
  wv = (150, -45)
  tip = (p[0] + u[0], p[1] + u[1])
  end = (tip[0] + wv[0], tip[1] + wv[1])
  shapes.append(arrow(p, tip, 'u', 2.6))
  shapes.append(arrow(tip, end, 'w', 2.6))
  shapes.append(arrow(p, end, 'v', 2.6))
  shapes.append(ellipse(p[0], p[1], 6, 6, 'ink'))
  shapes.append(text(p[0] - 30, p[1] - 14, 'particle', 'ink', 0.85, anchor='middle'))
  shapes.append(text(p[0] + u[0]/2 - 16, p[1] + u[1]/2 + 6, 'u', 'u', 1.4, anchor='end', math_=True))
  shapes.append(text(tip[0] + wv[0]/2 + 4, tip[1] + wv[1]/2 + 26, 'w', 'w', 1.4, math_=True))
  shapes.append(text(p[0] + (end[0] - p[0])/2 + 6, p[1] + (end[1] - p[1])/2 - 12, 'v', 'v', 1.4, math_=True))
  lx = 410
  for k, (sym, col, words) in enumerate((('u', 'u', ['the velocity of the space', 'the particle is in']),
                                         ('w', 'w', ["the particle's velocity", 'relative to that space']),
                                         ('v = u + w', 'v', ['its velocity as a distant', 'observer sees it']))):
    y = 85 + k*80
    shapes.append(arrow((lx, y - 5), (lx + 40, y - 5), col, 2.6))
    shapes.append(text(lx + 54, y, sym, col, 1.3, math_=True))
    for n, s in enumerate(words):
      shapes.append(text(lx + 54, y + 22 + n*18, s, 'ink', 0.95))
  return W, H, shapes


def steps():
  """the decomposition of a particle's velocity (v = u + w), and one step of the procedure: 1 to 2 with the space,
  2 to 3 through it"""
  W, H = 760, 340
  shapes = [text(190, 34, 'Decomposition of velocity', anchor='middle', bold=True),
            text(570, 34, 'Incremental steps', anchor='middle', bold=True)]
  p = (150, 120)
  shapes.append(rect(85, 70, 150, 125, fill='fill', dash=True, colour='faint', radius=8))
  shapes.append(text(92, 90, 'its space', 'faint', 0.85))
  u, w = (0, 140), (150, 0)
  shapes += [arrow(p, (p[0] + u[0], p[1] + u[1]), 'u', 2.6), arrow(p, (p[0] + w[0], p[1] + w[1]), 'w', 2.6),
             arrow(p, (p[0] + u[0] + w[0], p[1] + u[1] + w[1]), 'v', 2.6),
             line((p[0] + w[0], p[1]), (p[0] + w[0], p[1] + u[1]), 'faint', dash=True, width=0.8),
             line((p[0], p[1] + u[1]), (p[0] + w[0], p[1] + u[1]), 'faint', dash=True, width=0.8),
             ellipse(p[0], p[1], 6, 6, 'ink'),
             text(p[0] - 12, p[1] + 5, 'p', 'ink', 1.3, anchor='end', math_=True),
             text(p[0] - 10, p[1] + 80, 'u', 'u', 1.4, anchor='end', math_=True),
             text(p[0] + 100, p[1] - 10, 'w', 'w', 1.4, math_=True),
             text(p[0] + 82, p[1] + 66, 'v', 'v', 1.4, math_=True)]
  one, two = (480, 80), (480, 255)
  three = (680, 255)
  shapes += [arrow(one, (two[0], two[1] - 8), 'u', 2.6), arrow(two, (three[0] - 8, three[1]), 'w', 2.6),
             arrow(one, (three[0] - 6, three[1] - 6), 'v', 2.6)]
  for (x, y), n, dx, dy in ((one, '1', -14, 4), (two, '2', -14, 18), (three, '3', 12, 18)):
    shapes += [ellipse(x, y, 6, 6, 'ink'), text(x + dx, y + dy, n, 'ink', 1.0, anchor='middle')]
  shapes += [text(two[0] - 14, (one[1] + two[1])/2 + 6, 'u dt', 'u', 1.3, anchor='end', math_=True),
             text((two[0] + three[0])/2, two[1] + 30, 'w dt', 'w', 1.3, anchor='middle', math_=True),
             text((one[0] + three[0])/2 + 16, (one[1] + three[1])/2 - 8, 'v dt', 'v', 1.3, math_=True)]
  shapes += key(318, ((40, 'u', 'u', 'the space carries it, 1 to 2'), (300, 'w', 'w', 'it moves through the space, 2 to 3'),
                      (590, 'v', 'v', 'the result, 1 to 3')))
  return W, H, shapes


def apple():
  """Newton's apple, to scale, twice. left, Newtonian gravity: the apple at rest 11 m up the tree falls onto the head
  of Newton, sitting with his back to the trunk, at 1 m; faint apples every 0.25 s show it speeding up. right, the
  same in flowing space: space falls at u, and the apple, held still, moves up through it at w = -u"""
  W, H = 900, 500
  ground, m = 462, 30                       #the ground's y, and pixels per metre
  y = lambda h: ground - h*m
  g = 9.82
  t1 = math.sqrt(20/g)
  u = math.sqrt(2*6.6743e-11*5.972e24/(6371000 + 11.0))

  def scene(trunk, before_crown=()):
    """the ground, the tree, Newton and the apple at rest, for a tree at x = trunk; returns them and the apple's x"""
    ax = trunk + 24                         #the apple's line of fall: onto Newton's head
    out = [line((trunk - 150, ground), (trunk + 270, ground), 'ink', width=1.2)]
    for x in range(trunk - 140, trunk + 270, 14):
      out.append(line((x, ground + 1), (x - 8, ground + 9), 'faint', width=0.6))
    out += list(before_crown)
    for (bx, bh), (ex, eh) in (((trunk, 7.6), (trunk - 55, 9.8)), ((trunk, 7.9), (trunk + 55, 10.4)), ((trunk, 9.0), (ax + 14, 11.7))):
      out.append(line((bx, y(bh)), (ex, y(eh)), 'ink', width=1.8))
    out.append(rect(trunk - 13, y(8.0), 26, 8.0*m, fill='bark'))
    for cx, ch, r in ((-60, 10.3, 2.0), (0, 11.6, 2.4), (55, 10.5, 2.0), (-20, 9.4, 1.6), (25, 12.4, 1.6)):
      out.append(ellipse(trunk + cx, y(ch), r*m, r*m, 'leaf', 0, 'leaf'))
    out += [line((ax, y(11.0) - 6), (ax + 3, y(11.6)), 'ink', width=0.9),   #the stalk
            ellipse(ax, y(11), 7, 7, 'apple', 0, 'apple')]
    #Newton, sitting with his back against the trunk, facing away from it, the top of his head at 1 m
    hx = trunk + 18
    out += [line((hx - 1, y(0.08)), (hx + 3, y(0.66)), 'ink', width=2.8),                   #back, against the trunk
            line((hx + 1, y(0.08)), (hx + 23, y(0.42)), 'ink', width=2.8),                  #thigh, knee up
            line((hx + 23, y(0.42)), (hx + 35, y(0.0)), 'ink', width=2.8),                  #shin
            line((hx, y(0.58)), (hx + 19, y(0.40)), 'ink', width=2.2),                      #arm on the knee
            ellipse(ax, y(1.0) + 5, 5, 5, 'ink', 0, 'ink')]
    return out, ax

  shapes = [text(200, 26, 'Newtonian gravity', anchor='middle', bold=True),
            text(680, 26, 'Flowing space', anchor='middle', bold=True)]
  #left: the fall, with where it is every 0.25 s, and the heights
  left, ax = scene(130)
  shapes += left
  shapes.append(line((ax, y(11) + 8), (ax, y(1) - 6), 'faint', dash=True, width=0.8))
  for k in range(2, 6):                     #(0.25 s would hide behind the apple)
    h = 11 - g*(0.25*k)**2/2
    shapes += [('ellipse', ax, y(h), 6, 6, 'faint', 0, 'faint'), text(ax + 12, y(h) + 4, '%.2f s' % (0.25*k), 'faint', 0.75)]
  sx = 395
  shapes.append(line((sx, y(0)), (sx, y(11)), 'ink', width=1.0))
  for h in (0, 1, 11):
    shapes += [line((sx - 5, y(h)), (sx + 5, y(h)), 'ink', width=1.0), text(sx + 10, y(h) + 5, '%d m' % h, 'ink', 0.9)]
  shapes += [line((ax + 12, y(1)), (sx - 8, y(1)), 'faint', dash=True, width=0.8),
             line((ax + 12, y(11)), (sx - 8, y(11)), 'faint', dash=True, width=0.8),
             arrow((sx - 24, y(11) + 4), (sx - 24, y(1) - 2), 'v', 1.6),
             text(sx - 32, y(6), 'falls 10 m', 'v', 0.95, anchor='end'),
             text(sx - 32, y(6) + 18, 'in %.3f s' % t1, 'v', 0.95, anchor='end')]
  #right: space falling at u everywhere (behind the tree), and the apple, held still, moving up through it at -u
  trunk = 610
  field = [arrow((x, yy), (x, yy + 46), 'faint', 1.0) for x in range(trunk - 130, trunk + 271, 52)
           for yy in range(70, ground - 60, 92)]
  right, ax = scene(trunk, field)
  shapes += right
  shapes += [arrow((ax, y(11) + 9), (ax, y(11) + 75), 'u', 2.6), arrow((ax, y(11) - 9), (ax, y(11) - 75), 'w', 2.6),
             text(ax + 10, y(11) + 58, 'u', 'u', 1.3, math_=True), text(ax + 26, y(11) + 58, 'space falling at %.2f km/s' % (u/1e3), 'ink', 0.85),
             text(ax + 10, y(11) - 52, 'w = −u', 'w', 1.3, math_=True), text(ax + 84, y(11) - 52, 'the apple, moving up through it', 'ink', 0.85),
             text(ax + 16, y(11) + 5, 'v = 0', 'v', 1.3, math_=True), text(ax + 74, y(11) + 5, 'so it stays put', 'ink', 0.85)]
  return W, H, shapes

def parallel():
  """space flowing at 0.8c, with a particle moving through it at 0.6c and light at c, both along the flow: seen from
  outside they move at 1.4c and 1.8c"""
  W, H = 760, 330
  c = 190                                   #pixels for c
  x0, y0, w, h = 30, 36, 700, 198
  shapes = [rect(x0, y0, w, h, fill='fill', radius=14), text(x0 + 10, y0 + 18, 'space flowing at 0.8c', 'faint', 0.85)]
  for sy, xs in ((y0 + 30, (230, 480)), (y0 + 102, (480,)), (y0 + 178, (480,))):     #the flow, each arrow the length of u
    for sx in xs:
      shapes.append(arrow((sx, sy), (sx + 0.8*c, sy), 'faint', 1.0))
  for (name, py, wc) in (('particle', y0 + 62, 0.6), ('light', y0 + 140, 1.0)):
    px = 80
    ut, wt = px + 0.8*c, px + 0.8*c + wc*c
    shapes += [arrow((px, py), (ut, py), 'u', 2.6), arrow((ut, py), (wt, py), 'w', 2.6),
               arrow((px, py + 26), (wt, py + 26), 'v', 2.6),
               ellipse(px, py, 6, 6, 'ink'), text(px - 12, py + 5, name, 'ink', 0.85, anchor='end'),
               text((px + ut)/2, py - 9, 'u = 0.8c', 'u', 1.1, anchor='middle', math_=True),
               text((ut + wt)/2, py - 9, 'w = %sc' % ('0.6' if wc < 1 else ''), 'w', 1.1, anchor='middle', math_=True),
               text(wt + 10, py + 31, 'v = %.1fc' % (0.8 + wc), 'v', 1.1, math_=True)]
  shapes += [line((80, 262), (80 + c, 262), 'ink', width=1.0), line((80, 256), (80, 268), 'ink', width=1.0),
             line((80 + c, 256), (80 + c, 268), 'ink', width=1.0), text(80 + c/2, 282, 'c', 'ink', 1.1, anchor='middle', math_=True)]
  shapes += key(312, ((40, 'u', 'u', 'the space'), (200, 'w', 'w', 'through the space: never more than c'),
                      (510, 'v', 'v', 'seen from outside')))
  return W, H, shapes


def regions():
  """light crossing regions of space flowing downwards ever faster (0 to 0.8c): at each crossing the change in the
  flow is added to its velocity through space relativistically, so its w (green) turns upward while staying at c, and
  the path seen from outside (red, v = u + w) curves down"""
  W, H = 760, 440
  n, top, width, gap, shift = 6, 50, 92, 14, 12
  def add(a, b):
    """a seen from space moving at -b: a boosted by b (as engine/flow.py's add), in units of c"""
    bb = b[0]**2 + b[1]**2
    ab = a[0]*b[0] + a[1]*b[1]
    par = (b[0]*ab/bb, b[1]*ab/bb)
    per = (a[0] - par[0], a[1] - par[1])
    k = math.sqrt(1 - bb)
    return tuple((par[i] + b[i] + k*per[i])/(1 + ab) for i in range(2))
  shapes = []
  us = [-0.8*k/(n - 1) for k in range(n)]            #each region's flow, downwards (y up)
  w = (1.0, 0.0)
  x, y = 70.0, 170.0
  pts, marks = [(x, y)], []
  for k in range(n):
    x0 = 40 + k*(width + gap)
    shapes.append(rect(x0, top + k*shift, width, 220, dash=True, colour='faint'))
    if k:
      shapes.append(arrow((x0 + width/2, top + k*shift + 226), (x0 + width/2, top + k*shift + 232 + 60*abs(us[k])), 'u', 1.6))
    if k:
      w = add(w, (0.0, us[k - 1] - us[k]))           #crossing in: the change in the flow, added relativistically
    v = (w[0], w[1] + us[k])
    marks.append(((x, y), w, v))
    t = (x0 + width + gap/2 - x)/v[0] if k < n - 1 else (x0 + width - 20 - x)/v[0]
    x, y = x + v[0]*t, y - v[1]*t
    pts.append((x, y))
  shapes += poly(pts, 'v', 1.4, dash=True)
  L = 62
  for (px, py), w_, v_ in marks:
    shapes += [arrow((px, py), (px + L*w_[0], py - L*w_[1]), 'w', 1.6), ellipse(px, py, 4, 4, 'ink')]
  (px, py), w_, v_ = marks[-1]
  size = math.hypot(*v_)
  shapes.append(arrow((px, py), (px + L*v_[0]/size*1.1, py - L*v_[1]/size*1.1), 'v', 1.8))
  shapes += [text(40, 30, 'space flowing down, faster in each region:', 'ink', 0.85),
             text(40 + width/2, top + 220 + 24, 'still', 'faint', 0.8, anchor='middle'),
             text(40 + 5*(width + gap) + width/2 + 12, top + 5*shift + 232 + 60*0.8 - 4, '0.8c', 'u', 0.85),
             arrow((40, 415), (74, 415), 'u', 1.6), text(84, 420, 'u, the flow', 'ink', 0.85),
             arrow((200, 415), (234, 415), 'w', 1.6), text(244, 420, 'w, through its region: always c', 'ink', 0.85),
             line((460, 415), (494, 415), 'v', dash=True, width=1.4), text(504, 420, 'the path', 'ink', 0.85),
             arrow((590, 415), (624, 415), 'v', 1.8), text(634, 420, 'v, seen from outside', 'ink', 0.85)]
  return W, H, shapes


def carried():
  """light crossing three regions of space - still, flowing forwards at 0.5c, flowing backwards at 0.5c - by the
  Newtonian rule (it keeps v, seen from outside) and the relativistic one (it keeps w = c, through its space): with
  the relativistic rule the flow carries it, quickly through the second region and slowly through the third"""
  W, H = 760, 330
  c = 80                                    #pixels for c
  x0, top, width, height, gap = 130, 36, 200, 216, 10
  flows = (0.0, 0.5, -0.5)
  names = ('still space', 'flowing forwards at 0.5c', 'flowing backwards at 0.5c')
  shapes = []
  for k, (u, name) in enumerate(zip(flows, names)):
    x = x0 + k*(width + gap)
    shapes += [rect(x, top, width, height, fill='fill', radius=10), text(x + width/2, top + 20, name, 'ink', 0.85, anchor='middle')]
    if u:
      a, b = (x + width/2 - 20, x + width/2 + 20) if u > 0 else (x + width/2 + 20, x + width/2 - 20)
      shapes.append(arrow((a, top + 36), (b, top + 36), 'u', 2.2))
    for row, (y, rule) in enumerate(((top + 78, 'newton'), (top + 158, 'relativity'))):
      w = 1.0 - u if rule == 'newton' else 1.0
      v = u + w
      px = x + 14
      shapes += [arrow((px, y), (px + w*c, y), 'w', 2.4), text(px + w*c + 8, y + 5, 'w = %sc' % ('' if w == 1 else '%g' % w), 'w', 0.95, math_=True),
                 arrow((px, y + 20), (px + v*c, y + 20), 'v', 2.4), text(px + v*c + 8, y + 25, 'v = %sc' % ('' if v == 1 else '%g' % v), 'v', 0.95, math_=True),
                 text(px, y + 46, 'crosses in %s' % {1.0: '1 s', 1.5: '0.67 s', 0.5: '2 s'}[v], 'ink', 0.85)]
  for y, a, b in ((top + 78, 'Newtonian', 'rule'), (top + 158, 'relativistic', 'rule')):
    shapes += [text(20, y + 8, a, 'ink', 0.9), text(20, y + 26, b, 'ink', 0.9)]
  shapes += key(300, ((40, 'u', 'u', 'the space'), (200, 'w', 'w', 'light, through its space'), (470, 'v', 'v', 'light, seen from outside')))
  return W, H, shapes


def passing():
  """light passing a body. space flows in towards the body from every side: with the light on its way in, against it
  on its way out. the light turns away from the body on the way in and back on the way out; with the relativistic
  rule it is carried in quickly and leaves slowly, so it turns back for longer, and ends up turned towards the body
  by twice Newton's fall (solid); the Newtonian rule leaves only the fall (dashed)"""
  W, H = 760, 420
  cx, cy, R = 380, 322, 34
  y0, spread = 150, 90
  bend = lambda x, slope: y0 + slope/2*((x - cx) + math.sqrt((x - cx)**2 + spread**2)) - slope/2*spread*spread/(2*abs(30 - cx))
  full, half = 0.20, 0.10
  solid = [(x, bend(x, full)) for x in range(30, 731, 10)]
  dashed = [(x, bend(x, half)) for x in range(30, 731, 10)]
  shapes = inflow(cx, cy, R, (60, 70, 700, 340), skip=lambda x, y: abs(y - bend(x, full)) < 34 or y < 100 or abs(x - cx) < 14, step=64)
  shapes += [ellipse(cx, cy, R, R, 'sun', 0, 'sun'), text(cx, cy + 5, 'body', 'ink', 0.9, anchor='middle'),
             line((cx, 60), (cx, cy - R - 8), 'faint', dash=True)]
  shapes += poly(dashed, 'ink', 1.2, dash=True) + poly(solid, 'v', 1.8)
  shapes.append(arrow(solid[-2], solid[-1], 'v', 1.8))
  for x, tilt in ((170, -0.10), (cx, -0.20), (590, 0.12)):       #w, through its space: turned away on the way in, back on the way out
    y = bend(x, full)
    shapes += [arrow((x, y), (x + 62*math.cos(tilt), y + 62*math.sin(tilt)), 'w', 2.2), ellipse(x, y, 4, 4, 'ink')]
  shapes += [text(cx - 16, 34, 'on the way in', 'ink', 1.0, anchor='end', bold=True), text(cx + 16, 34, 'on the way out', 'ink', 1.0, bold=True),
             text(cx - 16, 54, 'the flow is with the light: it is carried in quickly', 'ink', 0.82, anchor='end'),
             text(cx + 16, 54, 'the flow is against the light: it leaves slowly', 'ink', 0.82),
             text(cx - 16, 72, 'it turns away from the body', 'w', 0.82, anchor='end'),
             text(cx + 16, 72, 'it turns back, and for longer', 'w', 0.82),
             text(734, bend(730, full) + 24, 'relativistic rule', 'v', 0.85, anchor='end'),
             text(734, bend(730, half) - 10, 'Newtonian rule', 'ink', 0.85, anchor='end')]
  shapes += key(404, ((40, 'w', 'w', 'light, through its space'), (330, 'v', 'v', 'its path, seen from outside')))
  return W, H, shapes


def spacefall():
  """the hypothesis: space falling into a body at the escape speed, faster closer in - the speed a particle falling
  from rest far away would have there"""
  W, H = 760, 400
  cx, cy, R = 220, 195, 60
  shapes = [ellipse(cx, cy, R, R, 'sun', 0, 'sun'), text(cx, cy + 5, 'body', 'ink', 0.9, anchor='middle')]
  for r, a0, n in ((1.45, 0.0, 12), (2.05, 0.26, 16), (2.75, 0.0, 20)):
    for k in range(n):
      a = a0 + 2*math.pi*k/n
      L = 40/math.sqrt(r)
      x, y = cx + R*r*math.cos(a), cy + R*r*math.sin(a)
      if a0 == 0.0 and r == 1.45 and k == 0:
        continue
      shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.4))
  #a particle falling from far away, beside the space at the same place: the same velocity
  px, py = cx + R*1.45 + 6, cy
  shapes += [ellipse(px + 10, py - 14, 6, 6, 'v'), arrow((px + 2, py - 14), (px + 2 - 40/math.sqrt(1.45), py - 14), 'v', 1.8)]
  x0 = 470
  shapes += [arrow((x0, 110), (x0 + 34, 110), 'u', 1.4), text(x0 + 44, 115, 'space falling in at the escape speed,', 'ink', 0.85),
             text(x0 + 44, 133, 'u = √(2GM/r): faster closer in', 'ink', 0.85, math_=False),
             ellipse(x0 + 17, 176, 6, 6, 'v'), text(x0 + 44, 181, 'a particle that has fallen from rest', 'ink', 0.85),
             text(x0 + 44, 199, 'far away: it moves just as the', 'ink', 0.85),
             text(x0 + 44, 217, 'space around it does', 'ink', 0.85),
             text(W/2, 372, 'Space flows straight in from every direction, with no swirl.', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def groundclock():
  """a clock held still on the ground runs slow, seen two ways: in general relativity's usual picture it is lower in the
  gravitational potential; in the flow picture space falls past it, so it is moving up through its space at the escape
  speed, and special relativity slows it by the same amount. the clock on the ground shows an earlier hour than the
  clock at rest far away"""
  W, H = 760, 440
  shapes = [line((380, 20), (380, 398), 'faint', dash=True, width=0.8)]
  for x0, cx, title in ((40, 190, 'General relativity'), (420, 545, 'Spatial flow')):
    shapes += [text(x0 + 150, 36, title, 'ink', 1.1, anchor='middle', bold=True),
               rect(x0, 290, 300, 34, 'fill', colour='faint'), text(x0 + 150, 312, 'the ground', 'ink', 0.85, anchor='middle')]
    shapes += clock(cx, 100, 15) + clock(cx, 273, 15, hour=3)
    shapes.append(text(cx + 24, 105, 'at rest, far away', 'ink', 0.85))
  #the usual picture: nothing moves, and the clock on the ground is lower in the potential
  shapes += [arrow((190, 126), (190, 250), 'v', 2.0), arrow((190, 250), (190, 126), 'v', 2.0),
             text(204, 184, 'lower in the', 'v', 0.9), text(204, 203, 'gravitational potential', 'v', 0.9),
             text(168, 278, 'at rest', 'ink', 0.85, anchor='end'),
             text(190, 355, 'Deep in the gravitational potential, so it runs slow:', 'ink', 0.85, anchor='middle'),
             text(190, 387, 'rate = √(1 − 2GM/rc²)', 'v', 1.0, anchor='middle', math_=True)]
  #the flow picture: space at rest far away, and falling past the clock lower down, faster closer to the ground, so
  #the clock moves up through its space. the arrows are spread evenly, with the clocks between two columns
  for x in (440, 510, 580, 650):
    for y, n in ((150, 16), (188, 24), (230, 32)):
      shapes.append(arrow((x, y), (x, y + n), 'u', 1.4))
  shapes += [text(424, 105, 'space at rest', 'u', 0.85),
             text(672, 204, 'space', 'u', 0.85), text(672, 221, 'falling in,', 'u', 0.85), text(672, 240, '−vₑ', 'u', 1.0, math_=True),
             arrow((545, 254), (545, 196), 'w', 2.2), text(545, 184, 'vₑ', 'w', 1.0, anchor='middle', math_=True),
             text(570, 346, 'Stationary relative to the ground, but moving upwards', 'ink', 0.85, anchor='middle'),
             text(570, 363, 'through falling space, so it runs slow:', 'ink', 0.85, anchor='middle'),
             text(570, 387, 'rate = √(1 − vₑ²/c²)', 'w', 1.0, anchor='middle', math_=True),
             text(W/2, 424, 'The escape speed gives vₑ² = 2GM/r, so the two rates are exactly the same.', 'ink', 0.9, anchor='middle')]
  return W, H, shapes


def redshift():
  """light climbing out of a gravitational well: emitted by a clock deep in the well, which ticks slower, and received
  far out at a lower frequency - the same crests, spread out over a longer time"""
  W, H = 760, 340
  cx, cy, R = 70, 150, 62
  shapes = inflow(cx, cy, R, (40, 40, 740, 250), skip=lambda x, y: abs(y - cy) < 75, step=70)
  shapes.append(ellipse(cx, cy, R, R, 'sun', 0, 'sun'))
  shapes.append(text(cx, cy + 5, 'body', 'ink', 0.85, anchor='middle'))
  ex, rx = 160, 690
  shapes += clock(ex, cy) + clock(rx, cy)
  pts, x, phase = [], ex + 22, 0.0
  while x < rx - 24:
    lam = 18 + 70*((x - ex)/(rx - ex))**1.2          #the crests spread out as the light climbs
    pts.append((x, cy - 15*math.sin(phase)))
    phase += 2*math.pi*1.5/lam
    x += 1.5
  shapes += poly(pts, 'v', 2.0)
  shapes += [text(ex, cy - 32, 'emitter, at rₑ', 'ink', 0.9, anchor='middle'),
             text(ex, cy + 36, 'its clock', 'ink', 0.85, anchor='middle'),
             text(ex, cy + 53, 'runs slow', 'ink', 0.85, anchor='middle'),
             text(rx - 10, cy - 32, 'receiver, at rᵣ', 'ink', 0.9, anchor='middle'),
             text(rx, cy + 36, 'far out', 'ink', 0.85, anchor='middle'),
             text(425, cy + 44, 'the same crests, arriving further apart', 'v', 0.9, anchor='middle'),
             text(390, 286, 'fᵣ / fₑ = √[(1 − rₛ/rₑ) / (1 − rₛ/rᵣ)]', 'ink', 1.2, anchor='middle', math_=True)]
  shapes += [arrow((230, 324), (264, 324), 'faint', 1.0), text(274, 329, 'space flowing in', 'ink', 0.85),
             arrow((420, 324), (454, 324), 'v', 1.8), text(464, 329, 'the light, stretched out', 'ink', 0.85)]
  return W, H, shapes


def bending():
  """starlight grazing the Sun bends towards it, so the star is seen a little away from its true direction (the
  angle much exaggerated)"""
  W, H = 760, 380
  sx, sy, R = 380, 210, 34
  #the light: a path pulled towards the Sun, the pull exaggerated to bend it about 14 degrees
  x, y, vx, vy, k, pts = 40.0, 132.0, 1.0, 0.0, 9.5, []
  while x < 720:
    pts.append((x, y))
    dx, dy = sx - x, sy - y
    r3 = math.hypot(dx, dy)**3
    for _ in range(4):
      vx += k*dx/r3*0.25; vy += k*dy/r3*0.25
      x += vx*0.25; y += vy*0.25
  ex, ey = pts[-1]
  (ax, ay), (bx, by) = pts[-30], pts[-1]
  d = math.hypot(bx - ax, by - ay)
  back = (ex - (bx - ax)/d*700, ey - (by - ay)/d*700)
  t = (ex - 40)/(ex - back[0])
  apparent = (40, ey + (back[1] - ey)*t)
  lines = [(apparent[0] + (ex - apparent[0])*i/40, apparent[1] + (ey - apparent[1])*i/40) for i in range(41)]
  shapes = inflow(sx, sy, R, (40, 40, 740, 330), step=66,
                  skip=near(pts + lines + [(70, 40), (140, 40), (90, 112), (ex, ey + 20), (ex - 60, ey + 20)], 26))
  shapes.append(ellipse(sx, sy, R, R, 'sun', 0, 'sun'))
  shapes.append(text(sx, sy + 5, 'Sun', 'ink', 0.9, anchor='middle'))
  shapes += poly(pts, 'v', 2.2)
  shapes += [line((ex, ey), apparent, 'faint', dash=True, width=0.9), line((ex, ey), (40, 132), 'faint', dash=True, width=0.9)]
  #the angle between them, at the Earth
  a1, a2 = math.atan2(132 - ey, 40 - ex), math.atan2(apparent[1] - ey, 40 - ex)
  shapes += poly(circle_points(ex, ey, 230, a2, a1, 30), 'ink', 1.0)
  am = (a1 + a2)/2
  shapes.append(text(ex + 242*math.cos(am), ey + 242*math.sin(am) + 6, 'δφ', 'ink', 1.2, anchor='end', math_=True))
  for (px, py), name in (((40, 132), 'star'), (apparent, 'where it is seen')):
    shapes.append(ellipse(px, py, 5 if name == 'star' else 4, 5 if name == 'star' else 4, 'ink' if name == 'star' else 'faint'))
    shapes.append(text(px + 10, py - 10, name, 'ink' if name == 'star' else 'faint', 0.85))
  shapes += [ellipse(ex, ey, 6, 6, 'u'), text(ex + 2, ey + 24, 'Earth', 'ink', 0.9, anchor='middle')]
  #the closest approach
  closest = min(pts, key=lambda p: math.hypot(p[0] - sx, p[1] - sy))
  shapes += [line((sx, sy), closest, 'ink', width=0.9), text(closest[0] + 8, (sy - R + closest[1])/2 + 4, 'b', 'ink', 1.2, math_=True)]
  shapes += [arrow((40, 360), (74, 360), 'v', 1.8), text(84, 365, 'the light', 'ink', 0.85),
             arrow((190, 360), (224, 360), 'faint', 1.0), text(234, 365, 'space flowing in', 'ink', 0.85),
             text(730, 365, 'angle exaggerated: 1.75″ for light grazing the Sun', 'faint', 0.85, anchor='end')]
  return W, H, shapes


def precession():
  """an orbit whose closest point to the Sun (the perihelion) moves on a little each time round (much exaggerated),
  against the Newtonian ellipse, which closes"""
  W, H = 760, 460
  sx, sy = 270, 232
  p, e, k = 92, 0.55, 0.92                  #r = p/(1 + e cos k theta): the perihelion advances 2 pi (1/k - 1) an orbit
  shapes = [ellipse(sx, sy, 14, 14, 'sun', 0, 'sun')]
  r = lambda th, k: p/(1 + e*math.cos(k*th))
  at = lambda th, k: (sx + r(th, k)*math.cos(th), sy - r(th, k)*math.sin(th))
  shapes += poly([at(2*math.pi*i/240, 1.0) for i in range(241)], 'faint', 1.0, dash=True)
  turns = 3
  shapes += poly([at(2*math.pi/k*turns*i/900, k) for i in range(901)], 'v', 1.8)
  for n in range(turns + 1):
    th = 2*math.pi*n/k
    px, py = at(th, k)
    shapes += [ellipse(px, py, 4.5, 4.5, 'ink'), text(px + 9*math.cos(th) + 4, py - 9*math.sin(th) + 4, str(n + 1), 'ink', 0.85)]
  th1 = 2*math.pi/k
  shapes += [line((sx, sy), at(0, k), 'ink', width=0.8), line((sx, sy), at(th1, k), 'ink', width=0.8)]
  shapes += poly(circle_points(sx, sy, 34, 0, -(th1 - 2*math.pi), 16), 'ink', 1.0)
  shapes.append(text(sx, sy + 32, 'Sun', 'ink', 0.85, anchor='middle'))
  lx = 520
  shapes += [line((lx, 96), (lx + 36, 96), 'faint', dash=True, width=1.0), text(lx + 46, 101, 'Newtonian: a fixed ellipse', 'ink', 0.9),
             line((lx, 146), (lx + 36, 146), 'v', width=1.8), text(lx + 46, 151, 'flowing space: the', 'ink', 0.9),
             text(lx + 46, 169, 'perihelion moves on', 'ink', 0.9), text(lx + 46, 187, 'each orbit', 'ink', 0.9),
             ellipse(lx + 18, 226, 4.5, 4.5, 'ink'), text(lx + 46, 231, 'successive perihelia', 'ink', 0.9),
             line((lx, 262), (lx + 30, 262), 'ink', width=0.8), line((lx, 262), (lx + 26, 246), 'ink', width=0.8),
             text(lx + 46, 263, 'the angle at the Sun:', 'ink', 0.9), text(lx + 46, 281, 'the advance in one orbit', 'ink', 0.9),
             text(lx, 340, "Mercury: 43″ a century,", 'faint', 0.85), text(lx, 358, '5 × 10⁻⁷ radians an orbit', 'faint', 0.85),
             text(lx, 376, '(here about 30°)', 'faint', 0.85)]
  return W, H, shapes


def shapiro():
  """a radar pulse from the Earth to Venus, on the far side of the Sun, and its echo back: passing close to the Sun
  the round trip takes a little longer than at c in flat space"""
  W, H = 760, 340
  sx, sy, R = 390, 200, 28
  re, rv = 320, 232                         #the orbits' radii (1 and 0.72 AU)
  yl = sy - R - 6                            #the line the signal runs along, just grazing the Sun
  ex, vx = sx - math.sqrt(re**2 - (sy - yl)**2), sx + math.sqrt(rv**2 - (sy - yl)**2)
  shapes = inflow(sx, sy, R, (40, 40, 740, 320), skip=lambda x, y: 140 < y < 190 or y > 250, step=62)
  for rr, x in ((re, ex), (rv, vx)):
    a = math.atan2(yl - sy, x - sx)
    shapes += poly(circle_points(sx, sy, rr, a - 0.35, a + 0.35, 40), 'faint', 1.0, dash=True)
  shapes.append(ellipse(sx, sy, R, R, 'sun', 0, 'sun'))
  shapes.append(text(sx, sy + 5, 'Sun', 'ink', 0.85, anchor='middle'))
  dip = lambda x: 4*math.exp(-((x - sx)/120)**2)           #a little bend towards the Sun
  out = [(x, yl + dip(x)) for x in range(int(ex) + 8, int(vx) - 7, 4)]
  back = [(x, yl - 16 + dip(x)) for x in range(int(vx) - 8, int(ex) + 7, -4)]
  shapes += poly(out, 'v', 2.0) + [arrow(out[-3], (vx - 7, yl), 'v', 2.0)]
  shapes += poly(back, 'v', 1.6, dash=True) + [arrow(back[-3], (ex + 7, yl - 16), 'v', 1.6)]
  shapes += [ellipse(ex, yl, 7, 7, 'u'), text(ex, yl + 26, 'Earth', 'ink', 0.9, anchor='middle'),
             ellipse(vx, yl, 6, 6, 'ink'), text(vx, yl + 26, 'Venus', 'ink', 0.9, anchor='middle'),
             text(250, yl + 24, 'pulse out', 'v', 0.9, anchor='middle'), text(540, yl - 26, 'echo back', 'v', 0.9, anchor='middle'),
             line((sx, yl + 4), (sx, sy - R), 'ink', width=0.8),
             text(sx + 40, yl + 24, 'b ≈ 700,000 km', 'ink', 0.85)]
  shapes += [text(W/2, 282, 'Passing close to the Sun, the round trip takes about 200 µs longer than at c in flat space',
                  'ink', 0.9, anchor='middle'),
             arrow((60, 318), (94, 318), 'v', 1.8), text(104, 323, 'the radar signal', 'ink', 0.85),
             arrow((250, 318), (284, 318), 'faint', 1.0), text(294, 323, 'space flowing in', 'ink', 0.85),
             text(730, 323, 'not to scale', 'faint', 0.85, anchor='end')]
  return W, H, shapes


def funnel():
  """general relativity's usual picture of a black hole: the curved space around it drawn as a funnel (Flamm's
  paraboloid, z = 2 sqrt(rs (r - rs))), a slice at one moment of Schwarzschild's time, bent into a direction that
  doesn't exist"""
  W, H = 760, 380
  cx, top, s, tilt, drop = 250, 70, 38, 0.3, 0.95
  RMAX = 5.6
  z = lambda r: 2*math.sqrt(max(r - 1, 0))
  P = lambda r, a: (cx + s*r*math.cos(a), top + s*tilt*RMAX + s*tilt*r*math.sin(a) + s*drop*(z(RMAX) - z(r)))
  shapes = []
  for r in (1.0, 1.08, 1.25, 1.55, 2.0, 2.7, 3.6, 4.6, 5.6):
    shapes += poly([P(r, 2*math.pi*k/120) for k in range(121)], 'ink' if r == 1.0 else 'faint', 1.6 if r == 1.0 else 1.0)
  for k in range(16):
    a = 2*math.pi*k/16
    shapes += poly([P(1 + (RMAX - 1)*(j/60)**2, a) for j in range(61)], 'faint', 1.0)
  m = P(2.7, 0.35)
  shapes += [ellipse(m[0], m[1] - 7, 7, 7, 'v'), arrow((m[0] - 12, m[1] + 2), (m[0] - 40, m[1] + 20), 'v', 1.6)]
  t = P(1.0, math.pi/2)
  shapes += [line((t[0], t[1] + 6), (t[0], t[1] + 34), 'ink', width=0.8),
             text(t[0], t[1] + 52, 'the horizon, rₛ', 'ink', 0.9, anchor='middle')]
  x = 530
  shapes += [text(x, 92, 'The usual picture: space around', 'ink', 0.95), text(x, 112, 'the hole as a curved sheet', 'ink', 0.95),
             text(x, 156, 'The dip is drawn into a direction', 'ink', 0.85), text(x, 174, 'that doesn\'t exist.', 'ink', 0.85),
             text(x, 210, 'A marble rolls in only because', 'ink', 0.85), text(x, 228, 'something already pulls it down.', 'ink', 0.85),
             text(x, 264, 'The sheet is one moment of', 'ink', 0.85), text(x, 282, 'Schwarzschild\'s time, and it stops', 'ink', 0.85),
             text(x, 300, 'at the horizon.', 'ink', 0.85)]
  return W, H, shapes


def falling():
  """the flow's picture of a black hole: space falling in everywhere, faster closer in, at c at the horizon and faster
  inside it; on the right, light sent outward against the flow at four distances"""
  W, H = 760, 460
  cx, cy, s, C = 210, 210, 54, 34          #s pixels to rs; an arrow of C pixels on the left is the speed of light
  shapes = [ellipse(cx, cy, s, s, 'fill', 0, 'fill')]
  shapes += poly(circle_points(cx, cy, s, 0, 2*math.pi, 90), 'ink', 1.2, dash=True)
  for r, a0 in ((1.4, 0), (1.95, 0.26), (2.6, 0), (3.3, 0.2)):
    n = 12 if r < 2 else 16 if r < 3 else 20
    for k in range(n):
      a = a0 + 2*math.pi*k/n
      L = C/math.sqrt(r)
      x, y = cx + s*r*math.cos(a), cy + s*r*math.sin(a)
      shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.4))
  shapes += [ellipse(cx, cy, 4, 4, 'ink'), text(cx, cy - 20, 'horizon:', 'ink', 0.75, anchor='middle'),
             text(cx, cy - 6, 'space at c', 'ink', 0.75, anchor='middle'),
             text(cx, cy + 24, 'faster inside', 'ink', 0.75, anchor='middle')]
  x0, xs, xl, L = 450, 600, 640, 56          #the right column: labels, space's arrow, light's arrow; L pixels is c
  shapes += [text(x0, 50, 'Light sent outward', 'ink', 0.95), text(xs, 76, 'space', 'u', 0.85, anchor='end'),
             text(xl, 76, 'light', 'v', 0.85)]
  for k, (r, words) in enumerate(((4, 'gains ground at 0.5c'), (2, 'gains slowly, at 0.29c'),
                                  (1, 'holds still'), (0.6, 'is carried in at 0.29c'))):
    y = 120 + 64*k
    u = 1/math.sqrt(r)
    shapes += [text(x0, y + 5, 'at %g rₛ' % r, 'ink', 0.9), text(x0, y + 25, words, 'ink', 0.8),
               arrow((xs, y), (xs - L*u, y), 'u', 1.6)]
    net = L*(1 - u)
    if abs(net) < 1:
      shapes.append(ellipse(xl + 4, y, 3.5, 3.5, 'v'))
    else:
      shapes.append(arrow((xl + max(0, -net), y), (xl + max(0, net), y), 'v', 1.6))
  shapes += [text(x0, 384, 'light as seen from outside:', 'faint', 0.8), text(x0, 400, 'c through space, less the flow', 'faint', 0.8),
             text(W/2, 432, 'Space falls in at u = c √(rₛ/r): half of c at 4 rₛ, c at the horizon, faster inside.',
                  'ink', 0.85, anchor='middle'),
             ]
  return W, H, shapes


def twister():
  """a spinning hole from above, in the river model: the river flowing straight in (no swirl), its twist turning
  whatever it carries round with the spin (stronger close in), the horizon, and the ergosphere outside it"""
  W, H = 760, 440
  cx, cy, M = 230, 205, 34                  #M pixels to GM/c^2; spin 0.9
  a = 0.9
  rH = math.hypot(1 + math.sqrt(1 - a*a), a)*M          #flat distances R = sqrt(r^2 + a^2)
  rE = math.hypot(2, a)*M
  shapes = [ellipse(cx, cy, rH, rH, 'fill', 0, 'fill')]
  shapes += poly(circle_points(cx, cy, rH, 0, 2*math.pi, 90), 'ink', 1.2, dash=True)
  shapes += poly(circle_points(cx, cy, rE, 0, 2*math.pi, 120), 'faint', 1.4, dash=True)
  for r, a0, n in ((2.9, 0.0, 12), (3.9, 0.26, 16), (5.0, 0.0, 20)):
    for k in range(n):
      th = a0 + 2*math.pi*k/n
      x, y = cx + M*r*math.cos(th), cy + M*r*math.sin(th)
      L = 34/math.sqrt(r/2)
      shapes.append(arrow((x, y), (x - L*math.cos(th), y - L*math.sin(th)), 'u', 1.3))
  #twist arcs, anticlockwise (with the spin), sweeping further close in
  for r, a0, n in ((2.45, 0.13, 8), (3.4, 0.4, 10), (4.4, 0.15, 12)):
    sweep = 4.6*(2.45/r)**1.6
    for k in range(n):
      th = a0 + 2*math.pi*k/n
      x, y = cx + M*r*math.cos(th), cy + M*r*math.sin(th)
      pts = circle_points(x, y, 8, -math.pi/2, -math.pi/2 - sweep, 20)
      shapes += poly(pts, 'w', 1.2) + [arrow(pts[-3], pts[-1], 'w', 1.0)]
  shapes += [ellipse(cx, cy, 7, 7, 'ink')]
  spin = circle_points(cx, cy, 15, -math.pi/2, -math.pi/2 - 1.5*math.pi, 30)
  shapes += poly(spin, 'ink', 1.2) + [arrow(spin[-3], spin[-1], 'ink', 1.2)]
  x0 = 500
  shapes += [arrow((x0, 120), (x0 + 34, 120), 'u', 1.4), text(x0 + 44, 125, 'the river: straight in,', 'ink', 0.85),
             text(x0 + 44, 143, 'with no swirl', 'ink', 0.85)]
  arc = circle_points(x0 + 17, 190, 9, -math.pi/2, -math.pi/2 - 4.0, 20)
  shapes += poly(arc, 'w', 1.2) + [arrow(arc[-3], arc[-1], 'w', 1.0),
             text(x0 + 44, 186, 'its twist: turning what it', 'ink', 0.85), text(x0 + 44, 204, 'carries, with the spin', 'ink', 0.85)]
  shapes += [line((x0, 250), (x0 + 34, 250), 'ink', dash=True, width=1.2), text(x0 + 44, 255, 'the horizon', 'ink', 0.85),
             line((x0, 286), (x0 + 34, 286), 'faint', dash=True, width=1.4), text(x0 + 44, 291, 'the ergosphere', 'ink', 0.85),
             text(W/2, 425, 'A hole spinning anticlockwise at 0.9 of the most it can, seen from above its equator (not to scale)', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def bounce():
  """a ball bouncing, filmed and then run backwards: the same arcs, the same pull down, only the direction along them
  reversed"""
  W, H = 760, 330
  shapes = []
  for left, title, sense in ((40, 'forwards', 1), (410, 'run backwards', -1)):
    floor, x0, x1 = 250, left + 20, left + 300
    shapes += [line((left, floor), (left + 320, floor), 'ink', width=1.0), text(left + 160, 40, title, 'ink', 1.0, anchor='middle')]
    for k in range(8):
      shapes.append(line((left + 8 + 40*k, floor), (left + 40*k, floor + 8), 'faint', width=0.8))
    arcs = [(x0 + 90*k, x0 + 90*(k + 1), 100) for k in range(3)]   #equal bounces: friction and the loss at each bounce are ignored
    pts = []
    for a, b, h in arcs:
      pts += [(a + (b - a)*j/30, floor - 9 - h*4*(j/30)*(1 - j/30)) for j in range(31)]
    if sense < 0:
      pts = pts[::-1]                     #the same arcs, travelled the other way: not a mirror image
    pts = pts[:-6]                        #the ball is caught coming down its last arc
    shapes += poly(pts, 'u', 1.4)
    (ax, ay), (bx, by) = pts[-3], pts[-1]
    n = math.hypot(bx - ax, by - ay)
    dx, dy = (bx - ax)/n, (by - ay)/n
    shapes.append(arrow((bx - dx*24, by - dy*24), (bx - dx*10, by - dy*10), 'u', 1.6))   #one arrowhead, just before the ball
    shapes.append(ellipse(bx, by, 8, 8, 'v'))
    gx = left + 300
    shapes += [arrow((gx, 62), (gx, 92), 'w', 1.6), text(gx + 8, 84, 'g', 'w', 1.0, math_=True)]
  shapes += [text(W/2, 304, 'The same arcs, either way: gravity pulls down in both, and the film run backwards is a motion that could happen.',
                  'ink', 0.85, anchor='middle')]
  return W, H, shapes


def reverse():
  """a black hole, and the same film run backwards: space and everything in it flowing out of the horizon - not
  something a black hole can do, but a different object, a white hole"""
  W, H = 760, 400
  shapes = []
  for cx, title, out in ((200, 'a black hole', False), (560, 'the film run backwards', True)):
    cy, s = 190, 50
    shapes += [ellipse(cx, cy, s, s, 'fill', 0, 'fill')] + poly(circle_points(cx, cy, s, 0, 2*math.pi, 90), 'ink', 1.2, dash=True)
    shapes += [ellipse(cx, cy, 4, 4, 'ink'), text(cx, 40, title, 'ink', 1.0, anchor='middle')]
    for k in range(12):
      a = 2*math.pi*k/12 + 0.26
      for r in (1.6, 2.5):
        x, y = cx + s*r*math.cos(a), cy + s*r*math.sin(a)
        L = 30/math.sqrt(r)
        d = 1 if out else -1
        if k in (0, 1) and r == 1.6:
          continue
        shapes.append(arrow((x, y), (x + d*L*math.cos(a), y + d*L*math.sin(a)), 'u', 1.2))
    #a traveller crossing the horizon: in, or (run backwards) out
    a = 0.13
    p0, p1 = (cx + s*2.3*math.cos(a), cy + s*2.3*math.sin(a)), (cx + s*0.45*math.cos(a), cy + s*0.45*math.sin(a))
    if out:
      p0, p1 = p1, p0
    shapes += [arrow(p0, p1, 'v', 2.2), ellipse(p0[0], p0[1], 5, 5, 'v')]
  shapes += [text(200, 352, 'space flows in; things cross the horizon inwards', 'ink', 0.85, anchor='middle'),
             text(200, 370, 'and never come out', 'ink', 0.85, anchor='middle'),
             text(560, 352, 'space flows out; things cross the horizon outwards,', 'ink', 0.85, anchor='middle'),
             text(560, 370, 'which a black hole forbids: this is a white hole', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def outflow():
  """the flow's picture of a white hole: space flowing out, slowing as it goes, so its acceleration g points in; on the
  right, something falling in from far away at four distances - its speed through space, its speed as seen from
  outside and its clock"""
  W, H = 760, 460
  cx, cy, s, C = 210, 210, 54, 34
  shapes = [ellipse(cx, cy, s, s, 'fill', 0, 'fill')]
  shapes += poly(circle_points(cx, cy, s, 0, 2*math.pi, 90), 'ink', 1.2, dash=True)
  for r, a0 in ((1.4, 0), (1.95, 0.26), (2.6, 0), (3.3, 0.2)):
    n = 12 if r < 2 else 16 if r < 3 else 20
    for k in range(n):
      a = a0 + 2*math.pi*k/n
      L = C/math.sqrt(r)
      x, y = cx + s*r*math.cos(a) - L/2*math.cos(a), cy + s*r*math.sin(a) - L/2*math.sin(a)
      shapes.append(arrow((x, y), (x + L*math.cos(a), y + L*math.sin(a)), 'u', 1.4))
  for k in range(6):
    a = 2*math.pi*k/6 + 0.52
    r = 2.3
    x, y = cx + s*r*math.cos(a), cy + s*r*math.sin(a)
    shapes.append(arrow((x, y), (x - 16*math.cos(a), y - 16*math.sin(a)), 'w', 2.0))
  shapes += [ellipse(cx, cy, 4, 4, 'ink'), text(cx, cy - 20, 'horizon:', 'ink', 0.75, anchor='middle'),
             text(cx, cy - 6, 'space at c', 'ink', 0.75, anchor='middle'),
             text(cx, cy + 24, 'faster inside', 'ink', 0.75, anchor='middle')]
  x0, xs, xw, L = 440, 610, 650, 56
  shapes += [text(x0, 50, 'Falling in from far away', 'ink', 0.95), text(xs, 76, 'space', 'u', 0.85, anchor='end'),
             text(xw, 76, 'faller', 'v', 0.85)]
  for k, r in enumerate((4, 2, 1.1, 1)):
    y = 120 + 64*k
    u = 1/math.sqrt(r)
    w = 2*u/(1 + u*u)
    v = w - u
    clock = (1 - u*u)/(1 + u*u)
    shapes += [text(x0, y + 5, 'at %g rₛ' % r, 'ink', 0.9),
               text(x0, y + 25, 'through space %.3gc, clock %s' % (w, '%.2f' % clock if clock > 0 else 'stopped'), 'ink', 0.8),
               arrow((xs - L*u, y), (xs, y), 'u', 1.6)]
    if v*L > 1:
      shapes.append(arrow((xw + v*L, y), (xw, y), 'v', 1.6))
    else:
      shapes.append(ellipse(xw + 4, y, 3.5, 3.5, 'v'))
  shapes += [text(x0, 384, 'faller as seen from outside:', 'faint', 0.8), text(x0, 400, 'its speed through space, less the flow', 'faint', 0.8),
             text(W/2, 432, 'Space flows out at u = c √(rₛ/r), slowing as it goes, so g (green) points in. Light moves at c through the space it is in.',
                  'ink', 0.85, anchor='middle')]
  return W, H, shapes


def twobodies():
  """two equal bodies at rest: equipotentials of -GM/r1 - GM/r2 (separate rings round each body when deep, a figure
  eight through the centre, one ring round both further out), and space falling at the speed the potential sets,
  sqrt(2GM/r1 + 2GM/r2), along g - which at the centre has no direction"""
  W, H = 760, 440
  cx, cy, S = 320, 210, 112                 #the centre between the bodies, and pixels per unit (bodies at x = -1, +1)
  bodies = ((-1.0, 0.0), (1.0, 0.0))
  k = lambda x, y: sum(1/max(math.hypot(x - bx, y - by), 1e-9) for bx, by in bodies)     #-potential, GM = 1
  P = lambda x, y: (cx + S*x, cy - S*y)
  def crossing(ox, oy, a, level, last):
    """along the ray from (ox, oy) at angle a, the first (or last) r where k falls to level"""
    dx, dy = math.cos(a), math.sin(a)
    rs = [0.02*i for i in range(1, 260)]
    inside = [k(ox + r*dx, oy + r*dy) >= level for r in rs]
    idx = [i for i in range(1, len(rs)) if inside[i - 1] and not inside[i]]
    if not idx:
      return None
    i = idx[-1] if last else idx[0]
    lo, hi = rs[i - 1], rs[i]
    for _ in range(40):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if k(ox + mid*dx, oy + mid*dy) >= level else (lo, mid)
    return lo
  shapes = []
  #rings round each body (deep levels, and the figure eight's two halves), one ring round both further out
  for level in (3.2, 2.45, 2.0):
    for bx, by in bodies:
      pts = []
      for j in range(241):
        a = 2*math.pi*j/240
        r = crossing(bx, by, a, level, False)
        if r is not None:
          pts.append(P(bx + r*math.cos(a), by + r*math.sin(a)))
      shapes += poly(pts, 'faint', 1.2 if level == 2.0 else 1.0)
  for level in (1.55, 1.2):
    pts = []
    for j in range(241):
      a = 2*math.pi*j/240
      r = crossing(0.0, 0.0, a, level, True)
      pts.append(P(r*math.cos(a), r*math.sin(a)))
    shapes += poly(pts, 'faint', 1.0)
  #space falling at the speed the potential sets, along g
  step = 0.36
  for i in range(-7, 7):
    for j in range(-4, 5):
      x, y = i*step + step/2, j*step
      near = min(math.hypot(x - bx, y - by) for bx, by in bodies)
      if near < 0.36 or math.hypot(x, y) < 0.2:
        continue
      gx = sum((bx - x)/math.hypot(x - bx, y - by)**3 for bx, by in bodies)
      gy = sum((by - y)/math.hypot(x - bx, y - by)**3 for bx, by in bodies)
      g = math.hypot(gx, gy)
      if g == 0:
        continue
      u = math.sqrt(2*k(x, y))
      L = min(12*u, 30)
      a0 = P(x, y)
      shapes.append(arrow(a0, (a0[0] + L*gx/g, a0[1] - L*gy/g), 'u', 1.3))
  for bx, by in bodies:
    shapes += [ellipse(*P(bx, by), 22, 22, 'sun', 0, 'sun')]
  shapes += [text(*P(-1, -0.04), 'M', 'ink', 1.0, anchor='middle', math_=True), text(*P(1, -0.04), 'M', 'ink', 1.0, anchor='middle', math_=True),
             ellipse(cx, cy, 13, 13, 'v'), ellipse(cx, cy, 11, 11, 'bg', 0, 'bg'), text(cx, cy + 6, '?', 'v', 1.1, anchor='middle', bold=True)]
  x0 = 580
  shapes += [arrow((x0, 110), (x0 + 34, 110), 'u', 1.3), text(x0 + 44, 105, 'space falling at', 'ink', 0.85),
             text(x0 + 44, 123, 'the speed the', 'ink', 0.85), text(x0 + 44, 141, 'potential sets,', 'ink', 0.85),
             text(x0 + 44, 159, 'along g', 'ink', 0.85),
             line((x0, 200), (x0 + 34, 200), 'faint', width=1.0), text(x0 + 44, 205, 'equal potential', 'ink', 0.85),
             ellipse(x0 + 17, 250, 11, 11, 'v'), ellipse(x0 + 17, 250, 9, 9, 'bg', 0, 'bg'), text(x0 + 17, 255, '?', 'v', 0.9, anchor='middle', bold=True),
             text(x0 + 44, 246, 'the centre: no', 'ink', 0.85), text(x0 + 44, 264, 'pull, so no', 'ink', 0.85),
             text(x0 + 44, 282, 'direction', 'ink', 0.85),
             text(W/2, 420, 'Two equal bodies at rest. The figure eight is the potential through the centre.', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def hollowsphere():
  """a hollow sphere: space falls in outside it as round a single body; inside, there is no pull, the potential is
  the surface's everywhere, and the escape speed is the surface's - a speed for the flow, but no direction. right:
  the potential along a line through the centre, flat inside"""
  W, H = 760, 400
  cx, cy, R = 200, 190, 80
  shapes = []
  for k in range(20):
    a = 2*math.pi*k/20 + 0.16
    for r in (1.55, 2.15):
      x, y = cx + R*r*math.cos(a), cy + R*r*math.sin(a)
      L = 34/math.sqrt(r)
      shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.3))
  shapes += [ellipse(cx, cy, R + 7, R + 7, 'sun', 0, 'sun'), ellipse(cx, cy, R - 7, R - 7, 'bg', 0, 'bg')]
  shapes += [text(cx, cy - 24, 'no pull: g = 0', 'ink', 0.85, anchor='middle'),
             text(cx, cy - 4, 'escape speed:', 'ink', 0.85, anchor='middle'),
             text(cx, cy + 14, 'the surface\'s', 'ink', 0.85, anchor='middle'),
             ellipse(cx, cy + 42, 12, 12, 'v'), ellipse(cx, cy + 42, 10, 10, 'bg', 0, 'bg'),
             text(cx, cy + 47, '?', 'v', 1.0, anchor='middle', bold=True),
             text(30, 30, 'a hollow shell: mass M, radius R', 'ink', 0.85)]
  #the potential along the line through the centre
  x0, x1, top, base = 430, 730, 70, 300
  mid = (x0 + x1)/2
  sx = 38                                   #pixels per R
  phi = lambda x: -1/max(abs(x), 1.0)       #in GM/R
  pts = [(mid + sx*x, top + (base - top)*(-phi(x))) for x in [i/50 for i in range(-190, 191)]]
  shapes += [line((x0, top), (x1, top), 'ink', width=0.8), text(x1, top - 8, '0', 'ink', 0.8, anchor='end'),
             line((mid, top - 10), (mid, base + 30), 'faint', width=0.8)]
  shapes += poly(pts, 'v', 1.8)
  for sgn in (-1, 1):
    shapes.append(line((mid + sgn*sx, top), (mid + sgn*sx, base + 14), 'sun', width=3.0))
  shapes += [text(mid, top - 22, 'how deep the potential is, along a line through the centre', 'ink', 0.85, anchor='middle'),
             text(mid, base + 20, 'GM/R, the same everywhere inside', 'ink', 0.8, anchor='middle'),
             text(x1 - 4, top + 52, 'GM/r outside', 'ink', 0.8, anchor='end'),
             text(mid - sx, base + 46, '−R', 'ink', 0.8, anchor='middle'), text(mid + sx, base + 46, 'R', 'ink', 0.8, anchor='middle'),
             text(W/2, 380, 'Outside, the shell is like a single body of the same mass. Inside, nothing pulls, but the potential is the surface\'s.',
                  'ink', 0.85, anchor='middle')]
  return W, H, shapes


def shelloptions():
  """four ways space could flow through a hollow sphere along the line an object falls through it, each at the
  surface's escape speed inside: the same way as it came in, the way it flows on the far side, towards the centre,
  and out from the centre - and where each meets the flow outside head on, or splits from it. the faller is the
  red dot and red arrows; a meeting and a split each have a mark of their own, in ink: two chevrons either side of a
  short bar, pointing in at it where space meets head on and out from it where space splits apart"""
  W, H = 760, 590
  def mark(x, y, split):
    out = [line((x, y - 7), (x, y + 7), 'ink', width=1.4)]
    for side in (-1, 1):
      near, far = x + side*4, x + side*11
      tip, back = (far, near) if split else (near, far)
      out += poly([(back, y - 5), (tip, y), (back, y + 5)], 'ink', 1.6)
    return out
  left, right, mid = 60, 700, 380
  sx = 56                                   #pixels per R
  shapes = []
  rows = (('the faller', None), ('A  inside, as it came in', [1, 1]), ('B  inside, as on the far side', [-1, -1]),
          ('C  towards the centre', [1, -1]), ('D  out from the centre', [-1, 1]))
  for n, (label, inside) in enumerate(rows):
    y = 60 + 105*n
    shapes += [text(left, y - 22, label, 'ink', 0.9, bold=(n == 0)), line((left, y), (right, y), 'faint', width=0.8)]
    for sgn in (-1, 1):
      shapes.append(line((mid + sgn*sx, y - 16), (mid + sgn*sx, y + 16), 'sun', width=3.0))
    if inside is None:
      #the faller: from rest far to the left, through the sphere at the surface's speed, to rest far to the right
      for x in (-5.2, -4.0, -2.8, -1.7, -0.6, 0.5, 1.6, 2.7, 3.9, 5.1):
        speed = 1/math.sqrt(max(abs(x), 1.0))
        L = 34*speed
        px = mid + sx*x
        shapes.append(arrow((px - L/2, y), (px + L/2, y), 'v', 1.6))
      shapes.append(ellipse(mid + sx*(-5.6), y, 5, 5, 'v'))
      continue
    for x in (-5.2, -4.0, -2.8, -1.7, 1.7, 2.8, 4.0, 5.2):          #outside: in towards the sphere
      L = 34/math.sqrt(abs(x))
      d = 1 if x < 0 else -1
      px = mid + sx*x
      shapes.append(arrow((px - d*L/2, y), (px + d*L/2, y), 'u', 1.4))
    for x, d in ((-0.55, inside[0]), (0.55, inside[1])):           #inside: the surface's speed, each half its way
      px = mid + sx*x
      shapes.append(arrow((px - d*17, y), (px + d*17, y), 'u', 1.4))
    #where flows meet head on, at a surface or at the centre, and where they split apart, at the centre
    if inside[0] != 1:
      shapes += mark(mid - sx, y + 30, False)
    if inside[1] != -1:
      shapes += mark(mid + sx, y + 30, False)
    if inside[0] != inside[1]:
      shapes += mark(mid, y + 30, inside[0] == -1)   #out from the centre both ways is a split
  shapes += mark(left + 12, H - 26, False) + [text(left + 30, H - 21, 'space meets itself head on', 'ink', 0.85)]
  shapes += mark(left + 222, H - 26, True) + [text(left + 240, H - 21, 'space splits apart', 'ink', 0.85)]
  shapes += [arrow((470, H - 26), (504, H - 26), 'u', 1.4), text(514, H - 21, 'space', 'ink', 0.85),
             ellipse(586, H - 26, 5, 5, 'v'), arrow((596, H - 26), (630, H - 26), 'v', 1.6), text(640, H - 21, 'the faller', 'ink', 0.85)]
  return W, H, shapes


def potentialflow():
  """the potential flow round two bodies at rest (the engine's exact two-body eikonal flow): the paths of things falling
  from rest far away, which space flows down, each body's region filled by those that fall into it, and the seam where
  the regions meet; between the bodies the flow leaves the seam on both sides - left, two equal bodies; right, one
  four times the other"""
  sys.path.insert(0, ROOT)
  import numpy as np
  from engine.flow import Body, SpecialFlowCalculator
  from engine.constants import MS, AU
  from engine.backgrounds import seamAround
  W, H = 760, 420
  shapes = []
  for left, masses, title in ((20, (1.0, 1.0), 'two equal bodies'), (400, (1.0, 0.25), 'one four times the other')):
    calc = SpecialFlowCalculator([Body(masses[0]*MS, x=-0.5*AU), Body(masses[1]*MS, x=0.5*AU)], 2, 'eikonal-exact')
    calc.warn = lambda m: None
    S, cx, cy = 118, left + 170, 200          #pixels per AU, the centre
    P = lambda x, y: (cx + S*x, cy - S*y)
    inside = lambda x, y: abs(x) < 1.42 and abs(y) < 1.45
    #paths in from far away, followed down the flow (its direction) until they reach a body
    starts = [(3.0*math.cos(a), 3.0*math.sin(a)) for a in [2*math.pi*(k + 0.5)/28 for k in range(28)]]
    #and paths that leave the seam, either side of it, all along it: between the bodies, space comes from the seam
    for y0 in [-1.3 + 2.6*k/10 for k in range(11)]:
      xs = [i/400 for i in range(-400, 401)]
      reg = [calc.region(np.array([x*AU, y0*AU])) for x in xs]
      cross = next(xs[i] for i in range(1, len(xs)) if reg[i] != reg[i - 1])
      for dx in (-0.004, 0.004):
        starts.append((cross + dx, y0))
    for sx, sy in starts:
      x, y = sx, sy
      pts = []
      for _ in range(4000):
        u = calc.flow(np.array([x*AU, y*AU]), calc.region(np.array([x*AU, y*AU])), 0.0)
        n = math.hypot(*u)
        if not n or min(math.hypot(x + 0.5, y), math.hypot(x - 0.5, y)) < 0.05:
          break
        x, y = x + 0.012*u[0]/n, y + 0.012*u[1]/n
        if inside(x, y):
          pts.append(P(x, y))
      if len(pts) > 6:
        shapes += poly(pts, 'u', 1.0)
        k = len(pts)//3
        shapes.append(arrow(pts[k - 2], pts[k], 'u', 1.2))
    for line_ in seamAround(lambda q: calc.region(q), np.zeros(2), 0.005*AU, 3*AU, cells=(120, 96)):
      pts = [P(q[0]/AU, q[1]/AU) for q in line_ if inside(q[0]/AU, q[1]/AU)]
      if len(pts) > 1:
        shapes += poly(pts, 'v', 1.8, dash=True)
    for (bx, m) in ((-0.5, masses[0]), (0.5, masses[1])):
      r = 16*math.sqrt(m)
      shapes.append(ellipse(*P(bx, 0), r, r, 'sun', 0, 'sun'))
    shapes += [text(cx, 24, title, 'ink', 0.95, anchor='middle')]
  shapes += [line((150, 400), (184, 400), 'u', width=1.0), text(194, 405, 'the flow: in from far away, or out of the seam', 'ink', 0.85),
             line((500, 400), (534, 400), 'v', dash=True, width=1.8), text(544, 405, 'the seam', 'ink', 0.85)]
  return W, H, shapes


def threebodies():
  """the potential flow round three equal bodies at the corners of a triangle (the engine's eikonal flow from tables):
  each body's region filled by the flow into it, and three seams meeting at the centre, where g is zero"""
  sys.path.insert(0, ROOT)
  import numpy as np
  from engine.flow import Body, SpecialFlowCalculator
  from engine.constants import MS, AU
  from engine.backgrounds import seamAround
  W, H = 760, 450
  side = 1.0
  bodies = [(side/math.sqrt(3)*math.cos(a), side/math.sqrt(3)*math.sin(a)) for a in (math.pi/2, math.pi/2 + 2*math.pi/3, math.pi/2 + 4*math.pi/3)]
  calc = SpecialFlowCalculator([Body(MS, x=bx*AU, y=by*AU) for bx, by in bodies], 2, 'eikonal')
  calc.warn = lambda m: None
  S, cx, cy = 150, 290, 220
  P = lambda x, y: (cx + S*x, cy - S*y)
  inside = lambda x, y: abs(x) < 1.75 and abs(y) < 1.3
  starts = [(3.0*math.cos(a), 3.0*math.sin(a)) for a in [2*math.pi*(k + 0.5)/30 for k in range(30)]]
  #and paths leaving each seam on both sides, all along it
  for a in (-math.pi/2, math.pi/6, 5*math.pi/6):
    for k in range(1, 9):
      d = 0.15*k
      x0, y0 = d*math.cos(a), d*math.sin(a)
      n = (-math.sin(a), math.cos(a))
      for s_ in (-0.004, 0.004):
        starts.append((x0 + s_*n[0], y0 + s_*n[1]))
  for sx, sy in starts:
    x, y = sx, sy
    pts = []
    for _ in range(3000):
      q = np.array([x*AU, y*AU])
      u = calc.flow(q, calc.region(q), 0.0)
      n_ = math.hypot(*u)
      if not n_ or min(math.hypot(x - bx, y - by) for bx, by in bodies) < 0.05:
        break
      x, y = x + 0.012*u[0]/n_, y + 0.012*u[1]/n_
      if inside(x, y):
        pts.append(P(x, y))
    if len(pts) > 6:
      shapes = locals().setdefault('shapes', [])
      shapes += poly(pts, 'u', 1.0)
      k = len(pts)//3
      shapes.append(arrow(pts[k - 2], pts[k], 'u', 1.2))
  shapes = locals()['shapes']
  for line_ in seamAround(lambda q: calc.region(q), np.zeros(2), 0.005*AU, 3*AU, cells=(160, 120)):
    pts = [P(q[0]/AU, q[1]/AU) for q in line_ if inside(q[0]/AU, q[1]/AU)]
    if len(pts) > 1:
      shapes += poly(pts, 'v', 1.8, dash=True)
  for bx, by in bodies:
    shapes.append(ellipse(*P(bx, by), 15, 15, 'sun', 0, 'sun'))
  x0 = 580
  shapes += [line((x0, 150), (x0 + 30, 150), 'u', width=1.0), text(x0 + 38, 146, 'the flow: in from', 'ink', 0.85),
             text(x0 + 38, 164, 'far away, or out of', 'ink', 0.85), text(x0 + 38, 182, 'a seam', 'ink', 0.85),
             line((x0, 222), (x0 + 30, 222), 'v', dash=True, width=1.8), text(x0 + 38, 218, 'the seams, meeting', 'ink', 0.85),
             text(x0 + 38, 236, 'at the centre, where', 'ink', 0.85), text(x0 + 38, 254, 'g is zero', 'ink', 0.85),
             text(W/2, 438, 'Three equal bodies at rest, at the corners of a triangle 1 AU across.', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def watershed():
  """the seam and the hollow sphere's boundaries, along a line: inside the hollow sphere (option D) space splits at the
  centre; between two bodies, the potential flow splits at the seam, flowing away towards each body - and something
  crossing either changes reference frame, keeping its velocity relative to the boundary"""
  W, H = 760, 300
  left, right, mid = 60, 700, 380
  sx = 56
  shapes = []
  #the hollow sphere, option D
  y = 70
  shapes += [text(left, y - 26, 'the hollow sphere, option D: space splits at the centre', 'ink', 0.9),
             line((left, y), (right, y), 'faint', width=0.8)]
  for sgn in (-1, 1):
    shapes.append(line((mid + sgn*sx*2, y - 16), (mid + sgn*sx*2, y + 16), 'sun', width=3.0))
  for x in (-5.2, -4.0, -2.9, 2.9, 4.0, 5.2):
    L = 34/math.sqrt(abs(x)/2)
    d = 1 if x < 0 else -1
    px = mid + sx*x
    shapes.append(arrow((px - d*L/2, y), (px + d*L/2, y), 'u', 1.4))
  for x, d in ((-1.0, -1), (1.0, 1)):
    shapes.append(arrow((mid + sx*x - d*17, y), (mid + sx*x + d*17, y), 'u', 1.4))
  shapes += [line((mid, y - 20), (mid, y + 20), 'v', dash=True, width=1.6)]
  #two bodies, the potential flow along the line through them
  y = 190
  shapes += [text(left, y - 26, 'two bodies, the potential flow: space splits at the seam', 'ink', 0.9),
             line((left, y), (right, y), 'faint', width=0.8)]
  for sgn in (-1, 1):
    shapes.append(ellipse(mid + sgn*sx*2.5, y, 12, 12, 'sun', 0, 'sun'))
  speed = lambda x: math.sqrt(1/abs(x + 2.5) + 1/abs(x - 2.5))
  for x in (-5.4, -4.3, -3.4, -1.6, -0.6, 0.6, 1.6, 3.4, 4.3, 5.4):
    towards = -2.5 if x < 0 else 2.5
    d = 1 if towards > x else -1
    L = min(16*speed(x), 40)
    px = mid + sx*x
    shapes.append(arrow((px - d*L/2, y), (px + d*L/2, y), 'u', 1.4))
  shapes += [line((mid, y - 20), (mid, y + 20), 'v', dash=True, width=1.6), text(mid, y + 36, 'seam: g = 0', 'v', 0.85, anchor='middle')]
  shapes += [line((70, 270), (104, 270), 'v', dash=True, width=1.6),
             text(114, 275, 'where space splits: crossing it, something changes reference frame, keeping its velocity relative to it', 'ink', 0.85)]
  return W, H, shapes


def stretched():
  """curved space round two bodies at rest: each small circle of space stretched across the potential flow, by u^2/c^2
  (much exaggerated: by u^2 here over the largest u^2 drawn), along the flow unchanged; the flow behind, faint"""
  sys.path.insert(0, ROOT)
  import numpy as np
  from engine.flow import Body, SpecialFlowCalculator
  from engine.constants import MS, AU
  W, H = 760, 430
  calc = SpecialFlowCalculator([Body(MS, x=-0.5*AU), Body(MS, x=0.5*AU)], 2, 'eikonal-exact')
  calc.warn = lambda m: None
  S, cx, cy = 140, 275, 210
  P = lambda x, y: (cx + S*x, cy - S*y)
  shapes = []
  #the flow, faint
  for k in range(24):
    a = 2*math.pi*(k + 0.5)/24
    x, y = 3.0*math.cos(a), 3.0*math.sin(a)
    pts = []
    for _ in range(3000):
      u = calc.flow(np.array([x*AU, y*AU]), calc.region(np.array([x*AU, y*AU])), 0.0)
      n = math.hypot(*u)
      if not n or min(math.hypot(x + 0.5, y), math.hypot(x - 0.5, y)) < 0.06:
        break
      x, y = x + 0.012*u[0]/n, y + 0.012*u[1]/n
      if abs(x) < 1.75 and abs(y) < 1.18:
        pts.append(P(x, y))
    if len(pts) > 4:
      shapes += poly(pts, 'faint', 0.8)
  #small circles of space, stretched across the flow
  #columns either side of the seam (x = 0), none on it, where the flow has two directions
  grid = [((i + 0.5)*0.25, j*0.25) for i in range(-7, 7) for j in range(-4, 5)]
  u2 = {}
  for x, y in grid:
    if min(math.hypot(x + 0.5, y), math.hypot(x - 0.5, y)) < 0.2 or abs(x) < 1e-9 and abs(y) < 1e-9:
      continue
    q = np.array([x*AU, y*AU])
    u = calc.flow(q, calc.region(q), 0.0)
    u2[(x, y)] = u
  top = max(float(u @ u) for u in u2.values())
  for (x, y), u in u2.items():
    a = math.atan2(-u[1], u[0])                           #the flow's direction on screen
    r0 = 8
    across = r0*(1 + 1.1*float(u @ u)/top)
    px, py = P(x, y)
    pts = [(px + r0*math.cos(t)*math.cos(a) - across*math.sin(t)*math.sin(a),
            py + r0*math.cos(t)*math.sin(a) + across*math.sin(t)*math.cos(a)) for t in [2*math.pi*k/40 for k in range(41)]]
    shapes += poly(pts, 'u', 1.1)
  shapes += [line(P(0, 1.2), P(0, -1.2), 'v', dash=True, width=1.4), text(P(0, 1.2)[0], P(0, 1.2)[1] - 8, 'seam', 'v', 0.85, anchor='middle')]
  for bx in (-0.5, 0.5):
    shapes.append(ellipse(*P(bx, 0), 13, 13, 'sun', 0, 'sun'))
  #the key: one small circle of space, enlarged - flat (dashed), and stretched across the flow
  kx, ky, r = 650, 150, 34
  shapes += poly(circle_points(kx, ky, r, 0, 2*math.pi, 60), 'faint', 1.0, dash=True)
  shapes += poly([(kx + r*math.cos(t), ky + 1.55*r*math.sin(t)) for t in [2*math.pi*k/60 for k in range(61)]], 'u', 1.6)
  shapes += [arrow((kx - 78, ky), (kx - 44, ky), 'ink', 1.6), text(kx - 82, ky + 22, 'the flow', 'ink', 0.8, anchor='middle'),
             arrow((kx, ky - r - 2), (kx, ky - 1.55*r - 2), 'v', 1.4), arrow((kx, ky + r + 2), (kx, ky + 1.55*r + 2), 'v', 1.4),
             text(kx + 12, ky - 1.55*r - 14, 'across the flow:', 'v', 0.8, anchor='middle'),
             text(kx + 12, ky - 1.55*r + 0, 'stretched by u²/c²', 'v', 0.8, anchor='middle'),
             line((kx - r, ky - 6), (kx - r, ky + 6), 'ink', width=1.2), line((kx + r, ky - 6), (kx + r, ky + 6), 'ink', width=1.2),
             text(kx, ky + 1.55*r + 34, 'along the flow: unchanged,', 'ink', 0.8, anchor='middle'),
             text(kx, ky + 1.55*r + 50, 'so shorter than across', 'ink', 0.8, anchor='middle'),
             text(kx, ky + 1.55*r + 82, 'dashed: the circle in', 'faint', 0.8, anchor='middle'),
             text(kx, ky + 1.55*r + 98, 'flat space', 'faint', 0.8, anchor='middle'),
             text(kx, ky + 1.55*r + 126, 'much exaggerated: at the', 'faint', 0.8, anchor='middle'),
             text(kx, ky + 1.55*r + 142, 'Earth\'s surface, 2 parts in 10⁸', 'faint', 0.8, anchor='middle'),
             text(W/2, 414, 'Space round two bodies at rest: along the flow, lengths are as before; across it, stretched.', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def lunarranging():
  """lunar laser ranging: laser pulses from the Earth to reflectors on the Moon and back, the Moon at angle D from the
  Sun; in flat flowing space, where the Moon is on the Sun's side of the seam (D within about 60 degrees of the Sun)
  the flow there points at the Sun, and the range comes out shorter - a term that follows D round each month"""
  W, H = 760, 420
  cx, cy, R = 340, 205, 140
  shapes = []
  #the Moon's orbit, the part on the Sun's side of the seam marked
  shapes += poly(circle_points(cx, cy, R, 0, 2*math.pi, 120), 'faint', 1.0)
  sunSide = circle_points(cx, cy, R, math.pi - math.radians(60), math.pi + math.radians(60), 60)
  shapes += poly(sunSide, 'sun', 5.0)
  #the seam between the Earth's region of flow and the Sun's (schematic): crossing the orbit 60 degrees either side
  a = math.radians(60)
  p1, p2 = (cx - R*math.cos(a), cy - R*math.sin(a)), (cx - R*math.cos(a), cy + R*math.sin(a))
  shapes += poly([(p1[0] + 30*(t - 0.5)**2*4 - 30, p1[1] - 50 + (p2[1] - p1[1] + 100)*t) for t in [k/40 for k in range(41)]], 'v', 1.4, dash=True)
  shapes += [text(p1[0] - 34, p1[1] - 56, 'seam', 'v', 0.85, anchor='middle')]
  #the Earth, the Moon at D = 35 degrees, and the laser
  D = math.radians(35)
  mx, my = cx - R*math.cos(D), cy - R*math.sin(D)
  shapes += [ellipse(cx, cy, 16, 16, 'u'), text(cx + 6, cy + 36, 'Earth', 'ink', 0.9, anchor='middle'),
             ellipse(mx, my, 9, 9, 'faint'), text(mx - 12, my - 16, 'Moon', 'ink', 0.9, anchor='end')]
  ux, uy = (mx - cx)/R, (my - cy)/R
  shapes += [arrow((cx + 18*ux, cy + 18*uy - 4), (mx - 11*ux, my - 11*uy - 4), 'v', 1.6),
             arrow((mx - 11*ux + 2, my - 11*uy + 5), (cx + 18*ux + 2, cy + 18*uy + 5), 'v', 1.6),
             text(mx + 58, my - 20, 'laser pulses,', 'v', 0.8), text(mx + 58, my - 6, 'there and back', 'v', 0.8)]
  #the angle D from the Sun's direction
  shapes += [line((cx - 20, cy), (cx - R - 40, cy), 'ink', dash=True, width=0.8)]
  shapes += poly(circle_points(cx, cy, 52, math.pi, math.pi + D, 20), 'ink', 0.9)
  shapes += [text(cx - 64, cy - 14, 'D', 'ink', 1.0, math_=True)]
  shapes += [arrow((cx - R - 50, cy), (30, cy), 'sun', 3.0), text(34, cy - 12, 'to the Sun, 1 AU', 'ink', 0.85)]
  x0 = 540
  shapes += [line((x0, 110), (x0 + 30, 110), 'sun', width=5.0), text(x0 + 40, 106, 'the Moon on the Sun\'s', 'ink', 0.85),
             text(x0 + 40, 124, 'side of the seam:', 'ink', 0.85), text(x0 + 40, 142, 'in flat flowing space,', 'ink', 0.85),
             text(x0 + 40, 160, 'the range is shorter', 'ink', 0.85),
             text(x0, 220, 'Measured: the term that', 'ink', 0.85), text(x0, 238, 'follows D is (2.8 ± 4.1) mm.', 'ink', 0.85),
             text(x0, 262, 'Flat flowing space: 11 cm.', 'ink', 0.85), text(x0, 286, 'Space stretched across', 'ink', 0.85),
             text(x0, 304, 'the flow: as general', 'ink', 0.85), text(x0, 322, 'relativity has it.', 'ink', 0.85),
             text(W/2, 400, 'Not to scale: the Moon is 384,000 km away, the Sun 150 million km.', 'faint', 0.85, anchor='middle')]
  return W, H, shapes


def jupiterlight():
  """light past Jupiter as radio telescopes see it: two sources, one whose light passes close to Jupiter and one far
  from it, and the angle between them at the telescope; in general relativity the bending with the Sun and Jupiter
  together is the two bendings added, in flat flowing space it is not"""
  W, H = 760, 400
  shapes = []
  tx, ty = 650, 190                      #the telescope
  jx, jy = 380, 222                      #Jupiter, below the ray passing it
  #the ray passing Jupiter, bent towards it; the reference ray, far from it
  near = [(60 + 630*t, 160 + 30*(1 - math.cos(math.pi*t))/2 + 18*math.exp(-((60 + 630*t - jx)/90)**2)*0) for t in [k/60 for k in range(61)]]
  bend = lambda x: 165 + 25*(1/(1 + math.exp(-(x - jx)/30)))
  near = [(x, bend(x)) for x in range(60, tx + 1, 10)]
  shapes += poly(near, 'v', 1.8)
  far = [(x, 60 + (ty - 60)*(x - 60)/(tx - 60)) for x in range(60, tx + 1, 10)]
  shapes += poly(far, 'v', 1.2, dash=True)
  shapes += [ellipse(jx, jy, 22, 22, 'sun', 0, 'sun'), text(jx, jy + 44, 'Jupiter', 'ink', 0.9, anchor='middle'),
             ellipse(60, 165, 5, 5, 'v'), text(60, 152, 'a source', 'ink', 0.8, anchor='middle'),
             ellipse(60, 60, 5, 5, 'v'), text(60, 47, 'a reference source', 'ink', 0.8, anchor='middle'),
             rect(tx - 8, ty - 8, 16, 16, fill='u', colour='u'), text(tx, ty + 30, 'radio telescopes', 'ink', 0.85, anchor='middle'),
             text(tx, ty + 48, 'on the Earth', 'ink', 0.85, anchor='middle')]
  shapes += poly(circle_points(tx, ty, 70, math.pi + 0.035, math.pi + math.atan2(ty - 60, tx - 60), 20), 'ink', 0.9)
  shapes += [text(tx - 60, ty - 62, 'the angle', 'ink', 0.8, anchor='end'), text(tx - 60, ty - 48, 'between them', 'ink', 0.8, anchor='end')]
  shapes += [arrow((jx + 140, 290), (jx + 140, 345), 'sun', 3.0), text(jx + 150, 330, 'to the Sun, 5.2 AU', 'ink', 0.85)]
  shapes += [text(40, 300, 'General relativity: the bending with the Sun and', 'ink', 0.85),
             text(40, 318, 'Jupiter together is each one\'s bending added.', 'ink', 0.85),
             text(40, 342, 'Flat flowing space: 300–400 µas more.', 'ink', 0.85),
             text(40, 360, 'Radio telescopes measure positions to under 10 µas.', 'ink', 0.85),
             text(W - 20, 385, 'the bending much exaggerated', 'faint', 0.8, anchor='end')]
  return W, H, shapes


def peeling():
  """outgoing light near a black hole's horizon, in the flow's time (exact general relativity): space falls in (faint);
  light sent out from just outside the horizon barely gains on the hole at first, its distance from the horizon
  growing tenfold every 4.6 rs/c - peeling away exponentially; light sent out from inside is carried in"""
  W, H = 760, 440
  PX, PT, X0, Y0 = 330, 17, 60, 390          #pixels per rs, per rs/c; r = 0.8 rs at X0; t = 0 at Y0
  P = lambda r, t: (X0 + (r - 0.8)*PX, Y0 - t*PT)
  RMAX, TMAX = 2.1, 21
  F = lambda r: (lambda s: s*s/2 + s + math.log(abs(s - 1)))(math.sqrt(r))
  shapes = [arrow(P(0.8, 0), P(RMAX + 0.04, 0), 'ink', 1.0), arrow(P(0.8, 0), P(0.8, TMAX + 0.6), 'ink', 1.0),
            text(*P(RMAX + 0.04, -2.6), 'r (rₛ)', 'ink', 0.9, anchor='end'), text(P(0.8, 0)[0] - 8, P(0, TMAX)[1], 't (rₛ/c)', 'ink', 0.9, anchor='end')]
  for r in (1.0, 1.5, 2.0):
    shapes += [line(P(r, 0), P(r, -0.35), 'ink', width=0.8), text(P(r, 0)[0], P(r, -1.4)[1], '%g' % r, 'ink', 0.8, anchor='middle')]
  for t in (5, 10, 15, 20):
    shapes += [line(P(0.8, t), (P(0.8, t)[0] - 6, P(0.8, t)[1]), 'ink', width=0.8), text(P(0.8, t)[0] - 10, P(0.8, t)[1] + 4, '%d' % t, 'ink', 0.8, anchor='end')]
  #space falling in: r^1.5 = 1.5 (c0 - t)
  for c0 in range(2, 40, 3):
    pts = []
    for k in range(200):
      r = 0.8 + (RMAX - 0.8)*k/199
      t = c0 - (2/3)*r**1.5
      if 0 <= t <= TMAX:
        pts.append(P(r, t))
    if len(pts) > 1:
      shapes += poly(pts, 'faint', 0.8)
  shapes += [line(P(1, 0), P(1, TMAX), 'ink', dash=True, width=1.2), text(P(1, TMAX)[0] + 6, P(1, TMAX)[1] + 4, 'horizon', 'ink', 0.85)]
  #outgoing light, exact: t = 2[F(r) - F(r0)]
  for eps in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001, 0.0003):
    r0 = 1 + eps
    pts = []
    for k in range(400):
      r = r0 + (RMAX - r0)*(k/399)**2
      t = 2*(F(r) - F(r0))
      if t <= TMAX:
        pts.append(P(r, t))
    shapes += poly(pts, 'v', 1.5)
  for r0 in (0.97, 0.9):              #from inside: carried in
    pts = []
    for k in range(200):
      r = r0 - (r0 - 0.8)*k/199
      t = 2*(F(r) - F(r0))
      if 0 <= t <= TMAX:
        pts.append(P(r, t))
    shapes += poly(pts, 'u', 1.5)
  x0 = 545
  shapes += [line((x0, 90), (x0 + 30, 90), 'v', width=1.5), text(x0 + 38, 86, 'light sent out from', 'ink', 0.85),
             text(x0 + 38, 104, 'just outside', 'ink', 0.85),
             line((x0, 140), (x0 + 30, 140), 'u', width=1.5), text(x0 + 38, 136, 'light sent out from', 'ink', 0.85),
             text(x0 + 38, 154, 'inside: carried in', 'ink', 0.85),
             line((x0, 190), (x0 + 30, 190), 'faint', width=0.8), text(x0 + 38, 195, 'space falling in', 'ink', 0.85),
             text(x0, 250, 'Near the horizon, light\'s', 'ink', 0.85), text(x0, 268, 'distance from it grows', 'ink', 0.85),
             text(x0, 286, 'by a factor of e every', 'ink', 0.85), text(x0, 304, '2 rₛ/c: the rate the', 'ink', 0.85),
             text(x0, 322, 'inflow speeds up across', 'ink', 0.85), text(x0, 340, 'the horizon, c/2rₛ.', 'ink', 0.85)]
  return W, H, shapes


def gathering():
  """light sent in near a white hole's horizon, in the white hole's time (exact general relativity), the mirror of
  peeling: space flows out (faint); light sent in from outside creeps towards the horizon, its distance from it
  shrinking tenfold every 4.6 rs/c; light sent in from inside is carried out towards it in the same way"""
  W, H = 760, 440
  PX, PT, X0, Y0 = 330, 17, 60, 390          #pixels per rs, per rs/c; r = 0.8 rs at X0; t = 0 at Y0
  P = lambda r, t: (X0 + (r - 0.8)*PX, Y0 - t*PT)
  RMAX, TMAX = 2.1, 21
  F = lambda r: (lambda s: s*s/2 + s + math.log(abs(s - 1)))(math.sqrt(r))
  shapes = [arrow(P(0.8, 0), P(RMAX + 0.04, 0), 'ink', 1.0), arrow(P(0.8, 0), P(0.8, TMAX + 0.6), 'ink', 1.0),
            text(*P(RMAX + 0.04, -2.6), 'r (rₛ)', 'ink', 0.9, anchor='end'), text(P(0.8, 0)[0] - 8, P(0, TMAX)[1], 't (rₛ/c)', 'ink', 0.9, anchor='end')]
  for r in (1.0, 1.5, 2.0):
    shapes += [line(P(r, 0), P(r, -0.35), 'ink', width=0.8), text(P(r, 0)[0], P(r, -1.4)[1], '%g' % r, 'ink', 0.8, anchor='middle')]
  for t in (5, 10, 15, 20):
    shapes += [line(P(0.8, t), (P(0.8, t)[0] - 6, P(0.8, t)[1]), 'ink', width=0.8), text(P(0.8, t)[0] - 10, P(0.8, t)[1] + 4, '%d' % t, 'ink', 0.8, anchor='end')]
  #space flowing out: r^1.5 = 1.5 (t - c0)
  for c0 in range(-40, 21, 3):
    pts = []
    for k in range(200):
      r = 0.8 + (RMAX - 0.8)*k/199
      t = c0 + (2/3)*r**1.5
      if 0 <= t <= TMAX:
        pts.append(P(r, t))
    if len(pts) > 1:
      shapes += poly(pts, 'faint', 0.8)
  shapes += [line(P(1, 0), P(1, TMAX), 'ink', dash=True, width=1.2), text(P(1, TMAX)[0] + 6, P(1, TMAX)[1] + 4, 'horizon', 'ink', 0.85)]
  #light sent in, exact: t = 2[F(r0) - F(r)], from outside and from inside
  for r0, colour in ((2.1, 'v'), (1.8, 'v'), (1.5, 'v'), (1.25, 'v'), (0.8, 'u'), (0.9, 'u')):
    pts = []
    for k in range(400):
      r = r0 + (1 - r0)*(1 - 10**(-7*k/399))
      t = 2*(F(r0) - F(r))
      if t <= TMAX:
        pts.append(P(r, t))
    shapes += poly(pts, colour, 1.5)
  x0 = 545
  shapes += [line((x0, 90), (x0 + 30, 90), 'v', width=1.5), text(x0 + 38, 86, 'light sent in from', 'ink', 0.85),
             text(x0 + 38, 104, 'outside', 'ink', 0.85),
             line((x0, 140), (x0 + 30, 140), 'u', width=1.5), text(x0 + 38, 136, 'light sent in from', 'ink', 0.85),
             text(x0 + 38, 154, 'inside: carried out', 'ink', 0.85),
             line((x0, 190), (x0 + 30, 190), 'faint', width=0.8), text(x0 + 38, 195, 'space flowing out', 'ink', 0.85),
             text(x0, 250, 'Near the horizon, light\'s', 'ink', 0.85), text(x0, 268, 'distance from it shrinks', 'ink', 0.85),
             text(x0, 286, 'by a factor of e every', 'ink', 0.85), text(x0, 304, '2 rₛ/c, from both sides:', 'ink', 0.85),
             text(x0, 322, 'the same rate at which', 'ink', 0.85), text(x0, 340, 'light peels off a black', 'ink', 0.85),
             text(x0, 358, 'hole\'s horizon.', 'ink', 0.85)]
  return W, H, shapes


def pairs():
  """where the radiation's energy comes from: a pair from the vacuum's fluctuations at the horizon, one escaping with
  positive energy, its partner carried in with negative energy (as measured far away), so the hole's mass falls"""
  W, H = 760, 330
  hx, y = 330, 150
  shapes = [rect(40, 60, hx - 40, 180, fill='fill', colour='fill'), text(160, 200, 'inside the horizon', 'ink', 0.85, anchor='middle'),
            line((hx, 50), (hx, 250), 'ink', dash=True, width=1.4), text(hx, 40, 'horizon', 'ink', 0.85, anchor='middle')]
  for x in (90, 170, 250, 410, 500, 600, 690):
    for yy in (80, 220):
      L = 46*math.sqrt(140/max(abs(x - 40), 60))
      shapes.append(arrow((x, yy), (x - L, yy), 'u', 1.2))
  #the pair, just outside
  px = hx + 22
  shapes += [ellipse(px, y, 5, 5, 'ink'), text(px + 6, y + 30, 'a pair from the', 'ink', 0.8), text(px + 6, y + 46, 'vacuum\'s fluctuations', 'ink', 0.8)]
  wig = lambda xa, xb: [(xa + (xb - xa)*k/60, y - 2 + 5*math.sin(k/60*(xb - xa)/9)) for k in range(61)]
  shapes += poly(wig(px + 8, px + 230), 'v', 1.6) + [arrow((px + 222, y - 2), (px + 240, y - 2), 'v', 1.6)]
  shapes += poly(wig(px - 8, px - 200), 'u', 1.6) + [arrow((px - 192, y - 2), (px - 210, y - 2), 'u', 1.6)]
  shapes += [text(px + 120, y - 22, 'escapes: positive energy', 'v', 0.85, anchor='middle'),
             text(px + 120, y - 6, '', 'v', 0.85, anchor='middle'),
             text(px - 110, y - 22, 'carried in: negative energy', 'u', 0.85, anchor='middle'),
             text(W/2, 290, 'Each pair adds up to nothing. What escapes is the radiation; what falls in lowers the hole\'s mass by the same.',
                  'ink', 0.85, anchor='middle'),
             arrow((60, 312), (94, 312), 'u', 1.2), text(104, 317, 'space flowing in (energies as measured far away)', 'ink', 0.85)]
  return W, H, shapes


def dumbhole():
  """Unruh's dumb hole: a fluid speeding up through a narrowing channel; where it outruns sound there is a sonic
  horizon, beyond which sound sent upstream is swept downstream - the fluid's black hole"""
  W, H = 760, 330
  y0, top, bottom = 150, 60, 240
  width = lambda x: 90 - 60/(1 + math.exp(-(x - 330)/50))       #the channel's half width, narrowing downstream
  shapes = []
  shapes += poly([(x, y0 - width(x)) for x in range(40, 721, 10)], 'ink', 1.6)
  shapes += poly([(x, y0 + width(x)) for x in range(40, 721, 10)], 'ink', 1.6)
  speed = lambda x: 90/width(x)                                   #the flow speeds up as the channel narrows
  sonic = next(x for x in range(40, 721) if speed(x) >= 2.0)
  for x in range(70, 711, 64):
    L = 14*speed(x)
    shapes.append(arrow((x - L/2, y0), (x + L/2, y0), 'u', 1.3))
  shapes += [line((sonic, y0 - width(sonic) - 14), (sonic, y0 + width(sonic) + 14), 'v', dash=True, width=1.5),
             text(sonic, y0 - width(sonic) - 22, 'sonic horizon', 'v', 0.85, anchor='middle')]
  #sound sent upstream: makes it out on the slow side, swept back on the fast side
  for x, ok in ((200, True), (560, False)):
    yy = y0 + 32
    if ok:
      shapes += poly(circle_points(x, yy, 10, math.pi/2, 3*math.pi/2, 12), 'v', 1.2) + [arrow((x - 14, yy), (x - 44, yy), 'v', 1.2)]
      shapes += [text(x - 30, yy + 24, 'sound gets upstream', 'ink', 0.8, anchor='middle')]
    else:
      shapes += poly(circle_points(x, yy, 10, math.pi/2, 3*math.pi/2, 12), 'v', 1.2) + [arrow((x + 4, yy + 10), (x + 34, yy + 10), 'v', 1.2)]
      shapes += [text(x + 10, yy + 34, 'sound sent upstream', 'ink', 0.8, anchor='middle'), text(x + 10, yy + 50, 'is swept down', 'ink', 0.8, anchor='middle')]
  shapes += [text(40, 30, 'flow speeding up as the channel narrows', 'ink', 0.85),
             text(W/2, 305, 'A dumb hole (Unruh, 1981): sound plays the part of light, and the moving fluid the part of flowing space.',
                  'ink', 0.85, anchor='middle')]
  return W, H, shapes


def carrying():
  """a ball let go beside the moving Earth, both panels seen from the Earth (which moves up the page at V). left, the
  flow's pattern taken along: the space streams past at -V, bent in towards the Earth, and the ball, moving through it
  at V, is thrown forward and over the top (its path from studies/moving_bodies.py, let go one Earth radius up);
  right, the space carried: from the Earth it falls straight in, and the ball falls straight down"""
  W, H = 760, 440
  R = 30                                     #the Earth's radius, px
  V, s0 = 29.78, 11.19                       #km/s: the Earth's speed, and the escape speed at its surface
  #the ball's path taken along, in Earth radii from the Earth (moving_bodies.py, from 0 deg, every 300 s)
  path = [(-2.0, 0.0), (-1.98, 0.13), (-1.90, 0.52), (-1.67, 1.13), (-1.25, 1.86), (-0.67, 2.56), (-0.02, 3.18),
          (0.64, 3.73), (1.27, 4.21)]
  shapes = []
  for left, carried, title in ((20, False, 'the pattern taken along'), (390, True, 'the space carried')):
    ex, ey = left + 150, 250
    shapes += [text(left + 175, 34, title, 'ink', 0.95, anchor='middle', bold=True)]
    for gx in range(-4, 5):
      for gy in range(-5, 4):
        x, y = gx*0.9, gy*0.9 + 0.45           #in Earth radii; y up the page
        r = math.hypot(x, y)
        if r < 1.35 or abs(x) > 4.4 or y > 4.6 or y < -4.4:
          continue
        s = s0/math.sqrt(r)
        ux, uy = -s*x/r, -s*y/r
        if not carried:
          uy -= V
        k = (24/V) if not carried else (24/s0)
        px, py = ex + x*R, ey - y*R
        shapes.append(arrow((px, py), (px + ux*k, py - uy*k), 'faint', 1.1))
    shapes += [ellipse(ex, ey, R, R, 'u'), text(ex, ey + 5, 'Earth', 'fill', 0.8, anchor='middle')]
    bx, by = ex - 2*R, ey
    if carried:
      shapes.append(arrow((bx + 6, by), (ex - R - 3, by), 'w', 2.2))
      shapes.append(text(bx - 10, by + 26, 'falls straight', 'w', 0.85, anchor='end'))
      shapes.append(text(bx - 10, by + 42, 'down', 'w', 0.85, anchor='end'))
    else:
      pts = [(ex + x*R, ey - y*R) for x, y in path]
      shapes += poly(pts[:-1], 'w', 2.2, dash=True) + [arrow(pts[-2], pts[-1], 'w', 2.2)]
      shapes.append(text(bx - 8, by + 22, 'thrown forward', 'w', 0.85, anchor='end'))
      shapes.append(text(bx - 8, by + 38, 'and over the top', 'w', 0.85, anchor='end'))
    shapes += [ellipse(bx, by, 6, 6, 'w'), text(bx - 10, by + 5, 'ball', 'ink', 0.8, anchor='end')]
    shapes += [arrow((left + 330, ey + 20), (left + 330, ey - 40), 'ink', 2.0),
               text(left + 330, ey + 40, 'the Earth', 'ink', 0.8, anchor='middle'),
               text(left + 330, ey + 56, 'moves at V', 'ink', 0.8, anchor='middle')]
  shapes += [arrow((40, 418), (70, 418), 'faint', 1.1), text(78, 423, 'the space, as seen from the Earth', 'ink', 0.85),
             ellipse(410, 418, 6, 6, 'w'), text(424, 423, 'a ball let go at rest beside the Earth', 'ink', 0.85)]
  return W, H, shapes


def grazing():
  """light grazing the Sun on its way to the Earth: undeflected it would go straight on; general relativity bends it
  towards the Sun (870 mas at 2 solar radii); the turning flow, its space squeezed, bends it 9.6 mas less (both
  exaggerated)"""
  W, H = 760, 330
  sx, sy, R = 300, 210, 46
  b = sy - R - 24                              #the ray's closest approach, px
  shapes = [ellipse(sx, sy, R, R, 'sun', 0, 'sun'), text(sx, sy + 5, 'Sun', 'ink', 0.9, anchor='middle'),
            text(30, b - 30, 'a radio signal', 'ink', 0.85), text(30, b - 14, 'from a spacecraft', 'ink', 0.85)]
  x0, x1 = 40, 600
  shapes += [line((x0, b), (x1, b), 'faint', dash=True, width=1.0), text(x1, b - 8, 'undeflected', 'ink', 0.8, anchor='end')]
  W = 800
  def ray(bend):
    pts = []
    for k in range(121):
      x = x0 + (x1 - x0)*k/120
      d = (x - sx)/90.0
      y = b + 90*bend*(d + math.sqrt(1 + d*d))/2   #straight before, turned by bend (as a slope) after
      pts.append((x, y))
    return pts
  gr, turning = ray(0.17), ray(0.11)
  shapes += poly(gr[:-1], 'v', 2.2) + [arrow(gr[-2], gr[-1], 'v', 2.2)]
  shapes += poly(turning[:-1], 'u', 2.0, dash=True) + [arrow(turning[-2], turning[-1], 'u', 2.0, dash=True)]
  shapes += [text(x1 + 12, gr[-1][1] + 5, 'general relativity: 870 mas', 'v', 0.85),
             text(x1 + 12, turning[-1][1] + 5, 'the turning flow: 9.6 mas less', 'u', 0.85),
             text(x1 + 12, gr[-1][1] + 30, '(on to the Earth)', 'ink', 0.8),
             line((sx, sy - R), (sx, b), 'ink', width=0.8), text(sx - 8, sy - R - 4, '2 solar radii from its centre', 'ink', 0.75, anchor='end'),
             text(W/2, H - 12, 'Bends exaggerated, and the turning flow\'s shortfall far more so.', 'ink', 0.8, anchor='middle')]
  return W, H, shapes


def desitter():
  """the Moon's orbit as a gyroscope carried round the Sun: at four places on the Earth's orbit, a quarter of a year
  apart, the Moon's orbit's long axis is drawn against a fixed direction; it turns a little each time (de Sitter's
  precession, 19.2 mas a year, hugely exaggerated). the turning flow's Moon turns half as much"""
  W, H = 800, 460
  sx, sy, A = 290, 230, 170
  shapes = poly(circle_points(sx, sy, A, 0, 2*math.pi, 120), 'faint', 1.0, dash=True)
  shapes += [ellipse(sx, sy, 30, 30, 'sun', 0, 'sun'), text(sx, sy + 5, 'Sun', 'ink', 0.85, anchor='middle')]
  for k, place in enumerate((0.0, -0.5*math.pi, -math.pi, -1.5*math.pi)):
    ex, ey = sx + A*math.cos(place), sy + A*math.sin(place)
    turn = math.radians(12*k)                  #the axis, turned a little more each quarter (exaggerated)
    shapes += [line((ex - 40, ey), (ex + 40, ey), 'faint', dash=True, width=0.8)]
    pts = [(ex + 38*math.cos(a)*math.cos(turn) - 22*math.sin(a)*math.sin(turn),
            ey - 38*math.cos(a)*math.sin(turn) - 22*math.sin(a)*math.cos(turn)) for a in [2*math.pi*k/59 for k in range(60)]]
    shapes += poly(pts, 'w', 1.6)
    c, s_ = math.cos(turn), math.sin(turn)
    shapes += [line((ex - 38*c, ey + 38*s_), (ex + 38*c, ey - 38*s_), 'v', width=1.8), ellipse(ex, ey, 7, 7, 'u')]
  shapes += [arrow((sx + A*math.cos(0.35), sy - A*math.sin(0.35)), (sx + A*math.cos(0.6), sy - A*math.sin(0.6)), 'ink', 1.4),
             text(sx + A*math.cos(0.6) + 8, sy - A*math.sin(0.6) - 8, 'a year round', 'ink', 0.8)]
  x0 = 580
  shapes += [line((x0, 110), (x0 + 30, 110), 'v', width=1.8), text(x0 + 38, 114, 'the Moon\'s orbit\'s long axis', 'ink', 0.85),
             line((x0, 140), (x0 + 30, 140), 'faint', dash=True, width=0.8), text(x0 + 38, 144, 'a fixed direction', 'ink', 0.85),
             text(x0, 200, 'Each quarter of a year the', 'ink', 0.85), text(x0, 218, 'axis has turned a little', 'ink', 0.85),
             text(x0, 236, 'further: 19.2 mas a year in', 'ink', 0.85), text(x0, 254, 'general relativity, beyond', 'ink', 0.85),
             text(x0, 272, 'Newton. The turning flow\'s', 'ink', 0.85), text(x0, 290, 'Moon turns half as much.', 'ink', 0.85),
             text(x0, 326, '(Hugely exaggerated.)', 'ink', 0.8)]
  return W, H, shapes


def jupiterrays():
  """light past a moving Jupiter, as radio telescopes measured it in 2002: a quasar far away, two rays to one
  observer - one passing Jupiter close, one 100 Jupiter radii out - and the angle between them where they arrive.
  part of the near ray's bending comes from Jupiter's motion"""
  W, H = 760, 340
  jx, jy, R = 330, 200, 22
  qx, qy = 30, 140
  ox, oy = 720, 140
  shapes = [text(qx, qy - 22, 'a quasar', 'ink', 0.85), text(qx, qy - 6, 'far away', 'ink', 0.85),
            ellipse(qx + 6, qy + 10, 5, 5, 'ink')]
  near = [(qx + 6, qy + 10), (jx - 12, jy - R - 10), (jx + 12, jy - R - 10), (ox, oy)]
  far = [(qx + 6, qy + 10), (jx, 60), (ox, oy)]
  def smooth(pts):
    out = []
    for i in range(len(pts) - 1):
      for k in range(20):
        f = k/20
        out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0])*f, pts[i][1] + (pts[i + 1][1] - pts[i][1])*f))
    return out + [pts[-1]]
  a, b2 = smooth(near), smooth(far)
  shapes += poly(a[:-1], 'v', 2.0) + [arrow(a[-2], a[-1], 'v', 2.0)]
  shapes += poly(b2[:-1], 'w', 1.6, dash=True) + [arrow(b2[-2], b2[-1], 'w', 1.6, dash=True)]
  shapes += [ellipse(jx, jy, R, R, 'sun', 0, 'sun'), text(jx, jy + 5, 'Jupiter', 'ink', 0.8, anchor='middle'),
             arrow((jx + R + 8, jy + 30), (jx + R + 58, jy + 30), 'ink', 1.8), text(jx + R + 64, jy + 35, '13 km/s', 'ink', 0.8),
             text(jx + 40, jy - R + 14, 'passing 1 to 10 Jupiter radii out', 'v', 0.8),
             text(jx, 50, 'a reference ray, 100 Jupiter radii out', 'w', 0.8, anchor='middle'),
             ellipse(ox, oy, 7, 7, 'u'), text(ox, oy + 26, 'radio', 'ink', 0.8, anchor='middle'),
             text(ox, oy + 42, 'telescopes', 'ink', 0.8, anchor='middle'),
             text(ox + 2, oy - 36, 'the angle', 'ink', 0.8, anchor='middle'), text(ox + 2, oy - 20, 'between them', 'ink', 0.8, anchor='middle'),
             text(W/2, H - 12, 'Not to scale. Part of the near ray\'s bending, about 50 µas, comes from Jupiter\'s motion.', 'ink', 0.8, anchor='middle')]
  return W, H, shapes


def binarypair(ax, ay, bx, by, ra, rb, shapes, own=(True, True), faint=False):
  """two bodies with inflow round each: own[i] False draws body i's flow dashed and faint (left out)"""
  for (cx, cy, r, keep) in ((ax, ay, ra, own[0]), (bx, by, rb, own[1])):
    for k in range(10):
      a = 2*math.pi*k/10 + 0.3
      for d in (r + 26, r + 56):
        x, y = cx + d*math.cos(a), cy + d*math.sin(a)
        L = 20*math.sqrt((r + 26)/d)
        if keep:
          shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.1))
        else:
          shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'faint', 0.8, dash=True))


def selfmoving():
  """two bodies going round each other, each moved by the flow: each has its own flow, and moves through the
  space the other's flow makes; what it does in its own flow, where the flow is fastest, is the question"""
  W, H = 800, 380
  shapes = [text(W/2, 30, 'two bodies going round each other, each moved by the flow', 'ink', 0.9, anchor='middle')]
  cx, cy = 360, 200
  shapes += poly(circle_points(cx, cy, 110, 0, 2*math.pi, 100), 'faint', 1.0, dash=True)
  ax, ay, bx, by = cx - 110, cy, cx + 110, cy
  binarypair(ax, ay, bx, by, 18, 18, shapes)
  shapes += [ellipse(ax, ay, 18, 18, 'sun', 0, 'sun'), ellipse(bx, by, 18, 18, 'sun', 0, 'sun'),
             text(ax, ay + 5, 'A', 'ink', 0.9, anchor='middle'), text(bx, by + 5, 'B', 'ink', 0.9, anchor='middle'),
             arrow((ax, ay - 26), (ax, ay - 90), 'v', 2.2), arrow((bx, by + 26), (bx, by + 90), 'v', 2.2),
             text(ax - 10, ay - 70, 'v', 'v', 1.1, anchor='end', math_=True), text(bx + 10, by + 76, 'v', 'v', 1.1, math_=True),
             text(570, 120, 'Each body moves through', 'ink', 0.85), text(570, 138, 'the space round it. But', 'ink', 0.85),
             text(570, 156, 'much of that space is', 'ink', 0.85), text(570, 174, 'its own flow, falling in', 'ink', 0.85),
             text(570, 192, 'faster and faster the', 'ink', 0.85), text(570, 210, 'closer it gets. How does', 'ink', 0.85),
             text(570, 228, 'a body move in its own', 'ink', 0.85), text(570, 246, 'flow?', 'ink', 0.85),
             arrow((40, 350), (70, 350), 'u', 1.1), text(78, 355, 'space flowing in', 'ink', 0.85),
             arrow((260, 350), (290, 350), 'v', 2.0), text(298, 355, 'the body\'s velocity', 'ink', 0.85)]
  return W, H, shapes


def othersflow():
  """each body in the others' flow: two panels, the same pair; in each, one body moves as a test body in the
  other's flow, its own flow left out (dashed)"""
  W, H = 760, 360
  shapes = []
  for left, which in ((20, 0), (390, 1)):
    ax, ay, bx, by = left + 95, 180, left + 255, 180
    title = 'A moves in B\'s flow' if which == 0 else 'B moves in A\'s flow'
    shapes.append(text(left + 175, 34, title, 'ink', 0.95, anchor='middle', bold=True))
    binarypair(ax, ay, bx, by, 16, 16, shapes, own=(which == 1, which == 0))
    shapes += [ellipse(ax, ay, 16, 16, 'sun', 0, 'sun'), ellipse(bx, by, 16, 16, 'sun', 0, 'sun'),
               text(ax, ay + 5, 'A', 'ink', 0.9, anchor='middle'), text(bx, by + 5, 'B', 'ink', 0.9, anchor='middle')]
    mx = ax if which == 0 else bx
    shapes += [poly(circle_points(mx, ay, 24, 0, 2*math.pi, 40), 'v', 2.0)[0]]
  shapes += [arrow((40, 320), (70, 320), 'u', 1.1), text(78, 325, 'the flow the body moves in', 'ink', 0.85),
             arrow((330, 320), (360, 320), 'faint', 0.8, dash=True), text(368, 325, 'its own flow, left out', 'ink', 0.85),
             text(626, 325, 'the body moving', 'ink', 0.85)] + poly(circle_points(610, 320, 9, 0, 2*math.pi, 30), 'v', 2.0)
  return W, H, shapes


def ownspace():
  """a body moving with its own space: the flow round a body moving at v is v plus its own inflow, equal from every
  side; averaged over a small sphere round the body, the inflow cancels and what is left is v. left, the two parts of
  the flow round the moving body (the inflow drawn alone, and v); right, their average"""
  W, H = 760, 360
  shapes = [text(200, 34, 'round a moving body: its velocity, plus its inflow', 'ink', 0.95, anchor='middle', bold=True),
            text(570, 34, 'averaged over a small circle round it', 'ink', 0.95, anchor='middle', bold=True)]
  bx, by, R = 200, 190, 18
  V = (24, -13)
  for k in range(12):
    a = 2*math.pi*k/12 + 0.1
    for d in (48, 92):
      x, y = bx + d*math.cos(a), by + d*math.sin(a)
      L = 30*math.sqrt(48/d)
      ux, uy = -L*math.cos(a), -L*math.sin(a)
      shapes.append(arrow((x, y), (x + ux, y + uy), 'u', 1.1))
  shapes += poly(circle_points(bx, by, 48, 0, 2*math.pi, 60), 'faint', 1.0, dash=True)
  shapes += [ellipse(bx, by, R, R, 'sun', 0, 'sun'), arrow((bx + R + 4, by - 2), (bx + R + 4 + V[0]*1.6, by - 2 + V[1]*1.6), 'v', 2.4),
             text(bx + R + 8 + V[0]*1.6, by - 8 + V[1]*1.6, 'v', 'v', 1.1, math_=True)]
  cx, cy = 570, 190
  shapes += [text(cx - 110, cy - 70, 'its own inflow, the same', 'ink', 0.85), text(cx - 110, cy - 52, 'from every side: cancels', 'ink', 0.85),
             text(cx - 110, cy + 70, 'what is left: the body\'s', 'ink', 0.85), text(cx - 110, cy + 88, 'own velocity', 'ink', 0.85),
             ellipse(cx, cy, R, R, 'sun', 0, 'sun'), arrow((cx + R + 4, cy - 2), (cx + R + 4 + V[0]*1.6, cy - 2 + V[1]*1.6), 'v', 2.4),
             text(cx + R + 8 + V[0]*1.6, cy - 8 + V[1]*1.6, 'v', 'v', 1.1, math_=True)]
  shapes += poly(circle_points(cx, cy, 48, 0, 2*math.pi, 60), 'faint', 1.0, dash=True)
  shapes += [arrow((330, 190), (420, 190), 'ink', 1.6),
             text(W/2, 330, 'So a body moves with the space it is in, averaged round it: the rule general relativity uses.', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def squeeze():
  """the turning flow round the Sun: its paths' energy is the constant J chosen for the Earth, so u^2 = 2GM/r + 2J
  falls short of the escape speed's 2GM/r by the same amount everywhere, and reaches zero at 2/3 AU, where the Sun's
  flow stops; light passing the Sun goes through squeezed space and is bent less"""
  W, H = 760, 390
  X0, X1, Y0, Y1 = 90, 560, 320, 50                   #plot box: r 0.05 to 1 AU, u^2 in units of 2GM/AU, 0 to 6
  rmin, rmax, top = 0.08, 1.0, 6.0
  P = lambda r, v: (X0 + (r - rmin)/(rmax - rmin)*(X1 - X0), Y0 - v/top*(Y0 - Y1))
  J = -1.5                                            #2J in units of 2GM/AU: -3/2 GM/a over GM/a, the turning flow's
  shapes = [arrow((X0, Y0), (X1 + 14, Y0), 'ink', 1.0), arrow((X0, Y0), (X0, Y1 - 14), 'ink', 1.0),
            text((X0 + X1)/2, Y0 + 46, 'distance from the Sun (AU)', 'ink', 0.85, anchor='middle'),
            text(X0 - 10, Y1 - 20, 'u² (the speed of space, squared)', 'ink', 0.85)]
  for r in (0.25, 0.5, 0.75, 1.0):
    shapes += [line(P(r, 0), (P(r, 0)[0], Y0 + 6), 'ink', width=0.8), text(P(r, 0)[0], Y0 + 22, '%g' % r, 'ink', 0.8, anchor='middle')]
  esc = [P(r, 1/r) for r in [rmin + (rmax - rmin)*k/200 for k in range(201)] if 1/r <= top]
  turn = [P(r, 1/r + J) for r in [rmin + (rmax - rmin)*k/200 for k in range(201)] if 0 <= 1/r + J <= top]
  shapes += poly(esc, 'u', 1.6, dash=True) + poly(turn, 'u', 2.2)
  r0 = 2/3
  shapes += [line(P(r0, 0), P(r0, 2.2), 'v', dash=True, width=1.2), text(P(r0, 0)[0] + 6, P(0, 2.4)[1], '2/3 AU: the Sun\'s', 'v', 0.85),
             text(P(r0, 0)[0] + 6, P(0, 2.4)[1] + 16, 'flow stops', 'v', 0.85),
             arrow(P(0.2, 1/0.2), P(0.2, 1/0.2 + J), 'v', 1.4), text(P(0.2, 0)[0] + 14, P(0, 1/0.2 - 0.6)[1], '2J: the same', 'v', 0.85),
             text(P(0.2, 0)[0] + 14, P(0, 1/0.2 - 0.6)[1] + 16, 'everywhere', 'v', 0.85)]
  x0 = 590
  shapes += [line((x0, 110), (x0 + 30, 110), 'u', dash=True, width=1.6), text(x0 + 38, 106, 'the escape speed:', 'ink', 0.85),
             text(x0 + 38, 124, '2GM/r', 'ink', 0.85),
             line((x0, 170), (x0 + 30, 170), 'u', width=2.2), text(x0 + 38, 166, 'the turning flow:', 'ink', 0.85),
             text(x0 + 38, 184, '2GM/r + 2J', 'ink', 0.85),
             text(x0, 240, 'Space round the Sun', 'ink', 0.85), text(x0, 258, 'falls slower than its', 'ink', 0.85),
             text(x0, 276, 'escape speed: light', 'ink', 0.85), text(x0, 294, 'through it is bent', 'ink', 0.85),
             text(x0, 312, '9.6 mas less.', 'ink', 0.85)]
  return W, H, shapes


def onepotential():
  """the turning flow against one potential: left, the turning flow's paths share an energy J below zero, chosen for
  the Earth, so the Sun's flow stops at 2/3 AU and the Earth's region reaches far round it; right, J = 0: Bernoulli's
  equation with no constant, the Sun's flow reaching everywhere and the Earth's region only its own"""
  W, H = 760, 400
  shapes = []
  for left, one, title in ((20, False, 'the turning flow: energy J, chosen for the Earth'), (390, True, 'one potential: no constant, J = 0')):
    sx, sy = left + 125, 190
    ex, ey = left + 290, 190
    reach = 110
    shapes.append(text(left + 175, 34, title, 'ink', 0.9, anchor='middle'))
    seam = 40 if one else 55
    for k in range(14):
      a = 2*math.pi*k/14 + 0.15
      for r in (45, 75, 105, 135):
        if not one and r > reach - 8:
          continue
        x, y = sx + r*math.cos(a), sy + r*math.sin(a)
        if math.hypot(x - ex, y - ey) < seam + 6 or x > left + 345 or x < left + 5 or y < 55 or y > 320:
          continue
        L = 24*math.sqrt(45/r)
        shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.2))
    if not one:
      shapes += poly(circle_points(sx, sy, reach, 0, 2*math.pi, 80), 'v', 1.0, dash=True)
      shapes += [text(sx, sy - reach - 8, "the Sun's flow stops", 'v', 0.8, anchor='middle')]
    shapes += poly(circle_points(ex, ey, seam, 0, 2*math.pi, 80), 'v', 1.4, dash=True)
    for k in range(10):
      a = 2*math.pi*k/10 + 0.2
      for r in ((30,) if one else (30, 48)):
        x, y = ex + r*math.cos(a), ey + r*math.sin(a)
        if x > left + 348:
          continue
        L = 13*math.sqrt(30/r)
        shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.1))
    shapes += [ellipse(sx, sy, 24, 24, 'sun', 0, 'sun'), text(sx, sy + 5, 'Sun', 'ink', 0.85, anchor='middle'),
               ellipse(ex, ey, 8, 8, 'u'), text(ex, ey + seam + 18, "the Earth's region", 'ink', 0.8, anchor='middle')]
  shapes += [line((70, 360), (100, 360), 'v', dash=True, width=1.4), text(108, 365, 'a seam, or where a flow stops', 'ink', 0.85),
             arrow((420, 360), (450, 360), 'u', 1.2), text(458, 365, 'space flowing in', 'ink', 0.85)]
  return W, H, shapes


def box(x, y, w, h, title, lines=(), colour='ink', fill='fill', dash=False, code=True, big=1.0):
  """a labelled box: a title (code-like names in monospace are not available, so plain) and smaller lines under it;
  big scales the words and the gaps between them"""
  out = [rect(x, y, w, h, fill=fill, dash=dash, colour=colour, radius=6),
         text(x + w/2, y + 22*big, title, colour if colour != 'faint' else 'ink', 0.9*big, anchor='middle', bold=True)]
  for k, line_ in enumerate(lines):
    out.append(text(x + w/2, y + (42 + 17*k)*big, line_, 'ink', 0.78*big, anchor='middle'))
  return out


def icon(kind, cx, cy, c='ink', k=1.0):
  """a small line drawing, about 14 across, centred on (cx, cy): for the corner of a box in pipeline, and its users
  (a person and an AI, which k makes larger)"""
  ring = lambda x, y, r, w=1.0: poly(circle_points(x, y, r, 0, 2*math.pi, 28), c, w)
  if kind == 'person':     #a head and shoulders
    return ring(cx, cy - 9*k, 7*k, 1.3) + poly(circle_points(cx, cy + 16*k, 14*k, math.pi, 2*math.pi, 24), c, 1.3) + [
      line((cx - 14*k, cy + 16*k), (cx + 14*k, cy + 16*k), c, width=1.3)]
  if kind == 'ai':         #a robot's head
    return [rect(cx - 13*k, cy - 8*k, 26*k, 20*k, colour=c, radius=5*k), ellipse(cx - 5.5*k, cy, 2.2*k, 2.2*k, c, 0, c),
            ellipse(cx + 5.5*k, cy, 2.2*k, 2.2*k, c, 0, c), line((cx - 4*k, cy + 6.5*k), (cx + 4*k, cy + 6.5*k), c, width=1.2),
            line((cx, cy - 8*k), (cx, cy - 14*k), c, width=1.2), ellipse(cx, cy - 15.5*k, 2*k, 2*k, c, 0, c)]
  if kind == 'script':     #a sheet with lines
    return [rect(cx - 5.5, cy - 7, 11, 14, colour=c, radius=1)] + [line((cx - 3, cy + dy), (cx + 3, cy + dy), c, width=0.8) for dy in (-3.5, 0, 3.5)]
  if kind == 'gear':
    return ring(cx, cy, 4.2, 1.1) + [line((cx + 5.2*math.cos(t), cy + 5.2*math.sin(t)), (cx + 7.4*math.cos(t), cy + 7.4*math.sin(t)), c, width=1.9)
                                     for t in (k*math.pi/4 for k in range(8))]
  if kind == 'loop':       #most of a circle, with an arrow head where it ends
    t0, t1 = math.radians(50), math.radians(340)
    end = (cx + 6.2*math.cos(t1), cy + 6.2*math.sin(t1))
    head = math.atan2(math.cos(t1), -math.sin(t1))
    return poly(circle_points(cx, cy, 6.2, t0, t1, 28), c, 1.2) + [
      line(end, (end[0] + 5*math.cos(head + turn), end[1] + 5*math.sin(head + turn)), c, width=1.2) for turn in (math.radians(150), math.radians(-150))]
  if kind == 'server':     #two units, one on the other
    return [rect(cx - 7, cy - 7, 14, 6, colour=c, radius=1.5), rect(cx - 7, cy + 1, 14, 6, colour=c, radius=1.5),
            ellipse(cx - 4, cy - 4, 1.1, 1.1, c, 0, c), ellipse(cx - 4, cy + 4, 1.1, 1.1, c, 0, c)]
  if kind == 'upload':     #an arrow up out of a tray
    return poly([(cx - 6.5, cy + 2), (cx - 6.5, cy + 7), (cx + 6.5, cy + 7), (cx + 6.5, cy + 2)], c, 1.2) + poly([(cx - 3.5, cy - 3.5), (cx, cy - 7), (cx + 3.5, cy - 3.5)], c, 1.2) + [
      line((cx, cy + 3), (cx, cy - 7), c, width=1.2)]
  if kind == 'folder':
    return poly([(cx - 7, cy - 6), (cx - 2, cy - 6), (cx, cy - 3.5), (cx + 7, cy - 3.5), (cx + 7, cy + 6), (cx - 7, cy + 6), (cx - 7, cy - 6)], c, 1.2)
  if kind == 'globe':
    return ring(cx, cy, 6.8, 1.1) + poly([(cx + 3*math.cos(t), cy + 6.8*math.sin(t)) for t in (k*math.pi/12 for k in range(25))], c, 0.8) + [
      line((cx - 6.8, cy), (cx + 6.8, cy), c, width=0.8)]
  if kind == 'page':       #a sheet with its corner folded
    return poly([(cx - 5.5, cy - 7), (cx + 2, cy - 7), (cx + 5.5, cy - 3.5), (cx + 5.5, cy + 7), (cx - 5.5, cy + 7), (cx - 5.5, cy - 7)], c, 1.2) + poly(
      [(cx + 2, cy - 7), (cx + 2, cy - 3.5), (cx + 5.5, cy - 3.5)], c, 0.8) + [line((cx - 3, cy + dy), (cx + 3, cy + dy), c, width=0.8) for dy in (0, 3.5)]
  if kind == 'sliders':    #three sliders, each with its knob
    return [line((cx - 7, cy + dy), (cx + 7, cy + dy), c, width=1.0) for dy in (-5, 0, 5)] + [
      ellipse(cx + dx, cy + dy, 2.1, 2.1, c, 0, c) for dx, dy in ((-3, -5), (3.5, 0), (-1, 5))]
  if kind == 'lens':       #a magnifying glass
    return ring(cx - 1.5, cy - 1.5, 4.8, 1.2) + [line((cx + 2, cy + 2), (cx + 7, cy + 7), c, width=1.9)]
  if kind == 'play':       #a play button
    return ring(cx, cy, 6.8, 1.1) + poly([(cx - 2.2, cy - 3.5), (cx + 3.8, cy), (cx - 2.2, cy + 3.5), (cx - 2.2, cy - 3.5)], c, 1.2)
  raise ValueError(kind)


def pipeline():
  """how a simulation runs, in three bands, each in its own colour. at the top two users, a person and an AI, each
  writing a study or a sim. inside a dashed box, the Python (blue): a study (or a single sim) sets up bodies and a
  calculator and the run loop steps a particle; on a second line, studio.py serves the studio and starts studies and
  sims for it, and publish_run.py copies a run into the website. in the middle, two dashed boxes in one line (amber):
  the files (a run folder in logs/) and the website (a published run in docs/runs/, and a page). inside a third dashed
  box, the viewer's three forms (green), the studio, the explorer and the player, with two-way lines between them,
  and under it a user of all three. each box has a small picture in its top left corner"""
  W, H = 1100, 950
  PY, PYFILL, FILE, FILEFILL, VIEW, VIEWFILL = '#1f63c4', '#eaf1fb', '#a8690f', '#fbf2df', '#1b8a4f', '#e8f4ec'
  shapes = [rect(15, 130, 1070, 315, dash=True, colour=PY, radius=10), text(28, 150, 'Python', PY, 1.0, bold=True),
            rect(425, 475, 290, 150, dash=True, colour=FILE, radius=10), text(438, 495, 'files', FILE, 1.0, bold=True),
            rect(735, 475, 350, 150, dash=True, colour=FILE, radius=10), text(748, 495, 'website', FILE, 1.0, bold=True),
            rect(15, 685, 1070, 140, dash=True, colour=VIEW, radius=10),
            text(250, 705, 'the viewer (web/)', VIEW, 1.0, bold=True)]
  boxes = ((30, 162, 190, 110, 'a study, or a sim', ('studies/*.py', 'bodies, starts, models', 'what to compare'), PY, PYFILL, 'script'),
           (260, 162, 190, 110, 'a calculator', ('engine/', 'the flow, or a spacetime', 'and its step'), PY, PYFILL, 'gear'),
           (490, 162, 190, 110, 'the run loop', ('step after step, until', 'an end condition', '(engine/run.py)'), PY, PYFILL, 'loop'),
           (30, 320, 190, 110, 'studio.py', ('scripts/', 'serves the studio, and', 'starts studies and sims'), PY, PYFILL, 'server'),
           (720, 320, 190, 110, 'publish_run.py', ('scripts/', 'copies a run into', 'the website'), PY, PYFILL, 'upload'),
           (440, 505, 260, 105, 'a run folder', ('logs/<study>/<run>/', '.csv  .log  summary.log', '.backgrounds.json  <view>.full.json'), FILE, FILEFILL, 'folder'),
           (748, 505, 180, 105, 'a published run', ('docs/runs/<name>/', 'the same files,', 'paths made relative'), FILE, FILEFILL, 'globe'),
           (940, 505, 135, 105, 'a page', ('embeds a player:', '?player&run=...'), FILE, FILEFILL, 'page'),
           (30, 715, 200, 95, 'the studio', ('opens any run in logs/,', 'runs studies and sims'), VIEW, VIEWFILL, 'sliders'),
           (440, 715, 200, 95, 'the explorer', ('pan, zoom, replay,', 'backgrounds'), VIEW, VIEWFILL, 'lens'),
           (880, 715, 190, 95, 'the player', ('replays one run,', 'fitted to it'), VIEW, VIEWFILL, 'play'))
  for x, y, w, h, title, lines, colour, fill, picture in boxes:
    shapes += box(x, y, w, h, title, lines, colour=colour, fill=fill, big=1.2) + icon(picture, x + 16, y + 17, colour)
  shapes += icon('person', 85, 44, k=1.7) + icon('ai', 170, 47, k=1.7) + icon('person', 540, 897, k=1.7)   #the users
  shapes += [text(85, 94, 'a person', 'ink', 1.0, anchor='middle'), text(170, 94, 'an AI', 'ink', 1.0, anchor='middle'),
             text(578, 903, 'a user', 'ink', 1.0),
             text(215, 53, 'either one writes a study or a sim', 'ink', 0.92)]
  for a, b in (((85, 102), (85, 158)), ((170, 102), (170, 158)),                                   #a person and an AI each write a study
               ((220, 217), (256, 217)), ((450, 217), (486, 217)),                               #along the Python
               ((125, 320), (125, 276)),                                                         #studio.py starts a study or a sim
               ((545, 272), (545, 501)),                                                         #the run loop writes a run folder
               ((815, 430), (815, 501)),                                                         #publish_run.py writes a published run
               ((100, 715), (100, 434)),                                                         #the studio asks studio.py for a run
               ((1000, 715), (1000, 614)),                                                       #the player into a page
               ((234, 762), (436, 762)), ((436, 762), (234, 762)),                               #the studio and the explorer, both ways
               ((644, 762), (876, 762)), ((876, 762), (644, 762)),                               #the explorer and the player, both ways
               ((130, 850), (130, 814)), ((540, 866), (540, 814)), ((975, 850), (975, 814))):    #a user into each form of the viewer
    shapes.append(arrow(a, b, 'ink', 1.6))
  shapes += [line((130, 850), (975, 850), 'ink', width=1.6)]                                      #the user's line along to each form
  shapes += [line((640, 505), (640, 375), 'ink', width=1.6), arrow((640, 375), (716, 375), 'ink', 1.6)]   #a run folder to publish_run.py
  shapes += [line((520, 610), (520, 645), 'ink', width=1.6), line((520, 645), (170, 645), 'ink', width=1.6),
             arrow((170, 645), (170, 711), 'ink', 1.6)]                                          #a run folder to the studio
  shapes += [line((830, 610), (830, 660), 'ink', width=1.6), line((540, 660), (940, 660), 'ink', width=1.6),
             arrow((540, 660), (540, 711), 'ink', 1.6), arrow((940, 660), (940, 711), 'ink', 1.6)]   #a published run to the explorer and the player
  shapes += [text(110, 550, 'Run study…', 'ink', 0.92), text(110, 570, 'New sim…', 'ink', 0.92),
             text(330, 637, 'opens any run', 'ink', 0.92, anchor='middle'),
             text(685, 652, 'open published runs', 'ink', 0.92, anchor='middle')]
  return W, H, shapes


def classes():
  """the core classes: Body and Particle; the flow calculators (engine/flow.py), each giving the flow u and moving a
  particle through it; the spacetimes (engine/metric.py, engine/carried.py), each giving a lapse, a flow and a curved
  space, moved through by MetricCalculator; FlowSpacetime wraps any flow calculator"""
  W, H = 900, 580
  shapes = [text(225, 30, 'the flow model (engine/flow.py)', 'ink', 0.95, anchor='middle', bold=True),
            text(675, 30, 'spacetimes (engine/metric.py, carried.py)', 'ink', 0.95, anchor='middle', bold=True),
            line((450, 20), (450, 545), 'faint', dash=True, width=0.8)]
  shapes += box(20, 50, 180, 80, 'Body', ('mass, place, black/white', 'spin, velocity, circling'), colour='faint')
  shapes += box(240, 50, 190, 80, 'Particle', ('pos, v = u + w', 't, pt (proper time)'), colour='faint')
  shapes += box(95, 165, 230, 96, 'Calculator', ('flow(pos, region, t): u', 'combine, direction, seams', 'the run loop'))
  shapes += box(20, 310, 170, 80, 'NewtonianCalculator', ('Newton\'s g',))
  shapes += box(20, 440, 170, 80, 'GeodesicCalculator', ('the metric\'s own paths,', 'fourth-order steps'))
  shapes += box(230, 310, 200, 96, 'SpecialFlowCalculator', ('the flow model:', 'dx/dt = u + w', 'the momentum step'), colour='u')
  shapes += box(230, 440, 200, 80, 'KerrFlowCalculator', ('a rotating hole:', 'the river and its twist'), colour='u')
  bus = 210
  shapes += [line((bus, 300), (bus, 480), 'ink', width=1.2), line((bus, 280), (bus, 300), 'ink', width=1.2),
             arrow((bus, 285), (bus, 265), 'ink', 1.2),
             line((190, 350), (bus, 350), 'ink', width=1.2), line((190, 480), (bus, 480), 'ink', width=1.2),
             line((bus, 358), (230, 358), 'ink', width=1.2), arrow((330, 440), (330, 410), 'ink', 1.2)]
  shapes += box(560, 50, 230, 96, 'Spacetime', ('lapseOffset(x, t): N - 1', 'flow(x, t, region): u', 'space(x, t, region): gamma - delta'))
  shapes += box(470, 200, 190, 96, 'FlowSpacetime', ('any calculator\'s flow,', 'with a lapse and', 'a curved space'), colour='u')
  shapes += box(690, 200, 190, 96, 'PostNewtonian', ('general relativity,', 'first post-Newtonian,', 'the reference'), colour='w')
  shapes += box(470, 330, 190, 80, 'CarriedSpacetime', ('each body\'s flow', 'carried at its velocity'))
  shapes += box(690, 330, 190, 96, 'FreeFallTurning', ('general relativity in', 'the one-potential flow\'s', 'time (FreeFallPN)'), colour='w')
  bus = 675
  shapes += [line((bus, 170), (bus, 370), 'ink', width=1.2), arrow((bus, 170), (bus, 150), 'ink', 1.2)]
  for y, x0, x1 in ((248, 660, bus), (248, bus, 690), (370, 660, bus), (378, bus, 690)):
    shapes.append(line((x0, y), (x1, y), 'ink', width=1.2))
  shapes += box(530, 460, 290, 80, 'MetricCalculator', ('a Calculator: moves a particle through', 'any Spacetime, by Hamilton\'s equations'))
  shapes += [arrow((430, 358), (468, 262), 'u', 1.2, dash=True), text(455, 330, 'wraps', 'u', 0.8, anchor='end')]
  shapes += [arrow((40, 562), (70, 562), 'ink', 1.2), text(78, 566, 'is a kind of', 'ink', 0.8),
             arrow((200, 562), (230, 562), 'u', 1.2, dash=True), text(238, 566, 'holds one, and uses its flow', 'ink', 0.8)]
  return W, H, shapes


def midpoint():
  """the midpoint step, on Hamilton's equations: the rates at the start take x and p half a step on; the rates at
  that middle take the whole step from the start"""
  W, H = 760, 330
  a, b = (90, 250), (650, 200)
  half = (300, 95)
  d = ((b[0] - a[0])/4.0, (b[1] - a[1])/4.0)
  shapes = [ellipse(a[0], a[1], 7, 7, 'ink'), text(a[0] - 4, a[1] + 30, 'start: x, p', 'ink', 0.9, anchor='middle'),
            arrow(a, (half[0] - 6, half[1] + 4), 'faint', 1.6, dash=True),
            ellipse(half[0], half[1], 6, 6, 'faint'), text(half[0], half[1] - 16, 'the middle', 'ink', 0.85, anchor='middle'),
            text(150, 140, '1. half a step, at the', 'ink', 0.85), text(150, 158, 'start\'s rates', 'ink', 0.85),
            arrow((half[0] + 10, half[1]), (half[0] + 10 + d[0], half[1] + d[1]), 'w', 1.8),
            text(half[0] + 24 + d[0], half[1] + d[1] + 4, 'the rates there: dx/dt, dp/dt', 'w', 0.85),
            arrow(a, (b[0] - 8, b[1] + 2), 'v', 2.4), ellipse(b[0], b[1], 7, 7, 'ink'),
            text(b[0] + 6, b[1] + 30, 'the end', 'ink', 0.9, anchor='middle'),
            text(400, 270, '2. the whole step from the start,', 'ink', 0.85), text(400, 288, 'at the middle\'s rates', 'ink', 0.85)]
  return W, H, shapes


def movingbodies():
  """setting the scene for moving bodies: left, the Sun and the Earth held still (Part 2), the flow steady, a seam
  round the Earth's region; right, the Earth going round the Sun, carrying its region of flow and its seam with it,
  v from where it was to where it is - the flow now changes with time"""
  W, H = 760, 400
  shapes = []
  for left, moving, title in ((20, False, 'held still: the flow never changes'), (390, True, 'moving: the flow moves with the bodies')):
    sx, sy = left + 70, 200                      #the Sun
    ex, ey = left + 255, 200                     #the Earth
    shapes += [text(left + 175, 34, title, 'ink', 0.9, anchor='middle')]
    #the Sun's flow, in towards it
    for k in range(10):
      a = 2*math.pi*k/10 + 0.3
      for r in (55, 95):
        x, y = sx + r*math.cos(a), sy + r*math.sin(a)
        if math.hypot(x - ex, y - ey) < 70 or x > left + 345 or x < left + 5:
          continue
        L = 26*math.sqrt(55/r)
        shapes.append(arrow((x, y), (x - L*math.cos(a), y - L*math.sin(a)), 'u', 1.2))
    if moving:
      #the Earth's orbit, and where it was
      orbit = circle_points(sx, sy, ex - sx, -0.75, 0.75, 60)
      shapes += poly(orbit, 'faint', 1.0, dash=True)
      for a in (0.62,):
        px, py = sx + (ex - sx)*math.cos(a), sy + (ex - sx)*math.sin(a)
        shapes += poly(circle_points(px, py, 46, 0, 2*math.pi, 50), 'faint', 0.8, dash=True)
        shapes.append(ellipse(px, py, 5, 5, 'faint'))
    #the Earth's region: its own flow, and the seam round it
    shapes += poly(circle_points(ex, ey, 46, 0, 2*math.pi, 60), 'v', 1.4, dash=True)
    for k in range(8):
      a = 2*math.pi*k/8 + 0.2
      x, y = ex + 34*math.cos(a), ey + 34*math.sin(a)
      shapes.append(arrow((x, y), (x - 14*math.cos(a), y - 14*math.sin(a)), 'u', 1.1))
    shapes += [ellipse(sx, sy, 26, 26, 'sun', 0, 'sun'), text(sx, sy + 5, 'Sun', 'ink', 0.85, anchor='middle'),
               ellipse(ex, ey, 9, 9, 'u'), text(ex, ey + (-56 if moving else 66), 'Earth', 'ink', 0.85, anchor='middle')]
    if moving:
      #v: from where the Earth was to where it is now, along its orbit
      arc = circle_points(sx, sy, ex - sx, 0.58, 0.075, 30)
      mid = 0.33
      shapes += poly(arc[:-1], 'ink', 1.8) + [arrow(arc[-2], arc[-1], 'ink', 1.8),
                                              text(sx + (ex - sx + 14)*math.cos(mid), sy + (ex - sx + 14)*math.sin(mid) + 6, 'v', 'ink', 1.1, math_=True)]
  shapes += [line((70, 345), (100, 345), 'v', dash=True, width=1.4), text(108, 350, 'the seam round the Earth\'s region of flow', 'ink', 0.85),
             arrow((420, 345), (450, 345), 'u', 1.2), text(458, 350, 'space flowing in', 'ink', 0.85),
             line((70, 372), (100, 372), 'faint', dash=True, width=0.8), text(108, 377, 'where the Earth and its region were', 'ink', 0.85)]
  return W, H, shapes



# --- the Seams section (docs/seams/) -----------------------------------------------------------------------------------------

def twoCentre(masses=(1.0, 1.0), shift=0.0):
  """the engine's exact potential flow round two bodies 1 AU apart at x = -0.5 and +0.5 AU, its seam moved by shift
  (the constant between the two S, in units of S at the saddle)"""
  sys.path.insert(0, ROOT)
  from engine.flow import Body, SpecialFlowCalculator
  from engine.constants import MS, AU
  calc = SpecialFlowCalculator([Body(masses[0]*MS, x=-0.5*AU), Body(masses[1]*MS, x=0.5*AU)], 2, 'eikonal-exact')
  calc.warn = lambda m: None
  field = calc.rayField()
  if shift:
    field.offsets[1] += shift*field.action(field.saddle(0, 1), 0)
  return calc, field, AU


def tracePath(direction, start, P, inside, stop, step=0.012, n=4000):
  """a path down a direction field (unit vectors at a point in AU), as pixels, while inside"""
  x, y = start
  pts = []
  for _ in range(n):
    d = direction(x, y)
    if d is None or stop(x, y):
      break
    x, y = x + step*d[0], y + step*d[1]
    if inside(x, y):
      pts.append(P(x, y))
    elif pts:
      break
  return pts


def seamwhy():
  """why a seam: each body's own family of paths falling from rest far away (into it, in the pull of both) fills the
  space round the pair, so at every point there are two, one into each body; the flow must follow one. left: the two
  families over each other; right: the flow taking, at each point, the one with the smaller S, and the seam where
  that changes"""
  import numpy as np
  calc, field, AU = twoCentre()
  W, H = 760, 430
  shapes = []
  for left, title, both in ((20, 'two paths through every point', True), (400, 'the flow follows one: the seam', False)):
    S, cx, cy = 118, left + 170, 205
    P = lambda x, y, cx=cx, cy=cy, S=S: (cx + S*x, cy - S*y)
    inside = lambda x, y: abs(x) < 1.42 and abs(y) < 1.42
    stop = lambda x, y: min(math.hypot(x + 0.5, y), math.hypot(x - 0.5, y)) < 0.05
    for i, colour in ((0, 'u'), (1, 'v')):
      def direction(x, y, i=i):
        q = np.array([x*AU, y*AU])
        if not both and field.region(q) != i:
          return None
        d = field.sources[i].solve(q)[0]
        return d
      starts = [(3.0*math.cos(a), 3.0*math.sin(a)) for a in [2*math.pi*(k + 0.5)/24 for k in range(24)]]
      if not both:      #and paths out of the seam, both sides
        for y0 in [-1.3 + 2.6*k/10 for k in range(11)]:
          starts.append((0.004*(1 if i else -1), y0))
      for s in starts:
        pts = tracePath(direction, s, P, inside, stop)
        if len(pts) > 6:
          shapes += poly(pts, colour, 0.9)
          k = len(pts)//3
          shapes.append(arrow(pts[k - 2], pts[k], colour, 1.1))
    if both:
      #a point and its two paths' directions
      q = np.array([-0.15*AU, 0.62*AU])
      px, py = P(-0.15, 0.62)
      for i, colour, name in ((0, 'u', 'into the left body'), (1, 'v', 'into the right body')):
        d = field.sources[i].solve(q)[0]
        shapes.append(arrow((px, py), (px + 46*d[0], py - 46*d[1]), colour, 2.4))
      shapes += [ellipse(px, py, 4.5, 4.5, 'ink'), text(px - 8, py - 12, 'P', 'ink', 1.1, anchor='end', math_=True)]
    else:
      sys.path.insert(0, ROOT)
      from engine.backgrounds import seamAround
      for line_ in seamAround(lambda q: field.region(q), np.zeros(2), 0.005*AU, 3*AU, cells=(120, 96)):
        pts = [P(q[0]/AU, q[1]/AU) for q in line_ if inside(q[0]/AU, q[1]/AU)]
        if len(pts) > 1:
          shapes += poly(pts, 'ink', 1.8, dash=True)
    for bx in (-0.5, 0.5):
      shapes.append(ellipse(*P(bx, 0), 14, 14, 'sun', 0, 'sun'))
    shapes.append(text(cx, 24, title, 'ink', 0.95, anchor='middle'))
  shapes += [line((70, 402), (104, 402), 'u', width=1.2), text(112, 407, 'paths into the left body', 'ink', 0.85),
             line((300, 402), (334, 402), 'v', width=1.2), text(342, 407, 'paths into the right body', 'ink', 0.85),
             line((540, 402), (574, 402), 'ink', dash=True, width=1.8), text(582, 407, 'the seam', 'ink', 0.85)]
  return W, H, shapes


def seamprofile():
  """S along the line through two equal bodies: each body's S rises away from it; the flow takes the smaller, so the
  seam is where they cross, a ridge in S that the flow runs down on both sides. adding a constant to one body's S
  moves the crossing, and the seam with it"""
  W, H = 760, 400
  x0, x1, top, base = 70, 700, 70, 290
  mid = (x0 + x1)/2
  sx = (x1 - x0)/4.4                         #pixels per half separation; bodies at +-1
  #S_k along the axis: the integral of the flow's speed sqrt(1/|x+1| + 1/|x-1|) from body k (substituting x = b + s^2
  #to take out the square-root singularity at the body), on its own side of the other body
  speed = lambda x: math.sqrt(1/max(abs(x + 1), 1e-9) + 1/max(abs(x - 1), 1e-9))
  def S(b, x):
    if x == b:
      return 0.0
    n, top_s = 300, math.sqrt(abs(x - b))
    d = 1 if x > b else -1
    total = 0.0
    for j in range(n):
      s_ = (j + 0.5)/n*top_s
      total += speed(b + d*s_*s_)*2*s_*top_s/n
    return total
  xs0 = [-2.2 + (0.92 + 2.2)*i/600 for i in range(601)]
  xs1 = [-x for x in xs0]
  S0 = [S(-1, x) for x in xs0]
  S1 = [S(1, x) for x in xs1]
  top_ = max(S0)
  sy = (base - top)/top_*0.95
  P = lambda x, s: (mid + sx*x, base - sy*s)
  c = 1.0
  shapes = [line((x0, base), (x1, base), 'ink', width=0.8)]
  shapes += poly([P(x, s) for x, s in zip(xs0, S0)], 'u', 1.2, dash=True)
  shapes += poly([P(x, s) for x, s in zip(xs1, S1)], 'v', 1.2, dash=True)
  shapes += poly([P(x, s + c) for x, s in zip(xs1, S1) if s + c < top_], 'v', 1.0, dash=True)
  f0 = lambda x: S(-1, x) if x < 0.92 else 1e9
  f1 = lambda x: S(1, x) if x > -0.92 else 1e9
  xs = [-2.2 + 4.4*i/880 for i in range(881)]
  shapes += poly([P(x, min(f0(x), f1(x))) for x in xs], 'ink', 2.2)
  #where they cross: the engine's seam, and the moved one
  def cross(k):
    lo, hi = -0.9, 0.9
    for _ in range(50):
      m = (lo + hi)/2
      if f0(m) < f1(m) + k:
        lo = m
      else:
        hi = m
    return lo
  for k, label, dy in ((0.0, 'the seam', 20), (c, 'moved', 36)):
    x = cross(k)
    shapes += [line(P(x, 0), P(x, f0(x)), 'faint', dash=True, width=1.0),
               text(P(x, 0)[0], base + dy, label, 'ink', 0.8, anchor='middle')]
  for x in (-1, 1):
    shapes.append(ellipse(*P(x, 0), 11, 11, 'sun', 0, 'sun'))
  #the flow runs down S: arrows along the base, away from the seam between the bodies
  for x in (-0.7, -0.4, 0.4, 0.7):
    d = -1 if x < 0 else 1
    px, py = P(x, 0)
    shapes.append(arrow((px - d*12, py + 56), (px + d*12, py + 56), 'u', 1.4))
  shapes += [text(P(0, 0)[0], base + 80, 'the flow runs down S, away from the seam on both sides', 'ink', 0.8, anchor='middle'),
             text(x0, top - 22, 'S along the line through two equal bodies', 'ink', 0.9),
             line((x0 + 360, top - 27), (x0 + 394, top - 27), 'u', dash=True, width=1.2), text(x0 + 402, top - 22, "the left body's S₀", 'ink', 0.8),
             line((x0 + 360, top - 7), (x0 + 394, top - 7), 'v', dash=True, width=1.2), text(x0 + 402, top - 2, "the right body's S₁, and S₁ + a", 'ink', 0.8),
             line((x0, top - 7), (x0 + 34, top - 7), 'ink', width=2.2), text(x0 + 42, top - 2, 'the flow\'s S: the smaller', 'ink', 0.8)]
  return W, H, shapes


def seamlevels():
  """where a seam can go: any curve where the two bodies' S differ by a constant (the engine's passes through the
  saddle, where g = 0), between the bodies, two equal and one four times the other; and two that can't be seams"""
  import numpy as np
  W, H = 760, 440
  shapes = []
  for left, masses, title in ((20, (1.0, 1.0), 'two equal bodies'), (400, (1.0, 0.25), 'one four times the other')):
    S, cx, cy = 118, left + 170, 205
    P = lambda x, y, cx=cx, cy=cy, S=S: (cx + S*x, cy - S*y)
    inside = lambda x, y: abs(x) < 1.42 and abs(y) < 1.42
    sys.path.insert(0, ROOT)
    from engine.backgrounds import seamAround
    for shift, colour, dash, width in ((-0.3, 'u', True, 1.2), (-0.15, 'u', True, 1.2), (0.0, 'ink', True, 2.0),
                                       (0.15, 'v', True, 1.2), (0.3, 'v', True, 1.2)):
      calc, field, AU = twoCentre(masses, shift)
      for line_ in seamAround(lambda q: field.region(q), np.zeros(2), 0.005*AU, 3*AU, cells=(120, 96)):
        pts = [P(q[0]/AU, q[1]/AU) for q in line_ if inside(q[0]/AU, q[1]/AU)]
        if len(pts) > 1:
          shapes += poly(pts, colour, width, dash=dash)
    sad = field.saddle(0, 1)
    shapes.append(ellipse(*P(sad[0]/AU, 0), 3.5, 3.5, 'ink'))
    for bx, m in ((-0.5, masses[0]), (0.5, masses[1])):
      r = 14*math.sqrt(m)
      shapes.append(ellipse(*P(bx, 0), r, r, 'sun', 0, 'sun'))
    if left == 20:
      #not seams: a circle round one body, crossing the level sets
      shapes += poly(circle_points(*P(0.5, 0), 0.62*S, 0, 2*math.pi, 90), 'faint', 1.4)
      shapes += [text(*P(0.62, 0.72), '✗', 'v', 1.2, anchor='middle'),
                 text(P(0.95, 0.75)[0], P(0.95, 0.75)[1], 'a circle:', 'ink', 0.8),
                 text(P(0.95, 0.75)[0], P(0.95, 0.75)[1] + 16, 'not a seam', 'ink', 0.8)]
    shapes.append(text(cx, 24, title, 'ink', 0.95, anchor='middle'))
  shapes += [line((40, 400), (74, 400), 'ink', dash=True, width=2.0), text(82, 405, "the engine's seam, through the saddle (dot), where g = 0", 'ink', 0.85),
             line((40, 422), (74, 422), 'u', dash=True, width=1.2), line((80, 422), (114, 422), 'v', dash=True, width=1.2),
             text(122, 427, 'other seams: S₀ = S₁ + c, for other constants c, towards one body or the other', 'ink', 0.85)]
  return W, H, shapes


def seamrule():
  """crossing a seam at rest: left, the rule - the particle keeps its velocity v (to first order: its energy and its
  momentum along the seam), and its velocity relative to space, w, changes by the jump in the flow; right, no rule -
  w kept as it is, so v jumps by the flow's jump, and the path kinks"""
  W, H = 760, 400
  shapes = []
  for left, title, rule in ((20, 'with the rule: v kept', True), (400, 'without it: w kept', False)):
    cx, cy = left + 170, 200
    shapes += [line((cx, 50), (cx, 340), 'ink', dash=True, width=1.6), text(cx, 362, 'the seam', 'ink', 0.85, anchor='middle'),
               text(cx - 90, 70, 'region 0', 'ink', 0.85, anchor='middle'), text(cx + 90, 70, 'region 1', 'ink', 0.85, anchor='middle')]
    u0, u1 = (-60, 22), (60, 22)                     #the flow either side: away from the seam, the same along it
    for sx_, u in ((-1, u0), (1, u1)):
      for y in (110, 290):
        x = cx + sx_*120
        shapes.append(arrow((x - u[0]/2, y - u[1]/2), (x + u[0]/2, y + u[1]/2), 'faint', 1.0))
    #the particle comes in from the left, crossing at (cx, cy)
    v0 = (110, -38)
    w0 = (v0[0] - u0[0], v0[1] - u0[1])
    v1 = v0 if rule else (w0[0] + u1[0], w0[1] + u1[1])
    w1 = (v1[0] - u1[0], v1[1] - u1[1])
    a = (cx - 150, cy - 150*v0[1]/v0[0])
    shapes += poly([a, (cx, cy)], 'ink', 1.2)
    end = (cx + 150, cy + 150*v1[1]/v1[0])
    shapes += poly([(cx, cy), end], 'ink', 1.2)
    if not rule:
      shapes += poly([(cx, cy), (cx + 150, cy + 150*v0[1]/v0[0])], 'faint', 1.0, dash=True)
    #vectors before (at the left) and after (at the right): u then w from its tip, v from the start
    for (px, py), u, w, v, side in (((cx - 120, cy - 120*v0[1]/v0[0]), u0, w0, v0, 'before'), ((cx + 30, cy + 30*v1[1]/v1[0]), u1, w1, v1, 'after')):
      s = 0.55
      tip = (px + s*u[0], py + s*u[1])
      shapes += [arrow((px, py), tip, 'u', 2.0), arrow(tip, (tip[0] + s*w[0], tip[1] + s*w[1]), 'w', 2.0),
                 arrow((px, py), (px + s*v[0], py + s*v[1]), 'v', 2.2), ellipse(px, py, 3.5, 3.5, 'ink')]
    shapes.append(text(cx, 24, title, 'ink', 0.95, anchor='middle'))
    if not rule:
      shapes += [text(cx + 155, cy + 150*v1[1]/v1[0] + 8, 'kink', 'v', 0.85), text(cx + 120, cy + 150*v0[1]/v0[0] - 10, 'GR', 'faint', 0.8)]
  shapes += key(392, [(70, 'u', 'u', 'the flow'), (250, 'w', 'w', 'velocity through space'), (480, 'v', 'v', 'velocity, v = u + w')])
  return W, H + 10, shapes


def seamkinds():
  """the flow at a seam for three pairs of bodies, a little way off the line between them: two black bodies - space
  leaves the seam on both sides; two white - space runs into it on both sides; a white body (left) beside a black one
  (right) - the flow goes through the seam, its part across the seam the same on both sides and its part along the
  seam reversed (studies/white_black_pair.py)"""
  W, H = 780, 380
  shapes = []
  panels = ((20, 'two black bodies', (-58, 22), (58, 22), 'space leaves the seam on both sides', 'the clocks agree on the seam'),
            (275, 'two white bodies', (58, -22), (-58, -22), 'space runs into the seam on both sides', 'the clocks agree on the seam'),
            (530, 'a white body and a black body', (58, -22), (58, 22), 'space goes through, and slides along', 'the clocks disagree on the seam'))
  for left, title, u0, u1, words, clocks in panels:
    cx = left + 115
    shapes += [line((cx, 60), (cx, 290), 'ink', dash=True, width=1.6), text(cx, 28, title, 'ink', 0.95, anchor='middle'),
               text(cx, 318, words, 'ink', 0.85, anchor='middle'), text(cx, 340, clocks, 'ink', 0.85, anchor='middle')]
    for side, u in ((-1, u0), (1, u1)):
      for y in (105, 175, 245):
        x = cx + side*62
        shapes.append(arrow((x - u[0]/2, y - u[1]/2), (x + u[0]/2, y + u[1]/2), 'u', 2.0))
  shapes += [arrow((300, 362), (334, 362), 'u', 2.0), text(344, 367, 'the flow', 'ink', 0.85),
             line((430, 362), (464, 362), 'ink', dash=True, width=1.6), text(474, 367, 'the seam', 'ink', 0.85)]
  return W, H, shapes


def seamframes():
  """the seam belongs to the observers: left, the model's - falling straight in from rest far away in every direction,
  one body has no seam; right, observers arriving from rest far away on one side, on parabolas round the body: each
  point behind it is passed by one that came round above and one that came round below, and the time switches from
  one family to the other on the half-line behind the body, a seam"""
  W, H = 760, 420
  shapes = []
  #left: radial
  cx, cy = 190, 205
  for k in range(16):
    a = 2*math.pi*k/16
    shapes += poly([(cx + r*math.cos(a), cy + r*math.sin(a)) for r in (160, 22)], 'ink', 1.0)
    shapes.append(arrow((cx + 95*math.cos(a), cy + 95*math.sin(a)), (cx + 80*math.cos(a), cy + 80*math.sin(a)), 'ink', 1.2))
  shapes += [ellipse(cx, cy, 14, 14, 'sun', 0, 'sun'), text(cx, 24, 'falling straight in: no seam', 'ink', 0.95, anchor='middle')]
  #right: parabolas y^2 = 4q(q - x), arriving from the left and coming round the body at the origin: each family
  #drawn on its way in, to where it crosses the line behind the body
  cx, cy, S = 500, 205, 52
  inside = lambda x, y: -3.1 < x < 4.3 and abs(y) < 3.3
  for q in (0.15, 0.4, 0.75, 1.2, 1.8, 2.6):
    for sign, colour in ((1, 'u'), (-1, 'v')):
      xs = [-3.1 + (q + 3.1)*i/300 for i in range(301)]
      arm = [(x, sign*math.sqrt(max(0, 4*q*(q - x)))) for x in xs]
      arm = [(x, y) for x, y in arm if inside(x, y)]
      if len(arm) < 10:
        continue
      shapes += poly([(cx + S*x, cy - S*y) for x, y in arm], colour, 1.0)
      i = int(len(arm)*0.55)
      a0, a1 = arm[i - 4], arm[i]
      shapes.append(arrow((cx + S*a0[0], cy - S*a0[1]), (cx + S*a1[0], cy - S*a1[1]), colour, 1.2))
  shapes += [line((cx, cy), (cx + S*4.2, cy), 'ink', dash=True, width=2.0), ellipse(cx, cy, 12, 12, 'sun', 0, 'sun'),
             text(cx + S*2.75, cy + 22, 'their seam', 'ink', 0.85),
             text(cx + 20, 24, 'arriving from one side: a seam', 'ink', 0.95, anchor='middle')]
  shapes += [line((60, 392), (94, 392), 'u', width=1.2), text(102, 397, 'observers coming round above the body', 'ink', 0.85),
             line((400, 392), (434, 392), 'v', width=1.2), text(442, 397, 'observers coming round below it', 'ink', 0.85)]
  return W, H, shapes


def seamfold():
  """what a seam is: in space and time (x across, t up), the two bodies' world lines are still; the flow's time
  T = t + min(S0, S1)/c^2, so its surfaces of constant time are t = T - min(S0, S1)/c^2, each with a crease at the
  seam. the spacetime is smooth there; only the slicing folds"""
  W, H = 760, 380
  x0, x1, base = 80, 680, 320
  mid = (x0 + x1)/2
  sx = (x1 - x0)/4.4
  speed = lambda x: math.sqrt(1/max(abs(x + 1), 1e-3) + 1/max(abs(x - 1), 1e-3))
  xs = [-2.2 + 4.4*i/440 for i in range(441)]
  def S(b, x):
    n = 120
    return sum(speed(b + (x - b)*(j + 0.5)/n) for j in range(n))*abs(x - b)/n
  m = [min(S(-1, x), S(1, x)) for x in xs]
  scale = 22/max(m)
  shapes = [arrow((x0 - 30, base + 20), (x0 - 30, 50), 'ink', 1.2), text(x0 - 38, 58, 't', 'ink', 1.2, anchor='end', math_=True),
            arrow((x0 - 30, base + 20), (x1 + 20, base + 20), 'ink', 1.2), text(x1 + 24, base + 40, 'x', 'ink', 1.2, math_=True)]
  for k in range(5):
    T = base - 20 - 60*k
    shapes += poly([(mid + sx*x, T + scale*s*1.0 - 0) for x, s in zip(xs, m)], 'u', 1.4)
  for x in (-1, 1):
    shapes += [line((mid + sx*x, base + 20), (mid + sx*x, 50), 'sun', width=4.0)]
  shapes += [line((mid, 50), (mid, base + 20), 'ink', dash=True, width=1.2),
             text(mid, 40, 'the seam', 'ink', 0.85, anchor='middle'),
             text(mid + sx*1, 40, 'a body', 'ink', 0.85, anchor='middle'), text(mid - sx*1, 40, 'a body', 'ink', 0.85, anchor='middle'),
             text(x1 - 4, base - 30, 'T = const', 'u', 0.85, anchor='end'),
             text(W/2, base + 52, "The flow's moments, T = t + S/c²: each folds at the seam, where S switches from one body's to the other's.", 'ink', 0.82, anchor='middle')]
  return W, H + 10, shapes


def seamstretch():
  """the shape of space either side of a seam (docs/seams/meaning.md): two equal bodies at rest, the seam half way
  between them, and Part 2's curved space, each small circle of space stretched across the flow on its side of the
  seam and not along it (much exaggerated, as in stretched); on the seam both sides' are drawn. three places on the
  seam are enlarged on the right, each joined by a line to where it is: the circle in flat space (dashed), as a ruler
  held still measures it (grey), and as each side's flow measures it, which is the held-still circle squashed back
  along that flow. the flow is engine/two_centre.py's exact one, as in studies/seam_space.py; the paths are
  studies/three_waves.py's, each kept on its own side of the seam"""
  sys.path.insert(0, ROOT)
  import numpy as np
  from engine.flow import Body, SpecialFlowCalculator
  from engine.constants import MS
  W, H = 960, 616
  calc = SpecialFlowCalculator([Body(MS, -1e8, 0.0), Body(MS, 1e8, 0.0)], 2)
  flow = lambda x, y, side: calc.flow(np.array([x*2e8, y*2e8]), side)     #x, y in D = 200,000 km; side 0 left, 1 right
  S, left, top = 128, 40, 72
  xlo, xhi, ylo, yhi = -1.6, 1.6, -0.95, 2.25
  P = lambda x, y: (left + S*(x - xlo), top + S*(yhi - y))
  inside = lambda x, y, m=0.0: xlo + m < x < xhi - m and ylo + m < y < yhi - m
  shapes = [text(W/2, 32, 'The shape of space either side of a seam', 'ink', 1.05, anchor='middle'),
            rect(left, top, S*(xhi - xlo), S*(yhi - ylo), colour='faint')]

  #the flow, faint: each body's paths, from the body out to the seam or the edge
  for mirror, bx in ((1, -0.5), (-1, 0.5)):
    for path in _streamPaths(28, rmax=3.2):
      pts = []
      for x, y in path:
        if x >= 0:                                            #the left body's path has reached the seam
          break
        pts.append((mirror*x, y))
      runs, run = [], []
      for x, y in pts:
        if inside(x, y):
          run.append(P(x, y))
        elif run:
          runs.append(run)
          run = []
      runs.append(run)
      for r in runs:
        if len(r) < 2:
          continue
        thin = [r[0]]
        for q in r[1:-1]:
          if math.hypot(q[0] - thin[-1][0], q[1] - thin[-1][1]) >= 1.5:
            thin.append(q)
        shapes += poly(thin + [r[-1]], 'faint', 0.75)
      for a, b in zip(pts[1:], pts):                          #an arrowhead, pointing in towards the body
        if math.hypot(a[0] - bx, a[1]) > 0.8 >= math.hypot(b[0] - bx, b[1]) and inside(a[0], a[1], 0.12):
          shapes.append(arrow(P(*a), P(*b), 'faint', 0.9))
          break
  shapes += [line(P(0, ylo), P(0, yhi), 'ink', dash=True, width=1.2),
             text(P(0, yhi)[0], top - 7, 'the seam', 'ink', 0.8, anchor='middle')]

  def oval(cx, cy, u, along, across, colour, width):
    """a small circle of space as a flow measures it: unchanged along u (the flow, y up), stretched across it"""
    a = math.atan2(-u[1], u[0])
    return poly([(cx + along*math.cos(t)*math.cos(a) - across*math.sin(t)*math.sin(a),
                  cy + along*math.cos(t)*math.sin(a) + across*math.sin(t)*math.cos(a))
                 for t in [2*math.pi*k/48 for k in range(49)]], colour, width)

  #small circles of space, each stretched across the flow on its side of the seam; on the seam, both
  phi = lambda x, y: 1/math.hypot(x + 0.5, y) + 1/math.hypot(x - 0.5, y)
  grid = [(0.25*i, 0.25*j) for i in range(-6, 7) for j in range(-3, 9)]
  grid = [(x, y) for x, y in grid if min(math.hypot(x + 0.5, y), math.hypot(x - 0.5, y)) > 0.2]
  deepest = max(phi(x, y) for x, y in grid)
  r0 = 6.0
  for x, y in grid:
    opposite = x == 0 and float(flow(x, y, 0) @ flow(x, y, 1)) < -0.9999*float(flow(x, y, 0) @ flow(x, y, 0))
    for side in ((0,) if x < 0 else (1,) if x > 0 else (0, 1)):
      shapes += oval(*P(x, y), flow(x, y, side), r0, r0*(1 + 1.1*phi(x, y)/deepest), 'u' if side == 0 else 'v',
                     2.6 if opposite and side == 0 else 1.2)      #where the two are the same, the left one shows round it
  for bx in (-0.5, 0.5):
    shapes += [ellipse(*P(bx, 0), 8, 8, 'sun', 0, 'sun'), ellipse(*P(bx, 0), 2, 2, 'ink')]

  #three places on the seam, each ringed and joined by a line to its enlargement on the right
  R, s, kx = 34, 0.45, 590
  big = R*(1 + s)
  for y, ky, where, verdict in ((2.0, 120, '2 D out along the seam.', 'the shapes differ less than at half a D.'),
                                (0.5, 280, 'Half a D out along the seam.', 'the shapes are about as different as they get.'),
                                (0.0, 440, 'At the middle, between the bodies.', 'the shape is the same on both sides.')):
    eL, eR = (u/np.linalg.norm(u) for u in (flow(0.0, y, 0), flow(0.0, y, 1)))
    theta = math.degrees(math.acos(max(-1.0, min(1.0, float(eL @ eR)))))
    px, py = P(0.0, y)
    end = (kx - big - 5, ky)
    d = math.hypot(end[0] - px, end[1] - py)
    start = (px + 16*(end[0] - px)/d, py + 16*(end[1] - py)/d)
    shapes += [line(start, end, 'bg', width=3.0), line(start, end, 'ink', width=0.9)]
    shapes += poly(circle_points(px, py, 16, 0, 2*math.pi, 48), 'ink', 0.9)
    shapes += poly(circle_points(kx, ky, R, 0, 2*math.pi, 72), 'faint', 1.0, dash=True)
    shapes += poly(circle_points(kx, ky, big, 0, 2*math.pi, 72), 'faint', 1.3)
    same = theta > 179.9
    shapes += oval(kx, ky, eL, R, big, 'u', 3.0 if same else 1.5)
    shapes += oval(kx, ky, eR, R, big, 'v', 1.2 if same else 1.5)
    for e, colour in ((eL, 'u'), (eR, 'v')):
      shapes.append(arrow((kx, ky), (kx + 0.86*big*e[0], ky - 0.86*big*e[1]), colour, 1.4))
    if same:
      arc, at = [(kx + 11*math.cos(t), ky + 11*math.sin(t)) for t in np.linspace(math.pi, 2*math.pi, 30)], (kx, ky - 16)
    else:
      lo, hi = sorted((math.atan2(-eL[1], eL[0]), math.atan2(-eR[1], eR[0])))
      if hi - lo > math.pi:
        lo, hi = hi, lo + 2*math.pi
      mid = (lo + hi)/2
      arc = [(kx + 11*math.cos(t), ky + 11*math.sin(t)) for t in np.linspace(lo, hi, 30)]
      reach = 22 if theta > 70 else big + 14
      at = (kx + reach*math.cos(mid), ky + reach*math.sin(mid) + 4)
    shapes += poly(arc, 'ink', 0.8) + [text(at[0], at[1], '%.0f°' % theta, 'ink', 0.72, anchor='middle')]
    tx = kx + big + 22
    for k, words in enumerate((where, 'The flows are %.0f° apart, so' % theta, verdict)):
      shapes.append(text(tx, ky - 14 + 18*k, words, 'ink', 0.8))

  y = 528
  shapes += poly(circle_points(56, y - 5, 9, 0, 2*math.pi, 36), 'faint', 1.0, dash=True)
  shapes += poly(circle_points(250, y - 5, 9, 0, 2*math.pi, 36), 'faint', 1.3)
  shapes += [text(72, y, 'the circle in flat space', 'ink', 0.78),
             text(266, y, 'as a ruler held still measures it, the same on both sides', 'ink', 0.78),
             line((612, y - 5), (636, y - 5), 'u', width=1.6), text(644, y, 'the left side of the seam', 'ink', 0.78),
             line((782, y - 5), (806, y - 5), 'v', width=1.6), text(814, y, 'the right side of the seam', 'ink', 0.78),
             text(W/2, 562, 'Each small circle of space is stretched across the flow on its side of the seam, much exaggerated. '
                  "On the seam, both sides' circles are drawn.", 'ink', 0.78, anchor='middle'),
             text(W/2, 582, "On each side, the shape is the held-still circle squashed along that side's flow. This is the "
                  'length contraction seen by rulers falling with the flow.', 'ink', 0.78, anchor='middle'),
             text(W/2, 602, 'In the enlargements the stretch is drawn the same size at all three places. In truth it is weaker '
                  'further out.', 'faint', 0.72, anchor='middle')]
  return W, H, shapes



def spinswirl():
  """a spinning body's flow in the many-body model: Part 1's inflow, plus a swirl from the body's rotating matter,
  2GJ x r/c^2 r^3, falling off as 1/r^2 - much faster than the inflow's 1/sqrt r - and their sum, space spiralling in,
  the spiral tighter close in"""
  W, H = 760, 330
  shapes = []
  panels = ((130, 'the inflow, as in Part 1'), (380, 'the swirl from its spin'), (630, 'together'))
  R = 95
  for cx, title in panels:
    cy = 160
    for ring in (0.45, 0.72, 1.0):
      for k in range(12):
        a = 2*math.pi*(k + (0.5 if ring == 0.72 else 0))/12
        r = R*ring
        x, y = cx + r*math.cos(a), cy + r*math.sin(a)
        rin = -1.0/math.sqrt(ring)*14                          #inward, as 1/sqrt r
        sw = 6.0/ring**2                                       #round, as 1/r^2 (anticlockwise on the page: -y is up)
        sw = min(sw, 30)
        if title.startswith('the inflow'):
          dx, dy = rin*math.cos(a), rin*math.sin(a)
        elif title.startswith('the swirl'):
          dx, dy = sw*math.sin(a), -sw*math.cos(a)
        else:
          dx, dy = rin*math.cos(a) + sw*math.sin(a), rin*math.sin(a) - sw*math.cos(a)
        shapes.append(arrow((x, y), (x + dx, y + dy), 'u', 1.2))
    shapes.append(ellipse(cx, cy, 13, 13, 'sun', 0, 'sun'))
    shapes.append(text(cx, 34, title, 'ink', 0.9, anchor='middle'))
  shapes += [text(255, 166, '+', 'ink', 1.8, anchor='middle'), text(505, 166, '=', 'ink', 1.8, anchor='middle'),
             text(130, 300, '√(2GM/r), straight in', 'ink', 0.8, anchor='middle'),
             text(380, 300, '2GJ × r / c²r³: falls off as 1/r²', 'ink', 0.8, anchor='middle'),
             text(630, 300, 'space spirals in, the way it spins', 'ink', 0.8, anchor='middle')]
  #the spin's sense: a curved arrow round the body in the middle panel
  pts = circle_points(380, 160, 24, math.radians(200), math.radians(-60), 30)
  shapes += poly(pts, 'v', 1.6)
  shapes.append(arrow(pts[-3], pts[-1], 'v', 1.6))
  return W, H, shapes

def wavering():
  """a gravitational wave passing straight through the page: a ring of free particles at five moments of one period,
  stretched one way and squeezed the other, then the reverse; the arrows are the flow of space that does it"""
  W, H = 760, 300
  shapes = []
  R, cy = 46, 140
  labels = ('start', 'a quarter period', 'half a period', 'three quarters', 'one period')
  for k, label in enumerate(labels):
    cx = 90 + 145*k
    s = (0.0, 0.3, 0.0, -0.3, 0.0)[k]                      #the strain at this moment, much exaggerated
    shapes += poly(circle_points(cx, cy, R, 0, 2*math.pi, 60), 'faint', 0.8, dash=True)
    for j in range(12):
      a = 2*math.pi*j/12
      shapes.append(ellipse(cx + R*(1 + s)*math.cos(a), cy + R*(1 - s)*math.sin(a), 3.6, 3.6, 'v'))
    shapes.append(text(cx, 250, label, 'ink', 0.85, anchor='middle'))
  #the flow of space between the moments: out along one direction and in along the other, then the reverse
  for k, sign in ((0, 1), (1, -1), (2, -1), (3, 1)):
    cx = 90 + 145*k + 72
    for dx, dy in ((1, 0), (-1, 0)):
      a, b = ((cx + dx*4, cy - 78), (cx + dx*20, cy - 78)) if sign > 0 else ((cx + dx*20, cy - 78), (cx + dx*4, cy - 78))
      shapes.append(arrow(a, b, 'u', 1.2))
    for dy in (1, -1):
      a, b = ((cx, cy - 78 + dy*20), (cx, cy - 78 + dy*4)) if sign > 0 else ((cx, cy - 78 + dy*4), (cx, cy - 78 + dy*20))
      shapes.append(arrow(a, b, 'u', 1.2))
  shapes += [arrow((40, 281), (70, 281), 'u', 1.2), text(80, 286, 'the flow of space between one moment and the next', 'ink', 0.85),
             ellipse(470, 281, 3.6, 3.6, 'v'), text(482, 286, 'free particles, moving with their space', 'ink', 0.85)]
  return W, H, shapes


def wavedirections():
  """the two ways a wave can meet the plane the simulation works in: straight through it, when the plane holds both
  of the directions the wave stretches; and along it, when the plane holds the wave's direction of travel and only
  one of the directions it stretches"""
  W, H = 760, 330
  shapes = []
  #left: the plane seen at a slant, the wave coming straight through it
  (ax, ay), (bx, by), (cx_, cy_), (dx, dy) = (60, 230), (290, 230), (350, 130), (120, 130)
  shapes += poly([(ax, ay), (bx, by), (cx_, cy_), (dx, dy), (ax, ay)], 'ink', 1.0)
  mx, my = 205, 180
  shapes += poly([(mx + 62*math.cos(t) + 16*math.sin(t), my - 27*math.sin(t)) for t in [2*math.pi*k/60 for k in range(61)]], 'v', 1.6)
  shapes += [arrow((mx, 290), (mx, 236), 'u', 1.8), line((mx, 228), (mx, 184), 'u', dash=True, width=1.4), arrow((mx, 150), (mx, 62), 'u', 1.8),
             text(mx + 12, 80, 'the wave', 'u', 0.85),
             text(205, 34, 'Through the plane', 'ink', 0.95, anchor='middle', bold=True),
             text(205, 316, 'the ring is stretched and squeezed in the plane', 'ink', 0.8, anchor='middle')]
  #right: the plane face on, the wave travelling across it from left to right
  x0, x1, y0, y1 = 430, 720, 80, 250
  shapes.append(rect(x0, y0, x1 - x0, y1 - y0))
  for k in range(5):
    x = x0 + 35 + 55*k
    shapes.append(line((x, y0 + 8), (x, y1 - 8), 'faint', dash=True, width=0.9))
    spread = (1.35, 1.0, 0.65, 1.0, 1.35)[k]
    for j in (-2, -1, 0, 1, 2):
      shapes.append(ellipse(x, (y0 + y1)/2 + 22*spread*j, 3.4, 3.4, 'v'))
  shapes += [arrow((x0 + 20, y0 - 18), (x1 - 20, y0 - 18), 'u', 1.8), text((x0 + x1)/2, y0 - 26, 'the wave', 'u', 0.85, anchor='middle'),
             text((x0 + x1)/2, 34, 'Across the plane', 'ink', 0.95, anchor='middle', bold=True),
             text((x0 + x1)/2, 290, 'particles are spread apart and drawn together', 'ink', 0.8, anchor='middle'),
             text((x0 + x1)/2, 308, 'across the way the wave travels', 'ink', 0.8, anchor='middle')]
  return W, H, shapes

def seamclosed():
  """closed seams: with the constant between the two bodies' S taken far enough towards one body, the seam is a
  closed curve round it, with a tail along the axis behind it where the other body's paths meet; for two equal
  bodies, and for one ten times the other (studies/seam_smallest.py)"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import seam_smallest as ss
  from engine.two_centre import TwoCentreField
  from engine.backgrounds import seamAround
  W, H = 760, 470
  shapes = []
  D = ss.D
  panels = ((20, 'two equal bodies', ((1.0, 1, (0.1, 0.2, 0.3, 0.4), 'u'),)),
            (400, 'one ten times the other', ((10.0, 1, (0.2, 0.4, 0.6, 0.8), 'u'), (0.1, -1, (0.03, 0.06, 0.09, 0.115), 'v'))))
  for left, title, families in panels:
    S, cx, cy, half = 106, left + 170, 215, 1.58
    P = lambda x, y, cx=cx, cy=cy, S=S: (cx + S*x, cy - S*y)
    inside = lambda x, y: abs(x) < half and abs(y) < half
    shapes.append(rect(cx - S*half, cy - S*half, 2*S*half, 2*S*half, colour='faint'))
    q0 = families[0][0]
    engine = TwoCentreField(ss.bodies(q0))
    for line_ in seamAround(lambda p: engine.region(p), np.zeros(2), 0.005*D, 3*D, cells=(120, 96)):
      pts = [P(p[0]/D, p[1]/D) for p in line_ if inside(p[0]/D, p[1]/D)]
      if len(pts) > 1:
        shapes += poly(pts, 'ink', 2.0, dash=True)
    for q, side, fractions, colour in families:
      field = ss.bare(q)
      L = ss.bodyValue(field, q)
      for e in fractions:
        thetas = np.linspace(1e-6, math.pi - 1e-6, 121)
        r = [ss.seamRadius(field, -L + e*L, t) for t in thetas]
        for sign in (1, -1):
          pts = [P(side*(-0.5 + rr*math.cos(t)/D), sign*rr*math.sin(t)/D) for rr, t in zip(r, thetas)
                 if rr < math.inf and inside(side*(-0.5 + rr*math.cos(t)/D), rr*math.sin(t)/D)]
          if len(pts) > 1:
            shapes += poly(pts, colour, 1.4)
        back = r[-1]/D
        if 0.5 + back < half:
          shapes.append(line(P(side*(-0.5 - back), 0), P(side*(-half), 0), colour, dash=True, width=1.0))
    masses = (q0, 1.0)
    for bx, m in ((-0.5, masses[0]), (0.5, masses[1])):
      rad = 5*m**(1/3)
      shapes.append(ellipse(*P(bx, 0), rad, rad, 'sun', 0, 'sun'))
      shapes.append(ellipse(*P(bx, 0), 1.6, 1.6, 'ink'))
    shapes.append(text(cx, 24, title, 'ink', 0.95, anchor='middle'))
  shapes += [line((40, 412), (74, 412), 'ink', dash=True, width=2.0), text(82, 417, "the engine's seam, through the point where g = 0", 'ink', 0.85),
             line((40, 434), (74, 434), 'u', width=1.4), text(82, 439, 'closed seams round the left body, and (right panel, red) round the lighter body', 'ink', 0.85),
             line((40, 456), (74, 456), 'u', dash=True, width=1.0), text(82, 461, "each closed seam's tail: a second seam on the axis behind the body", 'ink', 0.85)]
  return W, H, shapes

def seamflow(e, title):
  """two equal bodies, the seam where S_0 = S_1 - L + e L (studies/seam_smallest.py: e = 1 is the engine's seam,
  half way; below 0.487 the seam closes round the left body), and the flow everywhere: each body's own inside its
  region. a closed seam has a tail on the axis behind the left body, where the right body's flow parts"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import seam_smallest as ss
  W, H = 600, 650
  D = ss.D
  S, cx, cy, half = 165, 300, 320, 1.65
  P = lambda x, y: (cx + S*x, cy - S*y)
  inside = lambda x, y: abs(x) < half and abs(y) < half
  field = ss.bare(1.0)
  L = ss.bodyValue(field, 1.0)
  a = -L + e*L
  shapes = [rect(cx - S*half, cy - S*half, 2*S*half, 2*S*half, colour='faint')]
  #the flow, on a grid: the left body's inside its region, the right body's outside
  for i in range(-8, 9):
    for j in range(-8, 9):
      x, y = 0.2*i + 0.1, 0.2*j + 0.1
      if y < 0:
        continue                                         #the lower half is the upper half's mirror image
      if min(math.hypot(x + 0.5, y), math.hypot(x - 0.5, y)) < 0.09:
        continue
      pos = np.array([x*D, y*D])
      region = 0 if ss.difference(field, pos) < a else 1
      d = field.direction(pos, region)
      speed = math.sqrt(1/math.hypot(x + 0.5, y) + 1/math.hypot(x - 0.5, y))     #in units of sqrt(2GM/D)
      n = min(0.085*speed, 0.17)
      for sign in (1, -1):
        shapes.append(arrow(P(x - d[0]*n/2, sign*(y - d[1]*n/2)), P(x + d[0]*n/2, sign*(y + d[1]*n/2)),
                            'u' if region == 0 else 'w', 1.0))
  #the seam, along rays out of the left body
  thetas = np.linspace(1e-6, math.pi - 1e-6, 241)
  r = [ss.seamRadius(field, a, t) for t in thetas]
  for sign in (1, -1):
    pts = [P(-0.5 + rr*math.cos(t)/D, sign*rr*math.sin(t)/D) for rr, t in zip(r, thetas)
           if rr < math.inf and inside(-0.5 + rr*math.cos(t)/D, rr*math.sin(t)/D)]
    if len(pts) > 1:
      shapes += poly(pts, 'v', 2.2)
  back = r[-1]/D
  if back < math.inf:
    shapes.append(line(P(-0.5 - min(back, half - 0.5), 0), P(-half, 0), 'v', dash=True, width=2.0))
  for bx in (-0.5, 0.5):
    shapes += [ellipse(*P(bx, 0), 8, 8, 'sun', 0, 'sun'), ellipse(*P(bx, 0), 2, 2, 'ink')]
  shapes += [text(cx, 26, title, 'ink', 1.0, anchor='middle'),
             arrow((40, 610), (74, 610), 'u', 1.0), text(82, 615, "the left body's flow", 'ink', 0.85),
             arrow((230, 610), (264, 610), 'w', 1.0), text(272, 615, "the right body's flow", 'ink', 0.85),
             line((430, 610), (464, 610), 'v', width=2.2), text(472, 615, 'the seam', 'ink', 0.85)]
  if back < math.inf:
    shapes += [line((430, 632), (464, 632), 'v', dash=True, width=2.0), text(472, 637, 'its tail', 'ink', 0.85)]
  return W, H, shapes

SEAMFLOWS = {'seamflow1': (1.0, "1. The engine's seam, half way between the bodies"),
             'seamflow2': (0.6, '2. An open seam, moved towards the left body'),
             'seamflow3': (0.3, '3. A closed seam round the left body, with its tail'),
             'seamflow4': (0.1, '4. A small closed seam: nearly all the flow is the right body\'s')}

# --- Appendix B, Explanatory Notes ------------------------------------------------------------------------------------

def gravitywell():
  """Newton's potential round the Earth as a well, against distance from the centre in Earth radii: at any point the
  slope of the curve is the pull g, the depth below the top is the potential, and the speed needed to climb from
  there to the top is the escape speed"""
  W, H = 760, 465
  x0, x1, top, base = 90, 700, 90, 350                 #r = 0 at x0; the top is potential 0; the base is the surface's depth
  sx = (x1 - x0)/7.0
  P = lambda r, phi: (x0 + sx*r, top - (base - top)*phi)     #phi = -1/r, in units of the surface's depth
  rs = [1 + 6*i/300 for i in range(301)]
  shapes = [rect(x0, top - 40, sx, base - top + 80, 'fill', colour='faint'),
            text(x0 + sx/2, base + 28, 'the Earth', 'ink', 0.85, anchor='middle'),
            line((x0, top), (x1 + 20, top), 'ink', dash=True, width=0.9),
            text(x1 + 20, top - 8, 'far away: potential 0', 'ink', 0.85, anchor='end')]
  shapes += poly([P(r, -1/r) for r in rs], 'ink', 2.2)
  shapes += [line((x0, base + 50), (x1 + 20, base + 50), 'ink', width=0.8)]
  for k in range(1, 8):
    shapes += [line((x0 + sx*k, base + 46), (x0 + sx*k, base + 54), 'ink', width=0.8),
               text(x0 + sx*k, base + 70, '%d' % k, 'ink', 0.8, anchor='middle')]
  shapes.append(text((x0 + x1)/2 + 60, base + 70 + 18, "distance from the Earth's centre, in Earth radii", 'ink', 0.85, anchor='middle'))
  #a ball at 2 radii: the slope (the pull), the depth (the potential), and the climb (the escape speed)
  r = 2.0
  bx, by = P(r, -1/r)
  slope = (base - top)/r**2/sx                          #dy/dx on screen: downwards towards the Earth
  d = 62
  n = math.hypot(1, slope)
  shapes += [line((bx - d/n, by + d*slope/n), (bx + d/n, by - d*slope/n), 'u', width=2.4),
             text(bx + 24, by + 46, 'the slope here is the pull, g', 'u', 0.9),
             arrow((bx, by - 20), (bx, top + 3), 'v', 2.0), arrow((bx, top + 3), (bx, by - 20), 'v', 2.0),
             text(bx + 10, top + 34, 'the depth here is the potential, Φ', 'v', 0.9),
             ellipse(bx, by - 9, 9, 9, 'apple', 0, 'ink')]
  #the climb out: an arrow up the curve from the ball
  climb = [P(q, -1/q) for q in (2.5 + 3.6*i/40 for i in range(41))]
  shapes += poly([(x, y + 16) for x, y in climb[:-1]], 'w', 2.0)
  shapes.append(arrow((climb[-2][0], climb[-2][1] + 16), (climb[-1][0] + 8, climb[-1][1] + 15.4), 'w', 2.0))
  shapes.append(text(P(4.6, 0)[0], P(4.6, -1/4.6)[1] + 50, 'the speed needed to climb out from here', 'w', 0.9, anchor='middle'))
  shapes.append(text(P(4.6, 0)[0], P(4.6, -1/4.6)[1] + 70, 'is the escape speed', 'w', 0.9, anchor='middle'))
  shapes.append(text(W/2, 28, "Newton's gravity round the Earth, drawn as a well", 'ink', 1.0, anchor='middle'))
  return W, H, shapes


def gravitycurves():
  """how the pull, the potential's depth and the escape speed each fall with distance from a body: as 1/r^2, 1/r and
  1/sqrt(r). each curve is 1 at the surface; at twice the distance they are a quarter, a half and 0.71"""
  W, H = 780, 330
  shapes = []
  panels = ((30, 'the pull, g', 'falls as 1/r²', lambda r: 1/r**2, '¼', 'u'),
            (285, "the potential's depth, |Φ|", 'falls as 1/r', lambda r: 1/r, '½', 'v'),
            (540, 'the escape speed', 'falls as 1/√r', lambda r: 1/math.sqrt(r), '0.71', 'w'))
  for left, title, law, f, at2, colour in panels:
    x0, x1, top, base = left + 30, left + 215, 90, 250
    sx, sy = (x1 - x0)/5.0, base - top
    P = lambda r: (x0 + sx*(r - 1), base - sy*f(r))
    shapes += [line((x0, base), (x1, base), 'ink', width=0.8), line((x0, base), (x0, top - 8), 'ink', width=0.8),
               text((x0 + x1)/2, 30, title, 'ink', 0.95, anchor='middle'), text((x0 + x1)/2, 52, law, colour, 0.9, anchor='middle'),
               text(x0 - 8, top + 5, '1', 'ink', 0.8, anchor='end'), text(x0 - 8, base + 5, '0', 'ink', 0.8, anchor='end')]
    for k in range(1, 7):
      shapes += [line((x0 + sx*(k - 1), base - 3), (x0 + sx*(k - 1), base + 3), 'ink', width=0.8),
                 text(x0 + sx*(k - 1), base + 20, '%d' % k, 'ink', 0.8, anchor='middle')]
    shapes += poly([P(1 + 5*i/200) for i in range(201)], colour, 2.2)
    px, py = P(2)
    shapes += [line((px, base), (px, py), 'faint', dash=True, width=1.0), line((x0, py), (px, py), 'faint', dash=True, width=1.0),
               ellipse(px, py, 3.5, 3.5, colour, 0, colour), text(px + 8, py - 6, at2, colour, 0.9)]
  shapes.append(text(W/2, 300, "distance from the body's centre, in units of its radius; each curve is 1 at the surface", 'ink', 0.85, anchor='middle'))
  return W, H, shapes


def lightclock():
  """a light clock, two mirrors with a flash of light going between them: at rest, one tick is the light going up and
  back; seen moving, the light has to travel a slanting path that is longer, at the same speed, so the tick takes
  longer"""
  W, H = 760, 380
  top, base = 110, 270
  shapes = [text(160, 30, 'a light clock at rest', 'ink', 0.95, anchor='middle'),
            text(520, 30, 'the same clock, seen moving past', 'ink', 0.95, anchor='middle')]
  mirror = lambda x: [line((x - 30, top), (x + 30, top), 'ink', width=3.0), line((x - 30, base), (x + 30, base), 'ink', width=3.0)]
  shapes += mirror(160)
  shapes += [arrow((152, base - 4), (152, top + 6), 'v', 2.0), arrow((168, top + 4), (168, base - 6), 'v', 2.0),
             text(160, 310, 'one tick: the light goes', 'ink', 0.85, anchor='middle'),
             text(160, 330, 'straight up and back', 'ink', 0.85, anchor='middle'),
             text(205, (top + base)/2 + 5, 'L', 'ink', 0.95, math_=True),
             line((196, top + 4), (196, base - 4), 'faint', width=1.0)]
  xs = (380, 520, 660)
  for k, x in enumerate(xs):
    for m in mirror(x):
      shapes.append(m if k != 1 else m)
  shapes += [arrow((xs[0], base - 4), (xs[1] - 3, top + 6), 'v', 2.0), arrow((xs[1] + 3, top + 4), (xs[2], base - 6), 'v', 2.0),
             arrow((xs[0] - 20, base + 26), (xs[2] + 20, base + 26), 'u', 2.0),
             text(xs[1], base + 20, '', 'ink'), text(xs[2] + 28, base + 31, 'v', 'u', 1.1, math_=True),
             text(520, 330, 'the light travels a longer, slanting path at the same speed,', 'ink', 0.85, anchor='middle'),
             text(520, 350, 'so the tick takes longer', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def orderscale():
  """how strong gravity is in different places, as GM/(r c^2), which is about v^2/c^2 for something in orbit there: on
  a scale of powers of ten from 10^-10 to 1. each order beyond Newton is smaller than the last by this factor"""
  W, H = 780, 330
  x0, x1, y = 60, 730, 170
  sx = (x1 - x0)/10.0
  X = lambda value: x1 + sx*math.log10(value)
  sup = {'-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'}
  shapes = [line((x0, y), (x1, y), 'ink', width=1.2),
            text(W/2, 28, 'How strong gravity is: GM/rc², about v²/c² for an orbit there', 'ink', 1.0, anchor='middle')]
  for k in range(-10, 1):
    label = '1' if k == 0 else '10' + ''.join(sup[ch] for ch in str(k))
    shapes += [line((X(10.0**k), y - 5), (X(10.0**k), y + 5), 'ink', width=1.0)]
    shapes.append(text(X(10.0**k), y + 24, label, 'ink', 0.8, anchor='middle'))
  places = ((6.96e-10, "the Earth's surface", -1, 0), (9.9e-9, "the Earth's orbit round the Sun", 1, 0),
            (2.55e-8, "Mercury's orbit", -1, 1), (2.1e-6, "the Sun's surface", -1, 0),
            (5e-6, 'a close pair of neutron stars', 1, 1), (0.17, "a neutron star's surface", -1, 0),
            (0.5, "a black hole's horizon", 1, 0))
  for value, words, side, level in places:
    px = X(value)
    if side < 0:
      ty = y - 34 - 26*level
      shapes += [line((px, y - 6), (px, ty + 6), 'faint', width=1.0), text(px, ty, words, 'ink', 0.85, anchor='middle')]
    else:
      ty = y + 60 + 26*level
      shapes += [line((px, y + 30), (px, ty - 14), 'faint', width=1.0), text(px, ty, words, 'ink', 0.85, anchor='middle')]
    shapes.append(ellipse(px, y, 4.5, 4.5, 'v', 0, 'v'))
  shapes += [arrow((x0 + 40, 292), (x0, 292), 'u', 1.6), text(x0 + 48, 297, "weak: Newton's gravity is nearly exact", 'u', 0.85),
             arrow((x1 - 40, 292), (x1, 292), 'v', 1.6), text(x1 - 48, 297, 'strong: every order matters', 'v', 0.85, anchor='end')]
  return W, H, shapes


def moments():
  """the same events round one body, labelled by two families of clocks. space across, time up, the body's world line
  at the left of each panel. left: the moments of clocks held still are level lines, and events A and B are at the
  same time. right: the moments of clocks falling with space, T = t + S/c^2, are curves that are highest at the body
  and fall away with distance, and the same A and B are at different times"""
  W, H = 780, 410
  shapes = []
  for left, title, curved in ((40, 'moments of clocks held still', False), (410, 'moments of clocks falling with space', True)):
    x0, x1, top, base = left + 30, left + 320, 80, 320
    shapes += [text((x0 + x1)/2, 30, title, 'ink', 0.95, anchor='middle'),
               line((x0, base + 14), (x0, top - 20), 'ink', width=2.6), text(x0, top - 30, 'the body', 'ink', 0.85, anchor='middle'),
               arrow((x0 - 22, base), (x0 - 22, top), 'faint', 1.2), text(x0 - 28, top + 4, 'time', 'ink', 0.8, anchor='end'),
               arrow((x0 + 30, base + 34), (x1, base + 34), 'faint', 1.2), text(x1, base + 54, 'distance from the body', 'ink', 0.8, anchor='end')]
    drop = lambda x: 62*math.sqrt((x - x0)/(x1 - x0)) if curved else 0.0
    for k in range(5):
      y = base - 20 - 46*k
      shapes += poly([(x0 + (x1 - x0)*i/60, y + drop(x0 + (x1 - x0)*i/60) - (62 if curved else 0)*0.5) for i in range(61)],
                     'u' if curved else 'w', 1.6)
    ax, bx, y = x0 + 60, x0 + 250, base - 20 - 46*2
    for x, name in ((ax, 'A'), (bx, 'B')):
      shapes += [ellipse(x, y, 5, 5, 'v', 0, 'v'), text(x + 9, y + 22, name, 'v', 1.0, bold=True)]
    shapes.append(text((x0 + x1)/2, base + 82, 'A and B are on the same moment' if not curved else 'the same A and B are on different moments',
                       'ink', 0.85, anchor='middle'))
  return W, H, shapes


def flowreading():
  """three things a field of arrows can do: point down a slope (the arrows are the slope of a map of heights, drawn
  as rings); spread (more leaves a region than enters it); and swirl (the arrows go round)"""
  W, H = 780, 330
  shapes = []
  panels = ((30, 'slope', 'the arrows point downhill', 'on a map of heights'),
            (285, 'spreading', 'more flows out of the ring', 'than into it'),
            (540, 'swirl', 'the flow goes round,', 'and would turn a paddle wheel'))
  for k, (left, title, a, b) in enumerate(panels):
    cx, cy = left + 105, 150
    shapes += [text(cx, 30, title, 'ink', 1.0, anchor='middle', bold=True), text(cx, 272, a, 'ink', 0.85, anchor='middle'),
               text(cx, 292, b, 'ink', 0.85, anchor='middle')]
    if k == 0:
      for r in (28, 54, 80):
        shapes.append(('rect', cx - r, cy - r, 2*r, 2*r, None, False, 'faint', r))
    else:
      shapes.append(('rect', cx - 46, cy - 46, 92, 92, None, True, 'faint', 46))
    for j in range(8):
      t = 2*math.pi*j/8 + (0.0 if k != 0 else math.pi/8)
      c, s_ = math.cos(t), math.sin(t)
      if k == 0:                                  #down the slope, towards the middle
        shapes.append(arrow((cx + 76*c, cy + 76*s_), (cx + 40*c, cy + 40*s_), 'u', 1.8))
      elif k == 1:                                #outward, growing
        shapes += [arrow((cx + 14*c, cy + 14*s_), (cx + 34*c, cy + 34*s_), 'u', 1.4),
                   arrow((cx + 52*c, cy + 52*s_), (cx + 92*c, cy + 92*s_), 'u', 2.0)]
      else:                                       #round
        for r, n in ((30, 20), (70, 34)):
          shapes.append(arrow((cx + r*c + n/2*s_, cy + r*s_ - n/2*c), (cx + r*c - n/2*s_, cy + r*s_ + n/2*c), 'u', 1.8))
  return W, H, shapes


def convergence():
  """how a simulation's error shrinks as its step is halved: a first-order step's error halves each time, and a
  second-order step's falls to a quarter"""
  W, H = 780, 380
  x0, x1, top, base = 110, 520, 70, 290
  steps = (1.0, 0.5, 0.25, 0.125)
  X = lambda h: x0 + (x1 - x0)*(1 - math.log2(1/h)/3.4)
  Y = lambda e: base - (base - top)*e
  shapes = [line((x0 - 40, base), (x1 + 10, base), 'ink', width=0.8), line((x0 - 40, base), (x0 - 40, top - 14), 'ink', width=0.8),
            text(x0 - 48, top + 5, '1', 'ink', 0.8, anchor='end'), text(x0 - 48, base + 5, '0', 'ink', 0.8, anchor='end'),
            text(x0 - 48, (top + base)/2 + 5, '½', 'ink', 0.8, anchor='end'),
            text(x0 - 40, top - 24, 'the error, as a share of its size at the full step', 'ink', 0.85),
            text((x0 + x1)/2, base + 58, 'the step', 'ink', 0.85, anchor='middle')]
  for h, name in zip(steps, ('full', 'half', 'a quarter', 'an eighth')):
    shapes += [line((X(h), base - 4), (X(h), base + 4), 'ink', width=0.8), text(X(h), base + 24, name, 'ink', 0.85, anchor='middle')]
  for order, colour, words, dy in ((1, 'v', 'a first-order step:', 0), (2, 'u', 'a second-order step:', 0)):
    pts = [(X(h), Y(h**order)) for h in steps]
    shapes += poly(pts, colour, 2.0)
    for q in pts:
      shapes.append(ellipse(q[0], q[1], 4.5, 4.5, colour, 0, colour))
    shapes.append(text(x1 + 30, Y(0.75 if order == 1 else 0.45), words, colour, 0.9))
    shapes.append(text(x1 + 30, Y(0.75 if order == 1 else 0.45) + 20, 'the error halves' if order == 1 else 'the error falls to a quarter', colour, 0.9))
  return W, H, shapes


def parcelshape():
  """a small cube of space followed as it falls towards one body (studies/space_conservation.py): drawn at five
  distances, to the same scale. it is stretched along the flow as r^-1/2 and squeezed across it as r, so its volume
  falls as r^3/2"""
  W, H = 780, 330
  shapes = [text(W/2, 28, 'A cube of space followed as it falls towards one body', 'ink', 1.0, anchor='middle')]
  size, y = 44, 150
  xs = (80, 195, 320, 465, 645)
  for x, r in zip(xs, (1.0, 0.56, 0.32, 0.18, 0.10)):
    along, across = size*r**-0.5, size*r
    shapes += [rect(x - along/2, y - across/2, along, across, 'fill', colour='u'),
               text(x, y + 62, '1 (the start)' if r == 1 else '%.2f' % r, 'ink', 0.85, anchor='middle'),
               text(x, y + 84, 'volume %s' % ('1' if r == 1 else '%.2f' % r**1.5), 'ink', 0.85, anchor='middle')]
  shapes += [text(xs[0], y + 62, '', 'ink'), arrow((60, 262), (700, 262), 'faint', 1.4),
             text(710, 267, 'the body', 'ink', 0.85), ellipse(770, 262, 0, 0, 'ink'),
             text(W/2, 300, 'the numbers are the distance from the body, as a share of the starting distance', 'ink', 0.85, anchor='middle')]
  return W, H, shapes


def parcelvolume():
  """the volume of a followed piece of space against time, each as a share of its start and of the time it takes to
  reach 400 km from a body (studies/space_conservation.py): round one body it falls in a straight line; round two
  equal bodies, from the seam and from far away, it falls faster at first and slower later"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import space_conservation as sc
  W, H = 780, 400
  x0, x1, top, base = 90, 520, 60, 320
  P = lambda t, v: (x0 + (x1 - x0)*t, base - (base - top)*v)
  D = sc.D
  equal = sc.Flow([(1.0, -D/2), (1.0, D/2)])
  runs = [('one body: a straight line', [(0.0, 1.0), (1.0, 0.0)], 'ink'),
          ('two equal bodies, from the seam', sc.follow(equal, -1e-4*D, 0.3*D, 0.02, sc.NEAR*D, 0), 'v'),
          ('two equal bodies, from far away', sc.follow(equal, -3.0*D, 4.0*D, 0.02, sc.NEAR*D), 'u')]
  shapes = [line((x0, base), (x1 + 10, base), 'ink', width=0.8), line((x0, base), (x0, top - 12), 'ink', width=0.8),
            text(x0 - 8, top + 5, '1', 'ink', 0.8, anchor='end'), text(x0 - 8, base + 5, '0', 'ink', 0.8, anchor='end'),
            text(x0 - 8, (top + base)/2 + 5, '½', 'ink', 0.8, anchor='end'),
            text(x0, top - 22, 'volume, as a share of the start', 'ink', 0.85),
            text(x0, base + 24, 'start', 'ink', 0.8, anchor='middle'), text(x1, base + 24, 'reaches the body', 'ink', 0.8, anchor='middle'),
            text((x0 + x1)/2, base + 52, 'time, as a share of the whole fall', 'ink', 0.85, anchor='middle')]
  for k, (words, rows, colour) in enumerate(runs):
    if len(rows) == 2:
      pts = [P(*q) for q in rows]
    else:
      end = rows[-1][0]
      pts = [P(r[0]/end, r[6]) for r in rows]
    shapes += poly(pts, colour, 2.2 if colour == 'ink' else 2.0)
    shapes += [line((x1 + 40, top + 40 + 30*k), (x1 + 70, top + 40 + 30*k), colour, width=2.2),
               text(x1 + 78, top + 45 + 30*k, words, 'ink', 0.85)]
  return W, H, shapes


def twoflows():
  """one place between two equal bodies, and a small square of space followed from it three ways
  (studies/space_conservation.py): in the left body's flow, in the right body's flow, and in the left body's flow for
  ten seconds and then handed to the right body's. each square is drawn at several moments with the shape it has then,
  enlarged, in the plane through both bodies"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import space_conservation as sc
  W, H = 780, 440
  D = sc.D
  equal = sc.Flow([(1.0, -D/2), (1.0, D/2)])
  S = 600/(2.3e8)
  P = lambda x, y: (W/2 + S*x, 330 - S*y)
  x0, s0, size = -0.25*D, 0.3*D, 11
  shapes = [text(W/2, 26, 'A square of space followed from one place, three ways', 'ink', 1.0, anchor='middle'),
            line(P(0, -0.06e8), P(0, 0.78e8), 'ink', dash=True, width=1.4),
            text(P(0, 0.78e8)[0], P(0, 0.78e8)[1] - 8, "the simulation's seam", 'ink', 0.8, anchor='middle')]
  for bx, name in ((-D/2, 'left body'), (D/2, 'right body')):
    shapes += [ellipse(*P(bx, 0), 8, 8, 'sun', 0, 'sun'), ellipse(*P(bx, 0), 2, 2, 'ink'),
               text(P(bx, 0)[0], P(bx, 0)[1] + 26, name, 'ink', 0.85, anchor='middle')]

  def square(pos, F, colour):
    corners = [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]
    cx, cy = P(pos[0], pos[1])
    return poly([(cx + size*(F[0, 0]*a + F[0, 1]*b), cy - size*(F[1, 0]*a + F[1, 1]*b)) for a, b in corners], colour, 1.8)

  def leg(region, times, colour, pos=(x0, s0), F=None, t0=0.0, dash=False):
    """the path, and the square at each of times; returns where and how it ends"""
    pos, F = np.array(pos, dtype=float), (np.eye(3) if F is None else F)
    t, out = t0, []
    for until in times:
      rows, pos, F = sc.follow(equal, pos[0], pos[1], 0.02, sc.NEAR*D, region, F0=F, t0=t, until=until, full=True)
      t = rows[-1][0]
      out += poly([P(r[1], r[2]) for r in rows], colour, 1.2, dash=dash)
      out += square(pos, F, colour)
    rows = sc.follow(equal, pos[0], pos[1], 0.02, 8e-3*D, region, F0=F, t0=t)
    out += poly([P(r[1], r[2]) for r in rows], colour, 1.2, dash=dash)
    return out, pos, F

  shapes += square((x0, s0), np.eye(3), 'ink')
  left, _, _ = leg(0, (7.0, 14.0, 20.0), 'u')
  right, _, _ = leg(1, (15.0, 30.0, 45.0, 57.0), 'v')
  first, pos, F = leg(0, (10.0,), 'w')
  handed, _, _ = leg(1, (30.0, 50.0, 66.0), 'w', pos, F, 10.0, dash=True)
  shapes += first + left + right + handed
  shapes += [text(P(x0, s0)[0], P(x0, s0)[1] - 22, 'the start', 'ink', 0.85, anchor='middle'),
             line((60, 395), (94, 395), 'u', width=2.0), text(102, 400, "in the left body's flow", 'ink', 0.85),
             line((270, 395), (304, 395), 'v', width=2.0), text(312, 400, "in the right body's flow", 'ink', 0.85),
             line((490, 395), (524, 395), 'w', dash=True, width=2.0), text(532, 400, 'handed over after 10 s', 'ink', 0.85),
             text(W/2, 425, 'each outline is the square at a later moment, drawn larger than life', 'ink', 0.8, anchor='middle')]
  return W, H, shapes


def flowfringes():
  """two equal bodies' flows added as waves (studies/flow_superposition.py): the bright fringes, where the two waves
  are in step, are the curves where S_0 - S_1 is a whole number of wavelengths - the same curves as the possible
  seams (studies/seam_smallest.py). drawn for a wavelength that puts 25 fringes on the line between the bodies; the
  simulation's seam is the middle one"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import seam_smallest as ss
  W, H = 760, 560
  D = ss.D
  S, cx, cy, halfx, halfy = 250, 380, 290, 1.4, 0.95
  P = lambda x, y: (cx + S*x, cy - S*y)
  inside = lambda x, y: abs(x) < halfx and abs(y) < halfy
  field = ss.bare(1.0)
  L = ss.bodyValue(field, 1.0)
  shapes = [rect(cx - S*halfx, cy - S*halfy, 2*S*halfx, 2*S*halfy, colour='faint'),
            text(W/2, 26, 'The two flows added as waves: where they are in step', 'ink', 1.0, anchor='middle')]
  thetas = np.concatenate([np.linspace(1e-6, 0.9*math.pi, 91), math.pi - 0.1*math.pi*np.logspace(0, -3, 20)])
  N = 13
  for n in range(0, N):
    a = -n*2*L/N                                   #this fringe and its mirror image
    r = [ss.seamRadius(field, a, t) for t in thetas]
    for mirror in ((1, -1) if n else (1,)):
      for sign in (1, -1):
        run = []
        for rr, t in zip(r, thetas):
          x, y = mirror*(-0.5 + rr*math.cos(t)/D), sign*rr*math.sin(t)/D
          if rr < math.inf and inside(x, y):
            run.append(P(x, y))
          elif len(run) > 1:
            shapes += poly(run, 'ink' if n == 0 else 'u', 2.4 if n == 0 else 1.1, dash=(n == 0))
            run = []
          else:
            run = []
        if len(run) > 1:
          shapes += poly(run, 'ink' if n == 0 else 'u', 2.4 if n == 0 else 1.1, dash=(n == 0))
  for bx in (-0.5, 0.5):
    shapes += [ellipse(*P(bx, 0), 8, 8, 'sun', 0, 'sun'), ellipse(*P(bx, 0), 2, 2, 'ink')]
  shapes += [line((150, 540), (184, 540), 'u', width=1.4), text(192, 545, 'a fringe: the two waves in step', 'ink', 0.85),
             line((440, 540), (474, 540), 'ink', dash=True, width=2.4), text(482, 545, "the simulation's seam", 'ink', 0.85)]
  return W, H, shapes


def meanflow():
  """the mean of two equal bodies' flows, each weighted by its density (studies/flow_superposition.py's grid): arrows
  whose length is the mean flow's speed as a share of the escape speed there. it has no seam, and it is slow between
  the bodies, where the two flows oppose each other"""
  import json
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  cache = os.path.join(ROOT, 'notes', 'review', 'scratch', 'flow_superposition_grid.json')
  if os.path.exists(cache):
    with open(cache) as f:
      data = json.load(f)
  else:
    import flow_superposition as fs
    data = fs.grid()
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    with open(cache, 'w') as f:
      json.dump(data, f)
  W, H = 760, 560
  D = data['D']
  S, cx, cy = 250, 380, 290
  P = lambda x, y: (cx + S*x/D, cy - S*y/D)
  shapes = [rect(cx - S*1.4, cy - S*0.95, 2*S*1.4, 2*S*0.95, colour='faint'),
            text(W/2, 26, 'The mean of the two flows', 'ink', 1.0, anchor='middle'),
            line(P(0, -0.95*D), P(0, 0.95*D), 'faint', dash=True, width=1.2)]
  G_, MS_ = 6.6743e-11, 1.98847e30
  for k, row in enumerate(data['rows']):
    i, j = k % data['nx'], k // data['nx']
    if row is None or i % 3 or j % 3 or j == 0:
      continue
    x, s, u0x, u0s, r0, _, u1x, u1s, r1, _ = row
    mx, ms = (r0*u0x + r1*u1x)/(r0 + r1), (r0*u0s + r1*u1s)/(r0 + r1)
    escape = math.sqrt(2*G_*MS_*sum(m/math.hypot(x - bx, s) for m, bx in zip(data['masses'], (-D/2, D/2))))
    scale = 0.085*D/escape                               #an arrow as long as this for the full escape speed
    for sign in (1, -1):
      a = P(x - mx*scale/2, sign*(s - ms*scale/2))
      b = P(x + mx*scale/2, sign*(s + ms*scale/2))
      shapes.append(arrow(a, b, 'u', 1.2))
  for bx in (-0.5, 0.5):
    shapes += [ellipse(*P(bx*D, 0), 8, 8, 'sun', 0, 'sun'), ellipse(*P(bx*D, 0), 2, 2, 'ink')]
  shapes += [arrow((120, 540), (120 + 0.085*S, 540), 'u', 1.2), text(120 + 0.085*S + 10, 545, 'an arrow this long: the escape speed', 'ink', 0.85),
             line((450, 540), (484, 540), 'faint', dash=True, width=1.2), text(492, 545, 'where the single flow has its seam', 'ink', 0.85)]
  return W, H, shapes


def tailwave():
  """the brightness of the right body's stream across its tail, behind the left body (studies/flow_superposition.py's
  tail.json): the two sheets as rays, whose density goes as one over the distance from the line, against the wave
  that stays finite there, for the fringe diagram's wavelength; each as a multiple of the left body's own stream's
  density on the line"""
  import json
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import flow_superposition as fs
  cache = os.path.join(ROOT, 'notes', 'review', 'scratch', 'flow_superposition_tail.json')
  if not os.path.exists(cache):
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    fs.tail([], os.path.dirname(cache))
    os.rename(os.path.join(os.path.dirname(cache), 'tail.json'), cache)
  with open(cache) as f:
    data = json.load(f)
  W, H = 680, 400
  x0, x1, top, base = 90, 620, 60, 320
  D, most = data['D'], 4.0
  X = lambda s: x0 + (x1 - x0)*s/(0.25*D)
  Y = lambda v: base - (base - top)*min(v, most)/most
  shapes = [line((x0, base), (x1 + 10, base), 'ink', width=0.8), line((x0, base), (x0, top - 12), 'ink', width=0.8),
            text(x0, top - 22, "brightness, as a multiple of the left body's own stream there", 'ink', 0.85),
            text((x0 + x1)/2, base + 52, 'distance from the line through the bodies, in units of D', 'ink', 0.85, anchor='middle')]
  for v in range(0, 5):
    shapes += [line((x0 - 4, Y(v)), (x0 + 4, Y(v)), 'ink', width=0.8), text(x0 - 10, Y(v) + 5, '%d' % v, 'ink', 0.8, anchor='end')]
  for k in range(0, 6):
    shapes += [line((X(0.05*k*D), base - 4), (X(0.05*k*D), base + 4), 'ink', width=0.8),
               text(X(0.05*k*D), base + 24, '%.2f' % (0.05*k), 'ink', 0.8, anchor='middle')]
  rays = [(X(s), Y((sheet[0]**2 + sheet[1]**2)/data['near'])) for s, sheet in zip(data['s'], data['sheets'])]
  wave = [(X(s), Y(abs(fs.tailWaves(sheet, data['kappa'])[1])**2/data['near'])) for s, sheet in zip(data['s'], data['sheets'])]
  shapes += poly([q for q in rays if q[1] > top + 1], 'v', 1.6, dash=True) + poly(wave, 'u', 2.2)
  shapes += [line((x0, Y(1)), (x1, Y(1)), 'faint', dash=True, width=1.0),
             line((330, 90), (360, 90), 'v', dash=True, width=1.6), text(368, 95, 'the two sheets as rays', 'ink', 0.85),
             line((330, 116), (360, 116), 'u', width=2.2), text(368, 121, 'the wave that stays finite', 'ink', 0.85),
             line((330, 142), (360, 142), 'faint', dash=True, width=1.0), text(368, 147, "the left body's own stream", 'ink', 0.85)]
  return W, H, shapes


TESTS = os.path.join(ROOT, 'docs', 'part1', 'tests', 'images')
PART1 = os.path.join(ROOT, 'docs', 'part1', 'images')
PART2 = os.path.join(ROOT, 'docs', 'part2', 'images')
PART6 = os.path.join(ROOT, 'docs', 'part6', 'images')
PART3 = os.path.join(ROOT, 'docs', 'part3', 'images')
PART4 = os.path.join(ROOT, 'docs', 'part4', 'images')
PART5 = os.path.join(ROOT, 'docs', 'part5', 'images')
SIMS = os.path.join(ROOT, 'docs', 'tools', 'images')
NOTES = os.path.join(ROOT, 'docs', 'explanatory-notes', 'images')
def onewave():
  """one body's stream as a wave. left: the flow, straight in, and the wavefronts, spheres on which S = 2 sqrt(2GMr)
  takes evenly spaced values, so their radii go as the squares of whole numbers and they crowd together towards the
  body, where the flow is fast and the wavelength short. right: the stream's density, as distance^(-3/2)"""
  W, H = 780, 430
  cx, cy = 215, 225
  shapes = [text(cx, 28, "One body's stream, and its wavefronts", 'ink', 1.0, anchor='middle')]
  for n in range(2, 7):
    r = 5*n*n
    shapes += poly(circle_points(cx, cy, r, 0, 2*math.pi, 90), 'u', 1.1)
  for k in range(12):
    a = (k + 0.5)*math.pi/6
    c, s_ = math.cos(a), math.sin(a)
    shapes.append(arrow((cx + 172*c, cy + 172*s_), (cx + 96*c, cy + 96*s_), 'faint', 1.3))
    shapes.append(arrow((cx + 78*c, cy + 78*s_), (cx + 30*c, cy + 30*s_), 'faint', 1.3))
  shapes += [ellipse(cx, cy, 8, 8, 'sun', 0, 'sun'), ellipse(cx, cy, 2, 2, 'ink'),
             line((40, 410), (74, 410), 'u', width=1.4), text(82, 415, 'a wavefront', 'ink', 0.85),
             arrow((190, 410), (224, 410), 'faint', 1.3), text(232, 415, 'the flow of space', 'ink', 0.85)]
  x0, x1, base, top = 480, 730, 350, 90
  shapes += [text((x0 + x1)/2, 28, "The stream's density", 'ink', 1.0, anchor='middle'),
             line((x0, base), (x1 + 10, base), 'ink', width=0.8), line((x0, base), (x0, top - 12), 'ink', width=0.8),
             text((x0 + x1)/2, base + 40, 'distance from the body', 'ink', 0.85, anchor='middle'),
             text(x0 - 10, top - 20, 'density of space', 'ink', 0.85)]
  for k, words in ((1, '1'), (2, '2'), (3, '3'), (4, '4')):
    x = x0 + (x1 - x0)*k/4
    shapes += [line((x, base), (x, base + 5), 'ink', width=0.8), text(x, base + 20, words, 'ink', 0.8, anchor='middle')]
  for value, words in ((1.0, '1'), (0.5, '½'), (0.125, '⅛')):
    y = base - (base - top)*value
    shapes += [line((x0 - 5, y), (x0, y), 'ink', width=0.8), text(x0 - 9, y + 4, words, 'ink', 0.8, anchor='end')]
  pts = []
  for k in range(0, 121):
    r = 1 + 3*k/120
    pts.append((x0 + (x1 - x0)*r/4, base - (base - top)*r**-1.5))
  shapes += poly(pts, 'u', 2.0)
  shapes += [line((x0 + (x1 - x0)/4, base), (x0 + (x1 - x0)/4, top), 'faint', dash=True, width=1.0),
             line((x0 + (x1 - x0), base), (x0 + (x1 - x0), base - (base - top)/8), 'faint', dash=True, width=1.0),
             text(x0 + (x1 - x0)*0.42, top + 60, 'at four times the distance', 'ink', 0.8),
             text(x0 + (x1 - x0)*0.42, top + 78, 'it is one eighth', 'ink', 0.8)]
  return W, H, shapes


def _streamPaths(count=24, share=0.02, rmax=2.6):
  """paths of the left body's stream round two equal bodies half a D either side of the middle, in the plane through
  both, as lists of (x, y) in D (studies/three_waves.py), out to rmax from the middle; the right body's stream is
  their mirror image"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import three_waves as tw
  P = np.array([[-0.5, 0.0, 0.0], [0.5, 0.0, 0.0]])
  M = np.array([1.0, 1.0])
  ang = (np.arange(count) + 0.5)*2*math.pi/count
  n = np.stack([np.cos(ang), np.sin(ang), np.zeros(count)], axis=1)
  st = tw.trace(P, M, 0, n, rmax=rmax, share=share, hist=True)
  X = np.array([h[0] for h in st['hist']])
  return [[(-0.5 + tw.R0*math.cos(a), tw.R0*math.sin(a))] + [(X[i, k, 0], X[i, k, 1]) for i in range(len(X))]
          for k, a in enumerate(ang)]


def seamorstreams():
  """two equal bodies, drawn twice. left: the single flow, each body's paths kept only on its own side of the seam.
  right: the two streams, each body's paths carried over the whole of space, so that every place has two, and each
  stream's paths cross behind the other body (its tail). paths from studies/three_waves.py"""
  W, H = 900, 440
  S, halfx, halfy = 150, 1.32, 0.95
  paths = _streamPaths()
  shapes = []

  def panel(cx, title, whole):
    cy = 205
    Pt = lambda x, y: (cx + S*x, cy - S*y)
    out = [rect(cx - S*halfx, cy - S*halfy, 2*S*halfx, 2*S*halfy, colour='faint'),
           text(cx, 28, title, 'ink', 1.0, anchor='middle')]
    for mirror, colour in ((1, 'u'), (-1, 'v')):
      for path in paths:
        run, arrowed = [], False
        for x, y in path:
          x = mirror*x
          keep = abs(x) < halfx and abs(y) < halfy and (whole or mirror*x < 0)
          if keep:
            run.append((x, y))
          else:
            if len(run) > 1:
              out.extend(poly([Pt(*q) for q in run], colour, 1.1))
            run = []
        if len(run) > 1:
          out.extend(poly([Pt(*q) for q in run], colour, 1.1))
        for a, b in zip(path[1:], path):                         #an arrowhead, pointing in towards the stream's body
          if math.hypot(a[0] + 0.5, a[1]) > 0.3 >= math.hypot(b[0] + 0.5, b[1]):
            out.append(arrow(Pt(mirror*a[0], a[1]), Pt(mirror*b[0], b[1]), colour, 1.1))
            break
    if not whole:
      out.append(line(Pt(0, -halfy), Pt(0, halfy), 'ink', dash=True, width=2.0))
    for bx in (-0.5, 0.5):
      out += [ellipse(*Pt(bx, 0), 8, 8, 'sun', 0, 'sun'), ellipse(*Pt(bx, 0), 2, 2, 'ink')]
    return out

  shapes += panel(225, 'One flow, with a seam', False)
  shapes += panel(675, 'Two streams, each filling all of space', True)
  shapes += [line((60, 395), (94, 395), 'u', width=1.4), text(102, 400, "the left body's flow", 'ink', 0.85),
             line((300, 395), (334, 395), 'v', width=1.4), text(342, 400, "the right body's flow", 'ink', 0.85),
             line((560, 395), (594, 395), 'ink', dash=True, width=2.0), text(602, 400, 'the seam', 'ink', 0.85),
             text(W/2, 425, "on the right, each stream's paths cross behind the other body: that line is its tail", 'ink', 0.8, anchor='middle')]
  return W, H, shapes


def tailtube():
  """three bodies (studies/three_waves.py): where the heaviest body's stream is folded behind the middle body. with
  two bodies the fold is the line through them; with the third it is a tube, drawn here by its two edges in the
  bodies' plane (where a path's out-of-plane neighbour comes back to the plane), to scale"""
  import numpy as np
  sys.path.insert(0, ROOT)
  sys.path.insert(0, os.path.join(ROOT, 'studies'))
  import three_waves as tw
  W, H = 800, 430
  S = 205
  Pt = lambda x, y: (175 + S*x, 300 - S*y)
  P, M = tw.TRIANGLE, tw.MASSES
  N = 1201
  ang = np.linspace(-0.6, 0.6, N)
  n = np.stack([np.cos(ang), np.sin(ang), np.zeros(N)], axis=1)
  st = tw.trace(P, M, 0, n, rmax=3.2, share=0.02, hist=True)
  X = np.array([h[0] for h in st['hist']])
  w = np.array([h[2][:, 2, 1] for h in st['hist']])
  edges = {1: [], -1: []}
  for k in range(N):
    a = w[:, k]
    idx = np.nonzero(a[:-1]*a[1:] < 0)[0]
    if len(idx) and ang[k] != 0:
      i0 = idx[0]
      fr = a[i0]/(a[i0] - a[i0 + 1])
      p = X[i0, k] + fr*(X[i0 + 1, k] - X[i0, k])
      if 0.5 < p[0] < 2.62:
        edges[1 if ang[k] > 0 else -1].append((p[0], p[1]))
  shapes = [text(W/2, 28, "The heaviest body's stream, folded behind the middle body", 'ink', 1.0, anchor='middle'),
            line(Pt(0.5, 0), Pt(2.62, 0), 'ink', dash=True, width=1.2)]
  for side in (1, -1):
    pts = sorted(edges[side])
    shapes += poly([Pt(*q) for q in pts], 'v', 2.0)
  for k, (words, dy) in enumerate((('heaviest body', 26), ('middle body', 26), ('lightest body', -16))):
    shapes += [ellipse(*Pt(P[k][0], P[k][1]), 8 - 1.5*k, 8 - 1.5*k, 'sun', 0, 'sun'), ellipse(*Pt(P[k][0], P[k][1]), 2, 2, 'ink'),
               text(Pt(P[k][0], P[k][1])[0], Pt(P[k][0], P[k][1])[1] + dy, words, 'ink', 0.85, anchor='middle')]
  shapes += [text(Pt(2.33, 0.2)[0], Pt(2.33, 0.2)[1], 'inside: four paths', 'ink', 0.85, anchor='middle'),
             text(Pt(1.55, 0.62)[0], Pt(1.55, 0.62)[1], 'outside: two paths', 'ink', 0.85, anchor='middle'),
             text(Pt(1.9, -0.12)[0], Pt(1.9, -0.12)[1], 'outside: two paths', 'ink', 0.85, anchor='middle'),
             line((150, 400), (184, 400), 'v', width=2.0), text(192, 405, "the tube's edges, with three bodies", 'ink', 0.85),
             line((470, 400), (504, 400), 'ink', dash=True, width=1.2), text(512, 405, 'the fold with two bodies: a line', 'ink', 0.85)]
  return W, H, shapes


def unifiedfluid():
  """how each fluid's density changes as a piece of it spreads, on scales of powers of ten. dust keeps its amount, so
  its density falls as the volume grows; dark energy keeps its density; the Chaplygin gas (alpha 1, rho^2 = 1 + 1/V^2,
  its two parts equal at V = 1) is the one when squeezed and the other when spread. marked on it, the halo at the Sun
  (1.4 x 10^5 times the thinnest density, studies/unified_fluid.py part 3) and the universe today"""
  W, H = 780, 450
  x0, x1, base, top = 120, 730, 370, 70
  lo, hi, ylo, yhi = -5.5, 2.0, -0.5, 5.5
  P = lambda x, y: (x0 + (x1 - x0)*(x - lo)/(hi - lo), base - (base - top)*(y - ylo)/(yhi - ylo))
  sup = {'-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵'}
  power = lambda n: '1' if n == 0 else '10' if n == 1 else '10' + ''.join(sup[c] for c in str(n))
  shapes = [text((x0 + x1)/2, 30, 'How the density of each fluid changes as a piece of it spreads', 'ink', 1.0, anchor='middle'),
            line((x0, base), (x1 + 10, base), 'ink', width=0.8), line((x0, base), (x0, top - 12), 'ink', width=0.8),
            text((x0 + x1)/2, base + 42, 'the volume of the piece', 'ink', 0.85, anchor='middle'),
            text(x0 - 12, top - 22, 'its density, over the thinnest the fluid can be', 'ink', 0.85)]
  for n in range(-5, 3):
    x, _ = P(n, 0)
    shapes += [line((x, base), (x, base + 5), 'ink', width=0.8), text(x, base + 21, power(n), 'ink', 0.8, anchor='middle')]
  for n in range(0, 6):
    _, y = P(0, n)
    shapes += [line((x0 - 5, y), (x0, y), 'ink', width=0.8), text(x0 - 9, y + 4, power(n), 'ink', 0.8, anchor='end')]
  shapes += poly([P(lo, -lo), P(-ylo, ylo)], 'faint', 1.6, dash=True)
  shapes += poly([P(lo, 0), P(hi, 0)], 'faint', 1.6, dash=True)
  pts = [P(lo + (hi - lo)*k/300, 0.5*math.log10(1 + 10**(-2*(lo + (hi - lo)*k/300)))) for k in range(301)]
  shapes += poly(pts, 'u', 2.2)
  halo = math.log10(1.41e5)
  today = (-0.5*math.log10(1/0.685 - 1), 0.5*math.log10(1/0.685))
  for (x, y), words, dx, dy in (((-halo, halo), "the Milky Way's halo at the Sun", 14, 4),
                                (today, 'the universe today', 8, 20)):
    px, py = P(x, y)
    shapes += [ellipse(px, py, 4.5, 4.5, 'v', 0, 'v'), text(px + dx, py + dy, words, 'ink', 0.82)]
  a, b = P(-2.6, 2.6), P(0.35, 0)
  shapes += [text(a[0] + 12, a[1] - 14, 'squeezed, it keeps its amount, as dust does', 'ink', 0.82),
             text(b[0] + 20, b[1] - 58, 'spread, it keeps its density,', 'ink', 0.82),
             text(b[0] + 20, b[1] - 42, 'as dark energy does', 'ink', 0.82)]
  ky = H - 22
  shapes += [line((120, ky), (154, ky), 'u', width=2.2), text(162, ky + 5, 'the fluid of this page', 'ink', 0.85),
             line((350, ky), (384, ky), 'faint', dash=True, width=1.6), text(392, ky + 5, 'dust, and dark energy, each alone', 'ink', 0.85)]
  return W, H, shapes


DIAGRAMS = {'seamkinds': seamkinds, 'seamclosed': seamclosed, 'wavering': wavering, 'wavedirections': wavedirections, 'spinswirl': spinswirl, 'seamwhy': seamwhy, 'seamprofile': seamprofile, 'seamlevels': seamlevels, 'seamrule': seamrule, 'seamframes': seamframes, 'seamfold': seamfold, 'ants': ants, 'vectors': vectors, 'steps': steps, 'apple': apple, 'parallel': parallel, 'regions': regions, 'carried': carried, 'passing': passing, 'redshift': redshift, 'bending': bending, 'precession': precession, 'shapiro': shapiro,
            'funnel': funnel, 'falling': falling,
            'spacefall': spacefall, 'twister': twister, 'twobodies': twobodies, 'movingbodies': movingbodies, 'pipeline': pipeline, 'classes': classes, 'midpoint': midpoint, 'onepotential': onepotential, 'squeeze': squeeze, 'selfmoving': selfmoving, 'othersflow': othersflow, 'ownspace': ownspace, 'grazing': grazing, 'desitter': desitter, 'jupiterrays': jupiterrays, 'carrying': carrying, 'peeling': peeling, 'pairs': pairs, 'dumbhole': dumbhole, 'hollowsphere': hollowsphere, 'shelloptions': shelloptions, 'potentialflow': potentialflow, 'threebodies': threebodies, 'watershed': watershed, 'stretched': stretched, 'lunarranging': lunarranging, 'jupiterlight': jupiterlight, 'bounce': bounce, 'reverse': reverse, 'outflow': outflow}
FOLDER = {'seamkinds': PART2, 'seamclosed': PART2, 'wavering': PART5, 'wavedirections': PART5, 'spinswirl': PART4, 'seamwhy': PART2, 'seamprofile': PART2, 'seamlevels': PART2, 'seamrule': PART2, 'seamframes': PART2, 'seamfold': PART2, 'redshift': TESTS, 'bending': TESTS, 'precession': TESTS, 'shapiro': TESTS,
          'funnel': PART1, 'falling': PART1,
          'spacefall': PART1, 'twister': PART1, 'twobodies': PART2, 'movingbodies': PART3, 'pipeline': SIMS, 'classes': SIMS, 'midpoint': SIMS, 'onepotential': PART3, 'squeeze': PART3, 'selfmoving': PART4, 'othersflow': PART4, 'ownspace': PART4, 'grazing': PART3, 'desitter': PART3, 'jupiterrays': PART3, 'carrying': PART3, 'peeling': PART6, 'pairs': PART6, 'dumbhole': PART6, 'hollowsphere': PART2, 'shelloptions': PART2, 'potentialflow': PART2, 'threebodies': PART2, 'watershed': PART2, 'stretched': PART2, 'lunarranging': PART2, 'jupiterlight': PART2, 'bounce': PART1, 'reverse': PART1, 'outflow': PART1}     #the rest go in OUT

DIAGRAMS['groundclock'] = groundclock
FOLDER['groundclock'] = PART1
DIAGRAMS['seamstretch'] = seamstretch
FOLDER['seamstretch'] = PART2

for _name, _make in (('gravitywell', gravitywell), ('gravitycurves', gravitycurves), ('lightclock', lightclock), ('orderscale', orderscale),
                     ('moments', moments), ('flowreading', flowreading), ('convergence', convergence)):
  DIAGRAMS[_name] = _make
  FOLDER[_name] = NOTES

for _name, _make in (('parcelshape', parcelshape), ('parcelvolume', parcelvolume), ('twoflows', twoflows),
                     ('flowfringes', flowfringes), ('meanflow', meanflow), ('tailwave', tailwave),
                     ('onewave', onewave), ('seamorstreams', seamorstreams), ('tailtube', tailtube),
                     ('unifiedfluid', unifiedfluid), ('gathering', gathering)):
  DIAGRAMS[_name] = _make
  FOLDER[_name] = os.path.join(ROOT, 'docs', 'rabbit-holes', 'images')

for _name, (_e, _title) in SEAMFLOWS.items():
  DIAGRAMS[_name] = lambda e=_e, title=_title: seamflow(e, title)
  FOLDER[_name] = PART2

# --- drawing ----------------------------------------------------------------------------------------------------------

def esc(s):
  return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


class Drawing:
  def __init__(self, style, seed):
    self.st = STYLES[style]
    self.sketchy = style == 'sketchy'
    self.rand = random.Random(seed)
    self.defs = []
    self.clips = 0

  def colour(self, name):
    return self.st.get(name, name) if name else 'none'

  def jitter(self, d):
    return self.rand.uniform(-d, d)

  def rough(self, a, b, colour, width, dash, passes=2):
    """a hand-drawn line: one or two strokes, each slightly bent and offset"""
    (x1, y1), (x2, y2) = a, b
    n = math.hypot(x2 - x1, y2 - y1)
    d = min(1.6, 0.4 + n/220)
    out = []
    for k in range(passes):
      ax, ay, bx, by = x1 + self.jitter(d), y1 + self.jitter(d), x2 + self.jitter(d), y2 + self.jitter(d)
      mx, my = (ax + bx)/2 + self.jitter(d*1.6), (ay + by)/2 + self.jitter(d*1.6)
      out.append('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%.2f" '
                 'stroke-linecap="round"%s%s/>' % (ax, ay, mx, my, bx, by, colour, width*(1.0 if k == 0 else 0.7),
                 ' stroke-dasharray="6 5"' if dash else '', '' if k == 0 else ' opacity="0.75"'))
    return ''.join(out)

  def straight(self, a, b, colour, width, dash):
    return ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.2f" stroke-linecap="round"%s/>'
            % (*a, *b, colour, width, ' stroke-dasharray="6 5"' if dash else ''))

  def seg(self, a, b, colour, width, dash=False, passes=2):
    return self.rough(a, b, colour, width, dash, passes) if self.sketchy else self.straight(a, b, colour, width, dash)

  def shape(self, s):
    kind = s[0]
    base = self.st['width']
    if kind == 'line':
      _, a, b, colour, dash, width = s
      return self.seg(a, b, self.colour(colour), base*width, dash, passes=1 if width < 1 else 2)
    if kind == 'arrow':
      _, a, b, colour, width, dash = s
      c = self.colour(colour)
      (x1, y1), (x2, y2) = a, b
      n = math.hypot(x2 - x1, y2 - y1)
      ux, uy = (x2 - x1)/n, (y2 - y1)/n
      head = 7 + 2.2*width
      spread = 0.42
      back = (x2 - ux*head*0.8, y2 - uy*head*0.8)
      left = (x2 - head*(ux*math.cos(spread) - uy*math.sin(spread)), y2 - head*(uy*math.cos(spread) + ux*math.sin(spread)))
      right = (x2 - head*(ux*math.cos(-spread) - uy*math.sin(-spread)), y2 - head*(uy*math.cos(-spread) + ux*math.sin(-spread)))
      body = self.seg(a, back if not self.sketchy else (x2, y2), c, width*base*0.8, dash)
      if self.sketchy:
        return body + self.rough(left, (x2, y2), c, width*base*0.8, False, 1) + self.rough(right, (x2, y2), c, width*base*0.8, False, 1)
      return body + '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>' % (*left, x2, y2, *right, c)
    if kind == 'poly':
      _, pts, colour, width, dash = s
      c = self.colour(colour)
      if self.sketchy and not dash:
        return ''.join(self.rough(a, b, c, base*width, False, 1) for a, b in zip(pts, pts[1:]))
      return ('<polyline points="%s" fill="none" stroke="%s" stroke-width="%.2f" stroke-linecap="round" '
              'stroke-linejoin="round"%s/>' % (' '.join('%.1f,%.1f' % p for p in pts), c, base*width,
                                               ' stroke-dasharray="6 5"' if dash else ''))
    if kind == 'rect':
      _, x, y, w, h, fill, dash, colour, radius = s
      c = self.colour(colour)
      if not self.sketchy:
        return ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%g" fill="%s" stroke="%s" stroke-width="%.2f"%s/>'
                % (x, y, w, h, radius, self.colour(fill) if fill else 'none', c, base,
                   ' stroke-dasharray="6 5"' if dash else ''))
      out = ''
      if fill:
        self.clips += 1
        cid = 'c%d' % self.clips
        self.defs.append('<clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%g"/></clipPath>' % (cid, x, y, w, h, radius))
        hatch = ''.join(self.rough((x + k, y + h + 4), (x + k + h*0.55 + 8, y - 4), self.colour(fill), 1.6, False, 1)
                        for k in range(-int(h*0.6), int(w) + 10, 9))
        out += '<g clip-path="url(#%s)" opacity="0.6">%s</g>' % (cid, hatch)
      corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
      for i in range(4):
        out += self.rough(corners[i], corners[(i + 1) % 4], c, base, dash, 1 if dash else 2)
      return out
    if kind == 'ellipse':
      _, cx, cy, rx, ry, fill, angle, colour = s
      c = self.colour(colour)
      if not self.sketchy:
        return ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" transform="rotate(%.1f %.1f %.1f)"/>'
                % (cx, cy, rx, ry, self.colour(fill), angle, cx, cy))
      pts = []
      start = self.rand.uniform(0, 2*math.pi)
      for k in range(15):
        t = start + k/12*2*math.pi
        r = 1 + self.jitter(0.08)
        pts.append((rx*r*math.cos(t), ry*r*math.sin(t)))
      d = 'M' + ' L'.join('%.1f %.1f' % p for p in pts)
      return ('<g transform="translate(%.1f %.1f) rotate(%.1f)"><path d="%s" fill="%s" fill-opacity="0.85" stroke="%s" '
              'stroke-width="1" stroke-linejoin="round"/></g>' % (cx, cy, angle, d, self.colour(fill), c))
    if kind == 'text':
      _, x, y, words, colour, size, anchor, math_, bold = s
      st = self.st
      font = st['mathfont'] if math_ else st['font']
      if st['caps'] and not math_:
        words = words.upper()
      style = ''
      if math_ and not self.sketchy:
        style += ' font-style="italic"'
      if bold or (math_ and st['caps']):
        style += ' font-weight="600"'
      if st['caps'] and not math_:
        style += ' letter-spacing="0.08em"'
      return ('<text x="%.1f" y="%.1f" fill="%s" font-family="%s" font-size="%.1f" text-anchor="%s"%s>%s</text>'
              % (x, y, self.colour(colour), esc(font), st['size']*size*(0.92 if st['caps'] and not math_ else 1.0),
                 anchor, style, esc(words)))
    raise ValueError(kind)

  def svg(self, W, H, shapes, title):
    st = self.st
    body = ''.join(self.shape(s) for s in shapes)
    back = '<rect width="%d" height="%d" rx="10" fill="%s"%s/>' % (
      W, H, st['bg'], ' stroke="%s"' % st['edge'] if st['edge'] else '')
    if st['grid']:
      back += ''.join('<line x1="%d" y1="0" x2="%d" y2="%d" stroke="%s" stroke-width="%g"/>' % (x, x, H, st['grid'], 1.2 if x % 100 == 0 else 0.6)
                      for x in range(20, W, 20))
      back += ''.join('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%g"/>' % (y, W, y, st['grid'], 1.2 if y % 100 == 0 else 0.6)
                      for y in range(20, H, 20))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img">'
            '<title>%s</title><defs>%s</defs>%s%s</svg>\n' % (W, H, W, H, esc(title), ''.join(self.defs), back, body))


def main():
  only = [a for a in sys.argv[1:] if not a.startswith('--')]      #names of diagrams to draw, or all
  for name, make in DIAGRAMS.items():
    if only and name not in only:
      continue
    W, H, shapes = make()
    folder = FOLDER.get(name, OUT)
    os.makedirs(folder, exist_ok=True)
    for style in (STYLES if '--all' in sys.argv else [CHOSEN]):
      path = os.path.join(folder, '%s.svg' % name if style == CHOSEN else '%s-%s.svg' % (name, style))
      with open(path, 'w') as f:
        f.write(Drawing(style, seed=name).svg(W, H, shapes, name))
      print('wrote', os.path.relpath(path, ROOT))


if __name__ == '__main__':
  main()

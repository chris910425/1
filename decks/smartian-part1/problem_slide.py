"""Pending slide (change list items 7 and 14): page 6, the problem statement. Not in the deck yet.
Preview: python3 decks/smartian-part1/problem_slide.py out.pptx [lens|fan|bugs] [--options]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *


def shp(s, kind, cx, cy, w, h, fill=None, line=4):
    o = box(s, cx - w / 2, cy - h / 2, w, h, fill=fill or 'paper', shadow=0, line=line * .75, shape=kind, name='Icon part')
    if not fill: o.fill.background()
    return o


def replay(s, x, y, z=170):
    c, m = x + z / 2, y + z / 2
    t = shp(s, MSO_SHAPE.ISOSCELES_TRIANGLE, c + z * .035, m, z * .36, z * .31, 'ink'); t.rotation = 90
    return group(s, [arc(s, c, m, z * .46, 318, 268), t], 'Icon replay')


def lens(s, x, y, z=170):
    r = z * .39; c, m = x + r + 3, y + r + 3; u = z / 170
    L = [rule(s, c + r * .72, m + r * .72, x + z - 4, y + z - 4, 4), shp(s, MSO_SHAPE.OVAL, c, m, 2 * r, 2 * r, line=5.3)]
    L += [shp(s, MSO_SHAPE.OVAL, c, m - 27 * u, 30 * u, 30 * u), shp(s, MSO_SHAPE.ISOSCELES_TRIANGLE, c - 25 * u, m + 19 * u, 34 * u, 30 * u), shp(s, MSO_SHAPE.RECTANGLE, c + 25 * u, m + 19 * u, 27 * u, 27 * u)]
    return group(s, L, 'Icon many kinds')


def fan(s, x, y, z=170):
    m = y + z / 2; u = z / 170; L = []
    for i, k in enumerate((MSO_SHAPE.OVAL, MSO_SHAPE.RECTANGLE, MSO_SHAPE.ISOSCELES_TRIANGLE, MSO_SHAPE.DIAMOND)):
        yy = y + (18 + i * 45) * u; L += [rule(s, x + 20 * u, m, x + 118 * u, yy, 3), shp(s, k, x + 138 * u, yy, 32 * u, 32 * u)]
    return group(s, L + [shp(s, MSO_SHAPE.OVAL, x + 18 * u, m, 34 * u, 34 * u, 'ink')], 'Icon one to many')


def bugs(s, x, y, z=170):
    u = z / 170; L = []
    for cx, cy, w, h, k in ((44, 48, 40, 52, MSO_SHAPE.OVAL), (128, 48, 42, 42, MSO_SHAPE.RECTANGLE), (44, 132, 52, 38, MSO_SHAPE.OVAL), (128, 132, 44, 52, MSO_SHAPE.DIAMOND)):
        X, Y = x + cx * u, y + cy * u; w *= u; h *= u
        for d in (-1, 1):
            for e in (-1, 0, 1): L.append(rule(s, X + d * w * .3, Y + e * h * .2, X + d * (w / 2 + 12 * u), Y + e * h * .42, 2.25))
            L.append(rule(s, X + d * w * .1, Y - h * .4, X + d * w * .28, Y - h / 2 - 11 * u, 2.25))
        L.append(shp(s, k, X, Y, w, h, 'paper', 3.6))
    return group(s, L, 'Icon four bugs')


def problem_slide(prs, broad=lens, notes=''):
    s = slide(prs, 'Existing tools fall short in four ways', notes)
    for i, (t, sub, ic) in enumerate((('Replayable', 'Can anyone reproduce the bug?', replay), ('Public', 'Can anyone get the tool and data?', None), ('Broad', 'Can it find many kinds of bugs?', broad))):
        x = i * 427
        if i: rule(s, x, 100, x, 548)
        if ic: ic(s, x + 48, 142, 160)
        else: icon(s, 'globe', x + 48, 142, 160, line=4)
        text(s, x + 42, 362, 380, 76, t, 38, font=TITLE); text(s, x + 42, 440, 382, 48, sub, 17)
    field(s, 0, 548, 1280, 172, 'pink', 'Main problem'); rule(s, 0, 548, 1280, 548)
    text(s, 42, 560, 330, 100, 'Order', 46, font=TITLE); text(s, 469, 560, 770, 100, 'Can it find the right order of transactions?', 25)
    text(s, 42, 682, 400, 26, 'Choi et al. 2021, §I', 11, name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); problem_slide(prs)
    s = slide(prs, 'Options for Broad', '')
    for i, (f, t) in enumerate(((lens, 'A  many kinds in one lens'), (fan, 'B  one tool, many kinds'), (bugs, 'C  four different bugs'))): f(s, i * 427 + 110, 220, 200); text(s, i * 427 + 30, 470, 370, 60, t, 20, align='c')
    finish(prs, sys.argv[1])

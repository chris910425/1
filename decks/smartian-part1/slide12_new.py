"""Pending slide (change list 3, item 3): new page 12. Not in the deck yet.
python3 decks/smartian-part1/slide12_new.py out.pptx [step]   step 0-3 = only what is visible after that many clicks (for pictures)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *

NOTES = '''- Objection: why not just shuffle the order randomly?
- Neither sequence triggers the bug yet
- S_A: one step away, change 0 to 72
- S_B: dead end, h always sees 0
- Coverage is the highlighter: it shows which code ran, not in what order
- Both run the same code, so if S_B is already in the seed pool, S_A is thrown away
- Link to next slide: "Does this really happen? The authors tested it."

Source: §III-A (p.4, left column)'''


def slide12(prs, step=None):
    s = slide(prs, 'Coverage cannot tell these two orders apart', NOTES); H, YA, YB = 110, 232, 470; clicks = []
    for y, nm, seq, lines in ((YA, 'S_A', ('f(33)', 'g(0)', 'h()'), ('h reads what g wrote.', 'Change g(0) to g(72), and the bug appears.')),
                              (YB, 'S_B', ('f(33)', 'h()', 'g(0)'), ('h reads before g writes, so it always sees 0.', 'Changing g’s number doesn’t help.'))):
        text(s, 40, y, 90, H, nm, 40, font=TITLE)
        k = [box(s, 140 + j * 256, y, 194, H, t, 'paper', 32, name=f'Transaction {t}') for j, t in enumerate(seq)]
        arrow(s, k[0], k[1]); arrow(s, k[1], k[2])
        t = text(s, 134, y + H + 14, 740, 70, '', 20, name=f'Explanation {nm}'); fill_text(t.text_frame, [(l, 20, 'ink', BODY, False) for l in lines], 'l')
        clicks.append([t])
    clicks[0].insert(0, swoop(s, 493, YA - 8, 749, YA - 5, rise=84, name='g writes, h reads'))
    b = s.shapes.add_shape(MSO_SHAPE.RIGHT_BRACKET, px(888), px(YA), px(28), px(YB + H - YA)); b._element.remove(b._element.find(qn('p:style'))); b.adjustments[0] = 0
    b.fill.background(); b.line.color.theme_color = COL['ink']; b.line.width = Pt(4); b.name = 'Bracket'
    c = text(s, 944, 444, 300, 70, '', 20, name='Consequence'); fill_text(c.text_frame, [(l, 20, 'ink', BODY, False) for l in ('If S_B came first,', 'S_A is discarded')], 'l')
    clicks.append([b, text(s, 944, 306, 310, 130, 'Same coverage', 36, font=TITLE), c])
    if step is None: animate(s, *clicks)
    else: [o._element.getparent().remove(o._element) for c in clicks[step:] for o in c]
    return s


if __name__ == '__main__':
    prs = new_deck()
    if len(sys.argv) > 2: [slide12(prs, i) for i in range(4)]
    else: slide12(prs)
    finish(prs, sys.argv[1])

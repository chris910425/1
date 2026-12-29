"""Pending slide (change list item 13): not in the deck yet. Replaces pages 5 and 9; goes between the 13 bug classes and Fig 1.
Preview: python3 decks/smartian-part1/order_slide.py out.pptx"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *

NOTES = '''- Link from the bug classes slide: supporting many bug types is not enough; there is a harder problem
- A simple program takes one input; a contract is tested with a sequence of transactions, and it keeps its state between them
- So the order matters
- Row A: 10, deposit 2, withdraw 12, both work, ends at 0
- Row B: withdraw 12 first, fails because there is only 10; then deposit 2, ends at 12
- A good fuzzer has to find the right order. Existing fuzzers struggle, for two reasons:
  1. Finding the right order is mostly guesswork
  2. Even when they hit the right order, they may not recognise it, and throw it away
- Link to Fig 1: "Let me show you with the example from the paper."

Source: Concept: paper §I and §II-A (PDF p.1-2). The balance example is ours.'''


def order_slide(prs):
    s = slide(prs, 'Same transactions, different order, different result', NOTES)
    field(s, 970, 102, 310, 446, 'pink', 'Final balances')
    def value(x, cy, n, w=100, size=40, font=BODY):
        b = s.shapes.add_textbox(px(x), px(cy - 55), px(w), px(110)); b.name = f'Balance {n}'
        fill_text(b.text_frame, [('balance', 16, 'ink' if font == TITLE else 'muted', BODY, False), (n, size, 'ink', font, False)], 'c', 'm', 0); return b
    for cy, steps in ((218, (('deposit 2', '', 'paper'), '12', ('withdraw 12', '✓', 'paper'), '0')),
                      (432, (('withdraw 12', '✗  only 10', 'pink'), '10', ('deposit 2', '', 'paper'), '12'))):
        (t1, s1, c1), mid, (t2, s2, c2), end = steps
        k = [value(36, cy, '10'), box(s, 184, cy - 60, 250, 120, t1, c1, 26, s1 or None, 24, name=f'Transaction {t1}'), value(484, cy, mid),
             box(s, 634, cy - 60, 250, 120, t2, c2, 26, s2 or None, 30, name=f'Transaction {t2}')]
        for b in (k[1], k[3]):
            for p in b.text_frame.paragraphs[1:]:
                for r in p.runs: r.font.color.theme_color = COL['ink']; r.font.bold = True
        for a, b in zip(k, k[1:]): arrow(s, a, b)
        e = value(1000, cy, end, 250, 88, TITLE); e.top, e.height = px(cy - 92), px(184)
        arrow(s, k[3], e)
    rule(s, 0, 548, 1280, 548)
    text(s, 42, 576, 1190, 80, 'The balance is kept in storage. Each transaction reads what the last one left.', 23)
    text(s, 42, 682, 400, 26, 'Our own example', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); order_slide(prs); finish(prs, sys.argv[1])

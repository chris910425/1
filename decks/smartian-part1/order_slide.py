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
    field(s, 960, 102, 320, 446, 'pink', 'Final balances')
    def slot(x, cy, n, w=150, h=128, head=40, size=40, hs=16):
        """Storage slot: green name strip, value below. The balance is what the contract stores."""
        f = box(s, x, cy - h / 2, w, h, name='Slot frame')
        g = group(s, [f, box(s, x, cy - h / 2, w, head, 'balance', 'green', hs, shadow=0, name='Slot name'),
                      box(s, x, cy - h / 2 + head, w, h - head, n, 'paper', size, shadow=0, name='Slot value')], f'Balance {n}')
        g.frame = f; return g
    for cy, a, mid, b, end in ((218, 'deposit 2', '12', 'withdraw 12', '0'), (432, 'withdraw 12', '10', 'deposit 2', '12')):
        k = [slot(48, cy, '10'), slot(500, cy, mid), slot(1000, cy, end, 236, 176, 46, 80, 18)]
        for n, (l, x1, x2) in enumerate(((a, 198, 500), (b, 650, 960))):
            c = (x1 + x2) / 2; fail = cy > 300 and n == 0
            arrow(s, k[n].frame, k[n + 1].frame)
            text(s, c - 145, cy - 74, 290, 48, l, 25, font=TITLE, align='c', name=f'Transaction {l}')
            if l == 'withdraw 12':
                dot(s, c, cy, 46, 'pink' if fail else 'paper', name='Result')
                if fail: [rule(s, c - 9, cy - 9 * d, c + 9, cy + 9 * d, 3.25, name='Cross') for d in (1, -1)]
                else: mark(s, c, cy, 1, 22)
            if fail: text(s, c - 100, cy + 26, 200, 40, 'only 10', 20, align='c', name='Why it fails')
    rule(s, 0, 548, 1280, 548)
    text(s, 42, 576, 1190, 80, 'The balance is kept in storage. Each transaction reads what the last one left.', 23)
    text(s, 42, 682, 400, 26, 'Our own example', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); order_slide(prs); finish(prs, sys.argv[1])

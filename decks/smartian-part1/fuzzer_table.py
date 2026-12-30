"""Pending slide (change list item 15): page 7 with all seven earlier fuzzers from Table II. Not in the deck yet."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *

# Table II, PDF p.3: replayable, public tool, public data (benchmark), bug oracles ticked. None = "?" (tool not public, cannot tell)
ROWS = [('ContractFuzzer', 0, 1, 1, 5), ('ContraMaster', 0, 1, 1, 3), ('Echidna', 1, 1, 1, 1), ('Harvey', None, 0, 0, 7),
        ('ILF', 1, 1, 0, 7), ('Reguard', None, 0, 0, 1), ('sFuzz', 0, 1, 0, 6), ('SMARTIAN', 1, 1, 1, 13)]


def fuzzer_table(prs, notes=''):
    s = slide(prs, 'None of the seven earlier fuzzers does all three', notes)
    cw = [280, 165, 165, 165, 340, 69]; rh = 62; X, Y = 48, 112
    table(s, X, Y, sum(cw), rh, [['', 'Replayable', 'Public tool', 'Public data', 'Bug kinds (of 13)', '']] + [[r[0], '', '', '', '', str(r[4])] for r in ROWS], cw, 20, hi=8, plain=True)
    for i, r in enumerate(ROWS):
        yy = Y + rh * (i + 1.5)
        for j in (1, 2, 3):
            if r[j] is not None: mark(s, X + sum(cw[:j]) + 42, yy, r[j], 24)
            else: text(s, X + sum(cw[:j]) + 12, yy - 25, 60, 50, '?', 22, 'muted', align='c', name='Unknown')
        meter(s, X + sum(cw[:4]) + 14, yy - 9, r[4], cw=18, dot=True)
    text(s, 42, 682, 700, 26, 'Choi et al. 2021, Table II (fuzzers only). ? = tool not public, cannot tell', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); fuzzer_table(prs); finish(prs, sys.argv[1])

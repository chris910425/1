"""Candidate slides (change list item 16): bar chart for page 7, and Table II as a backup page. The user decides whether to add them.
python3 decks/smartian-part1/bar_slide.py out.pptx table2.png   (table2.png = Table II cropped from PDF p.3, not kept in this public repo)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *


def bar_slide(prs, notes=''):
    s = slide(prs, 'Each of the 23 existing tools falls short somewhere', notes)
    X, U = 470, 30
    text(s, X + 23 * U - 200, 112, 206, 32, '23 tools', 16, 'muted', align='r')
    for i, (t, n) in enumerate((('Public tool', 18), ('Public data', 7), ('Replayable', 3), ('Covers all 13 bug kinds', 0))):
        y = 182 + i * 92; last = n == 0
        text(s, 42, y - 34, 420, 68, t, 22, font=TITLE)
        field(s, X, y - 28, 23 * U, 56, 'pink' if last else 'grey', f'Out of 23: {t}')
        if n: field(s, X, y - 28, n * U, 56, 'ink', f'Bar {t}')
        text(s, X + n * U + 8, y - 34, 90, 68, '0,' if last else str(n), 34, font=TITLE)
        if last: text(s, X + 60, y - 28, 400, 60, 'the most is 11', 22)
    rule(s, 0, 530, 1280, 530)
    text(s, 42, 548, 1190, 110, 'Only Manticore and Echidna pass the first three.\nThey cover 9 and 1 of the 13 bug kinds.', 24)
    text(s, 42, 682, 800, 26, 'Counted from Choi et al. 2021, Table II. SMARTIAN not included.', 11, 'muted', name='Source')
    return s


def table2_backup(prs, img):
    s = slide(prs, 'Backup: all 24 tools in Table II', 'Backup for Q&A.\n\nSource: Table II (PDF p.3)')
    p = s.shapes.add_picture(img, px(36), px(122), width=px(1208)); p.name = 'Table II (PDF p.3)'
    text(s, 42, 682, 800, 26, 'Choi et al. 2021, Table II', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); bar_slide(prs); table2_backup(prs, sys.argv[2]); finish(prs, sys.argv[1])

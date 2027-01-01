"""Candidate slides (change list item 16): bar chart for page 7, and Table II as a backup page. The user decides whether to add them.
python3 decks/smartian-part1/bar_slide.py out.pptx table2.png   (table2.png = Table II cropped from PDF p.3, not kept in this public repo)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *


def bar_slide(prs, notes=''):
    s = slide(prs, 'Few existing tools meet each requirement', notes)
    X, U = 540, 30
    text(s, X + 23 * U - 200, 122, 206, 36, '23 tools', 18, 'muted', align='r')
    for i, (t, sub, n) in enumerate((('Replayable', 'gives the exact steps to rerun', 3), ('Public', 'shares its test data', 7), ('Broad', 'covers more than half of the 13 bug kinds', 7))):
        y = 220 + i * 168
        text(s, 42, y - 56, 480, 62, t, 34, font=TITLE); text(s, 42, y + 6, 490, 42, sub, 18, 'muted')
        field(s, X, y - 46, 23 * U, 92, 'grey', f'Out of 23: {t}'); field(s, X, y - 46, n * U, 92, 'ink', f'Bar {t}')
        text(s, X + n * U + 12, y - 52, 120, 104, str(n), 54, font=TITLE)
    text(s, 42, 682, 800, 26, 'Counted from Choi et al. 2021, Table II. SMARTIAN not included.', 11, 'muted', name='Source')
    return s


def table2_backup(prs, img):
    s = slide(prs, 'Backup: all 24 tools in Table II', 'Backup for Q&A.\n\nSource: Table II (PDF p.3)')
    p = s.shapes.add_picture(img, px(36), px(122), width=px(1208)); p.name = 'Table II (PDF p.3)'
    text(s, 42, 682, 800, 26, 'Choi et al. 2021, Table II', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); bar_slide(prs); table2_backup(prs, sys.argv[2]); finish(prs, sys.argv[1])

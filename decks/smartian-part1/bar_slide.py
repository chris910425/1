"""Candidate slides (change list item 16): bar chart for page 7, and Table II as a backup page. The user decides whether to add them.
python3 decks/smartian-part1/bar_slide.py out.pptx table2.png   (table2.png = Table II cropped from PDF p.3, not kept in this public repo)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *


def bar_slide(prs, notes=''):
    """Black = filled (tools that do it), light grey = empty (the rest of the 23)."""
    s = slide(prs, 'Few existing tools meet each requirement', notes)
    X, U = 400, 36; H = 116
    for i, (t, n) in enumerate((('Replayable', 3), ('Public', 7), ('Broad', 7))):
        y = 206 + i * 178
        text(s, 42, y - 50, 350, 100, t, 38, font=TITLE)
        field(s, X, y - H / 2, 23 * U, H, 'grey', f'Out of 23: {t}'); field(s, X, y - H / 2, n * U, H, 'ink', f'Bar {t}')
        c = text(s, X + n * U + 14, y - 62, 420, 124, str(n), 66, font=TITLE, name=f'Count {t}')
        runs(c.text_frame.paragraphs[0], ' out of 23', 26, 'ink', TITLE)
    text(s, 42, 682, 800, 26, 'Counted from Choi et al. 2021, Table II. SMARTIAN not included.', 11, 'muted', name='Source')
    return s


def table2_backup(prs, img):
    s = slide(prs, 'Backup: all 24 tools in Table II', 'Backup for Q&A.\n\nSource: Table II (PDF p.3)')
    p = s.shapes.add_picture(img, px(36), px(122), width=px(1208)); p.name = 'Table II (PDF p.3)'
    text(s, 42, 682, 800, 26, 'Choi et al. 2021, Table II', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); bar_slide(prs); table2_backup(prs, sys.argv[2]); finish(prs, sys.argv[1])

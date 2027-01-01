"""Candidate slides (change list item 16): bar chart for page 7, and Table II as a backup page. The user decides whether to add them.
python3 decks/smartian-part1/bar_slide.py out.pptx table2.png   (table2.png = Table II cropped from PDF p.3, not kept in this public repo)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *


def hollow(tb, w=2.25):
    """Outline-only letters: no fill, black line. Still normal editable text in PowerPoint."""
    for p in tb.text_frame.paragraphs:
        for r in p.runs:
            rp = r._r.get_or_add_rPr()
            for t in ('a:ln', 'a:solidFill', 'a:noFill'):
                for e in rp.findall(qn(t)): rp.remove(e)
            rp.insert(0, parse_xml(f'<a:noFill {NS}/>'))
            rp.insert(0, parse_xml(f'<a:ln {NS} w="{int(w * 12700)}"><a:solidFill><a:srgbClr val="0A0A0A"/></a:solidFill></a:ln>'))
    return tb


def bar_slide(prs, notes=''):
    s = slide(prs, 'Few existing tools meet each requirement', notes)
    X, U = 400, 36; H = 116
    for i, (t, n) in enumerate((('Replayable', 3), ('Public', 7), ('Broad', 7))):
        y = 206 + i * 178
        text(s, 42, y - 50, 350, 100, t, 38, font=TITLE)
        field(s, X, y - H / 2, 23 * U, H, 'grey', f'Out of 23: {t}'); field(s, X, y - H / 2, n * U, H, 'ink', f'Bar {t}')
        text(s, X + n * U + 14, y - 62, 120, 124, str(n), 66, font=TITLE, name=f'Count {t}')
        hollow(text(s, X + 23 * U - 190, y - 62, 176, 124, '23', 66, font=TITLE, align='r', name='Out of 23'))
    text(s, 42, 682, 800, 26, 'Counted from Choi et al. 2021, Table II. SMARTIAN not included.', 11, 'muted', name='Source')
    return s


def table2_backup(prs, img):
    s = slide(prs, 'Backup: all 24 tools in Table II', 'Backup for Q&A.\n\nSource: Table II (PDF p.3)')
    p = s.shapes.add_picture(img, px(36), px(122), width=px(1208)); p.name = 'Table II (PDF p.3)'
    text(s, 42, 682, 800, 26, 'Choi et al. 2021, Table II', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); bar_slide(prs); table2_backup(prs, sys.argv[2]); finish(prs, sys.argv[1])

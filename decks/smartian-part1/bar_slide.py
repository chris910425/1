"""Candidate slides (change list item 16): bar chart for page 7, and Table II as a backup page. The user decides whether to add them.
python3 decks/smartian-part1/bar_slide.py out.pptx table2.png   (table2.png = Table II cropped from PDF p.3, not kept in this public repo)"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parents[2] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *
from pptx.dml.color import RGBColor


def bar_slide(prs, notes='', track=None, total='8F8F8F', effect=None, fill=None):
    """track / total: hex colours of the empty part of the bars and of the 23. Under comparison with the user."""
    s = slide(prs, 'Few existing tools meet each requirement', notes)
    X, U = 400, 36; H = 116
    for i, (t, n) in enumerate((('Replayable', 3), ('Public', 7), ('Broad', 7))):
        y = 206 + i * 178
        text(s, 42, y - 50, 350, 100, t, 38, font=TITLE)
        f = field(s, X, y - H / 2, 23 * U, H, 'grey', f'Out of 23: {t}')
        if track: f.fill.fore_color.rgb = RGBColor.from_string(track)
        b = field(s, X, y - H / 2, n * U, H, 'ink', f'Bar {t}')
        text(s, X + n * U + 14, y - 62, 120, 124, str(n), 66, font=TITLE, name=f'Count {t}').text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor.from_string(fill or '0A0A0A')
        if fill: b.fill.fore_color.rgb = RGBColor.from_string(fill)
        t23 = text(s, X + 23 * U - 190, y - 62, 176, 124, '23', 66, font=TITLE, align='r', name='Out of 23')
        t23.text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor.from_string(total)  # darker than the bar, far lighter than black: 'not filled'
        if effect:  # 'raised' or 'carved': same colour as the bar, readable only by a hard shadow. Real text effects, editable
            tag = {'raised': 'outerShdw', 'carved': 'innerShdw'}[effect]; rp = t23.text_frame.paragraphs[0].runs[0]._r.rPr
            rp.find(qn('a:solidFill')).addnext(parse_xml(f'<a:effectLst {NS}><a:{tag} blurRad="0" dist="{int(Pt(3.4))}" dir="2700000"><a:srgbClr val="6E6E6E"/></a:{tag}></a:effectLst>'))
    text(s, 42, 682, 800, 26, 'Counted from Choi et al. 2021, Table II. SMARTIAN not included.', 11, 'muted', name='Source')
    return s


def table2_backup(prs, img):
    s = slide(prs, 'Backup: all 24 tools in Table II', 'Backup for Q&A.\n\nSource: Table II (PDF p.3)')
    p = s.shapes.add_picture(img, px(36), px(122), width=px(1208)); p.name = 'Table II (PDF p.3)'
    text(s, 42, 682, 800, 26, 'Choi et al. 2021, Table II', 11, 'muted', name='Source')
    return s


if __name__ == '__main__':
    prs = new_deck(); bar_slide(prs); table2_backup(prs, sys.argv[2]); finish(prs, sys.argv[1])

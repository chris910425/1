"""Trial of the 'only transactions are boxes' direction: slides 1 and 5 only. Main deck untouched."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE.parents[1] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *
md = (HERE / 'smartian_part1_outline.md').read_text(); prs = new_deck()
def S(k):
    sec = re.search(rf'^## Slide {k}\b.*?(?=^## Slide |^# )', md, re.S | re.M).group(0); g = lambda p, f=0: re.sub(r'[*`]', '', re.search(p, sec, f).group(1))
    return slide(prs, g(r'\*\*Title:\*\* (.+)'), g(r'\*\*Speaker notes\*\*[^\n]*\n(.*?)\n\n', re.S) + '\n\nSource: ' + g(r'\*\*Source:\*\* (.+)'))
def rule(s, x1, y1, x2, y2): return free_arrow(s, x1, y1, x2, y2, head=False, name='Rule')
def field(s, x, y, w, h, c):
    f = box(s, x, y, w, h, fill=c, shadow=0, name='Colour field'); f.line.fill.background(); return f

# 1: one number owns the page
s = S('1'); s.background.fill.solid(); s.background.fill.fore_color.theme_color = COL['pink']
text(s, 36, 130, 1210, 380, '3.6M', 290, font=TITLE, name='Big number')
rule(s, 0, 540, 1280, 540); rule(s, 640, 540, 640, 720)
for x, a, b in ((48, 'ether stolen', 'worth $70M in 2016'), (688, 'no patch', 'after a contract is deployed')):
    text(s, x, 566, 540, 60, a, 34, font=TITLE); text(s, x, 624, 540, 44, b, 20)
text(s, 48, 682, 500, 26, 'Choi et al. 2021, §I', 11, name='Source')

# 5: the number, then a plain list
s = S('5'); field(s, 0, 102, 470, 618, 'green'); rule(s, 470, 100, 470, 720)
text(s, 0, 200, 470, 400, '13', 250, font=TITLE, align='c', name='Big number')
for i, (t, d) in enumerate((('Reentrancy', 'called again mid-way'), ('Integer bug', 'number wraps around'), ('Mishandled exception', 'failed call ignored'), ('Block state dependency', 'time decides a payment'))):
    y = 118 + i * 84
    text(s, 504, y, 440, 70, t, 24, font=TITLE); text(s, 944, y, 288, 70, d, 18, 'muted', align='r'); rule(s, 510, y + 77, 1232, y + 77)
for i, c in enumerate((('Assertion failure', 'Arbitrary write', 'Control-flow hijack'), ('Ether leak', 'Multiple send', 'Suicidal contract'), ('tx.origin use', 'Freezing ether*', 'Requirement violation*'))):
    b = s.shapes.add_textbox(px(504 + i * 240), px(482), px(256), px(150)); b.name = f'List {i+1}'
    _l = [(t, 17, 'ink', BODY, False) for t in c]
    import rawgrid_pptx as K; K._fill_text(b.text_frame, _l, 'l', 't')
    for p in b.text_frame.paragraphs: p.space_after = Pt(9)
text(s, 504, 682, 600, 26, 'Choi et al. 2021, Table I. * optional', 11, 'muted', name='Source')
finish(prs, sys.argv[1] if len(sys.argv) > 1 else HERE / 'trial-slides-1-and-5.pptx')

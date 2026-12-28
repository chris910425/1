"""Builds smartian-part1.pptx: cover, 11 slides, hidden parts pages.
Idea: only a transaction (f, g, h) is a box with a shadow. Everything else is type, lines, dots or colour fields. Speaker notes come from the outline."""
import pathlib, re, sys
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE.parents[1] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *
HIDE = '--show-parts' not in sys.argv
OUT = HERE / 'smartian-part1.pptx' if HIDE else pathlib.Path(sys.argv[-1])
md = (HERE / 'smartian_part1_outline.md').read_text()
prs = new_deck()

def S(key):
    sec = re.search(rf'^## Slide {key}\b.*?(?=^## Slide |^# )', md, re.S | re.M).group(0)
    title = re.search(r'\*\*Title:\*\* (.+)', sec).group(1)
    n = re.search(r'\*\*Speaker notes\*\*[^\n]*\n(.*?)\n\n', sec, re.S).group(1)
    src = re.search(r'\*\*Source:\*\* (.+)', sec).group(1)
    clean = lambda t: re.sub(r'[*`]', '', t)
    return slide(prs, title, clean(n) + '\n\nSource: ' + clean(src))
def source(s, t, x=48, color='muted'): text(s, x - 6, 682, 400, 26, 'Choi et al. 2021, ' + t, 11, color, name='Source')
big = lambda s, x, y, w, h, t, size, **k: text(s, x, y, w, h, t, size, font=TITLE, **k)

# cover
s = slide(prs, notes='- Who we are, in speaking order: Chang Chun-Wei, Gao JianLin, Liu XinYu\n- The paper: SMARTIAN, Choi et al., ASE 2021'); background(s, 'green')
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
big(s, 36, 120, 1244, 250, 'SMARTIAN', 148, name='Title')
text(s, 42, 372, 1130, 100, 'Enhancing Smart Contract Fuzzing with Static and Dynamic Data-Flow Analyses', 28, name='Subtitle')
rule(s, 0, 560, 1280, 560)
for i, n in enumerate(('Chang Chun-Wei', 'Gao JianLin', 'Liu XinYu')):
    if i: rule(s, i * 427, 560, i * 427, 720)
    big(s, i * 427 + 42, 590, 375, 100, n, 24, name=f'Presenter {i+1}')

# 1: one number owns the page
s = S('1'); background(s, 'pink')
big(s, 36, 130, 1210, 380, '3.6M', 290, name='Big number')
rule(s, 0, 540, 1280, 540); rule(s, 640, 540, 640, 720)
for x, a, b in ((48, 'ether stolen', 'worth $70M in 2016'), (688, 'no patch', 'after a contract is deployed')):
    big(s, x - 6, 566, 540, 60, a, 34); text(s, x - 6, 624, 540, 44, b, 20)
source(s, '§I', color='ink')

# 2a: a real loop
s = S('2a'); cx, cy, R = 466, 412, 218
for a, b in ((201, 244), (296, 349), (11, 60), (120, 159)): arc(s, cx, cy, R, a, b)
big(s, cx - 100, cy - R - 28, 200, 56, 'Mutate', 26, align='c'); big(s, cx + R - 90, cy - 28, 190, 56, 'Execute', 26, align='c'); big(s, cx - 110, cy + R - 28, 220, 56, 'New code?', 26, align='c')
L = [dot(s, cx - R + dx, cy + dy, 40, c, name='Seed') for dx, dy, c in ((-44, 22, 'green'), (0, 22, 'green'), (44, 22, 'green'), (-22, -16, 'green'), (22, -16, 'green'), (0, -54, 'pink'))]
group(s, L, 'Seeds'); big(s, 42, cy - 4, 140, 50, 'Seeds', 26)
text(s, cx - 120, cy - 30, 240, 60, 'one hour', 22, 'muted', align='c')
text(s, 100, cy + 160, 180, 40, 'yes, keep it', 20, align='r')
free_arrow(s, 776, cy, 866, cy); big(s, 872, cy - 28, 110, 56, 'Bug?', 26); free_arrow(s, 986, cy, 1088, cy); text(s, 992, cy - 44, 84, 36, 'yes', 18, align='c'); big(s, 1100, cy - 28, 150, 56, 'Report', 26)
free_arrow(s, 586, cy + R, 740, cy + R); text(s, 616, cy + R - 44, 90, 36, 'no', 18, align='c'); text(s, 752, cy + R - 24, 160, 48, 'discard', 22, 'muted')

# 2b: four runs, each new one gets further
s = S('2b'); g1, g2, end = 480, 830, 1160
for x, t in ((g1, 'over 100?'), (g2, 'even?')): rule(s, x, 190, x, 690, 6, name='Gate'); big(s, x - 130, 126, 260, 56, t, 24, align='c')
big(s, end - 100, 126, 200, 56, 'bug', 24, align='c')
for i, (n, stop, t) in enumerate((('0', g1, 'keep'), ('5', g1, 'nothing new, discard'), ('151', g2, 'keep'), ('152', end, ''))):
    y = 250 + i * 122; last = i == 3
    big(s, 42, y - 44, 180, 88, n, 44, color='muted' if i == 1 else 'ink')
    rule(s, 220, y, stop - (0 if last else 26), y, 4, 'mid' if i == 1 else 'ink', name=f'Run {i+1}')
    if last: dot(s, end, y, 76, 'pink', name='Bug found')
    else: dot(s, stop - 26, y, 20, 'mid' if i == 1 else 'ink', name='Stops here'); text(s, stop + 18, y - 26, 300, 52, t, 20, 'muted' if i == 1 else 'ink')

# 2c: boxes appear for the first time, as transactions
s = S('2c')
cs = [tx_card(s, 48 + i * 278, 160, f, w, w=222, h=280) for i, (f, w) in enumerate((('f(33)', 'deployer'), ('g(72)', 'any user'), ('h()', 'any user')))]
arrow(s, cs[0].frame, cs[1].frame); arrow(s, cs[1].frame, cs[2].frame)
free_arrow(s, 48, 540, 826, 540, both=True, name='Order arrow'); text(s, 187, 556, 500, 44, 'swap, insert, remove', 20, 'muted', align='c')
rule(s, 890, 100, 890, 720); text(s, 924, 130, 310, 44, 'What can change', 20, 'muted')
for y, t in ((206, 'Arguments'), (296, 'Sender')): big(s, 924, y, 320, 70, t, 32)
field(s, 892, 494, 388, 92, 'pink'); big(s, 924, 505, 320, 70, 'Order', 32)

# 3: three open columns
s = S('3')
for i, (t, sub, ic) in enumerate((('Replayable', 'anyone can rerun it', 'evidence'), ('Public', 'tool and data', 'globe'), ('Broad', 'many kinds of bug', 'shield'))):
    x = i * 427
    if i: rule(s, x, 100, x, 720)
    icon(s, ic, x + 48, 170, 170, line=4); big(s, x + 42, 470, 380, 76, t, 38); text(s, x + 42, 548, 370, 48, sub, 22, 'muted')

# 4: rules only
s = S('4')
rows = [['', '', 'Replayable', 'Public tool', 'Public data', 'Bug kinds (of 13)', ''],
        ['Manticore', 'symbolic', 1, 1, 1, 9], ['Mythril', 'symbolic', 2, 1, 0, 11], ['Echidna', 'fuzzer', 1, 1, 1, 1], ['ILF', 'fuzzer', 1, 1, 0, 7], ['sFuzz', 'fuzzer', 0, 1, 0, 6], ['SMARTIAN', 'fuzzer', 1, 1, 1, 13]]
cw = [210, 150, 145, 145, 145, 320, 69]; rh = 78; X, Y = 48, 116
table(s, X, Y, sum(cw), rh, [rows[0]] + [[r[0], r[1], 'partly' if r[2] == 2 else '', '', '', '', str(r[5])] for r in rows[1:]], cw, 20, hi=6, plain=True)
for i, r in enumerate(rows[1:]):
    yy = Y + rh * (i + 1.5)
    for j in (2, 3, 4):
        if r[j] != 2: mark(s, X + sum(cw[:j]) + 42, yy, r[j], 26)
    meter(s, X + sum(cw[:5]) + 14, yy - 9, r[5], cw=18, dot=True)
source(s, 'Table II (6 of 24 tools)')

# 5: the number, then a plain list
s = S('5'); field(s, 0, 102, 470, 618, 'green'); rule(s, 470, 100, 470, 720)
big(s, 0, 200, 470, 400, '13', 250, align='c', name='Big number')
for i, (t, d) in enumerate((('Reentrancy', 'called again midway'), ('Integer bug', 'number wraps around'), ('Mishandled exception', 'failed call ignored'), ('Block state dependency', 'time decides a payment'))):
    y = 118 + i * 84
    big(s, 504, y, 440, 70, t, 24); text(s, 944, y, 288, 70, d, 18, 'muted', align='r'); rule(s, 510, y + 77, 1232, y + 77)
for i, c in enumerate((('Assertion failure', 'Arbitrary write', 'Control-flow hijack'), ('Ether leak', 'Multiple send', 'Suicidal contract'), ('tx.origin use', 'Freezing ether*', 'Requirement violation*'))):
    b = s.shapes.add_textbox(px(504 + i * 240), px(482), px(256), px(150)); b.name = f'List {i+1}'
    fill_text(b.text_frame, [(t, 17, 'ink', BODY, False) for t in c], 'l', 't')
    for p in b.text_frame.paragraphs: p.space_after = Pt(9)
source(s, 'Table I. * optional', 510)

# 6: the balance as a line
s = S('6'); rule(s, 640, 100, 640, 720); yv = lambda v: 610 - v * 21
for k, (t, v, ops) in enumerate((('+2, then −12', (10, 12, 0), ('+2', '−12')), ('−12, then +2', (10, 10, 12), ('−12 fails', '+2')))):
    x0 = k * 640 + 48; big(s, x0 - 6, 126, 540, 60, t, 30); rule(s, x0, 610, x0 + 544, 610, 1, 'muted', name='Zero line')
    xs = [x0, x0 + 170, x0 + 340, x0 + 544]
    path(s, [(xs[0], yv(v[0])), (xs[1], yv(v[0])), (xs[1], yv(v[1])), (xs[2], yv(v[1])), (xs[2], yv(v[2])), (xs[3], yv(v[2]))], 6, 'Balance')
    text(s, x0, yv(v[0]) - 54, 80, 46, '10', 24, bold=True)
    for j, o in enumerate(ops): text(s, xs[j + 1] + 6, 624, 170, 44, o, 20, 'muted')
    text(s, x0, 624, 120, 44, 'start', 20, 'muted')
    dot(s, xs[3], yv(v[2]), 22, 'pink'); big(s, xs[3] - 210, yv(v[2]) - 132, 216, 116, str(v[2]), 66, align='r', name='Result')

# 7: code on black, transactions beside it
code = '''contract C {
  // State variables in the storage.
  address owner = 0;
  uint private stateA = 0;
  uint private stateB = 0;
  uint CONST = 32;

  function C() { // Constructor
    owner = msg.sender;
  }
  function f(uint x) {
    if (msg.sender == owner) { stateA = x; }
  }
  function g(uint y) {
    if (stateA % CONST == 1) {
      stateB = y - 10;
    }
  }
  function h() {
    if (stateB == 62) { bug(); }
  }
}'''.split('\n')
def fig1(s, x, y, w, h, size=16, pad=48):
    b = field(s, x, y, w, h, 'ink', 'Fig 1 code'); fill_text(b.text_frame, [('', size, 'paper', MONO, False)], 'l', 'm', pad); tf = b.text_frame
    for i, l in enumerate(code, 1):
        p = tf.paragraphs[0] if i == 1 else tf.add_paragraph(); p.alignment = PP_ALIGN.LEFT; hot = i in (12, 15, 16, 20)
        runs(p, f'{i:>2}  ' + ' ' * (len(l) - len(l.lstrip())), size, 'mid', MONO)
        if l.strip():
            runs(p, l.strip(), size, 'ink' if hot else 'paper', MONO, hot)
            if hot: p.runs[-1].font.color._xFill.addnext(parse_xml(f'<a:highlight {NS}><a:srgbClr val="F2D4CF"/></a:highlight>'))
    return b
s = S('7'); fig1(s, 0, 101, 800, 619)
k = [box(s, 870, y, 330, 136, t, 'pink' if t == 'h()' else 'paper', 34, sub, 18, name=f'Transaction {t}') for y, t, sub in ((136, 'f(33)', 'sent by the deployer'), (330, 'g(72)', '72 − 10 = 62'), (524, 'h()', 'bug'))]
arrow(s, k[0], k[1], 'bt'); arrow(s, k[1], k[2], 'bt'); source(s, 'Fig. 1', 876)

# 8: two sequences, one score
s = S('8')
for i, (nm, seq) in enumerate((('S_A', ('f(33)', 'g(0)', 'h()')), ('S_B', ('f(33)', 'h()', 'g(0)')))):
    y = 160 + i * 270
    big(s, 40, y, 90, 130, nm, 40)
    k = [box(s, 140 + j * 256, y, 194, 130, t, 'pink' if i == 0 and j else 'paper', 32, name=f'Transaction {t}') for j, t in enumerate(seq)]
    if i == 0: arrow(s, k[1], k[2], name='g writes, h reads')
    text(s, 396, y + 144, 450, 44, 'h reads what g wrote' if i == 0 else 'h reads too early', 20, 'ink' if i == 0 else 'muted', align='c')
b = s.shapes.add_shape(MSO_SHAPE.RIGHT_BRACKET, px(888), px(160), px(28), px(400)); b._element.remove(b._element.find(qn('p:style'))); b.adjustments[0] = 0; b.fill.background(); b.line.color.theme_color = COL['ink']; b.line.width = Pt(4); b.name = 'Bracket'
big(s, 944, 280, 310, 150, 'Same coverage', 36); source(s, '§III-A')

# 9: an hour against a few seconds
s = S('9')
for i, n in enumerate(('Echidna', 'ILF', 'sFuzz', 'SMARTIAN')):
    y = 160 + i * 74; last = i == 3; big(s, 42, y - 28, 210, 56, n, 24)
    if last: dot(s, 287, y, 34, 'pink', name='Found')
    else: rule(s, 270, y, 1000, y, 12, name=f'Time {n}')
    text(s, 320 if last else 1024, y - 28, 420 if last else 220, 56, 'found in seconds' if last else 'not found', 22, 'ink' if last else 'muted', bold=last)
text(s, 880, 406, 126, 34, '60 min', 15, 'muted', align='r')
field(s, 0, 470, 1280, 250, 'green'); rule(s, 0, 470, 1280, 470); rule(s, 640, 470, 640, 720)
for x, t, sub in ((48, 'Generate', 'the right order'), (688, 'Recognise', 'that it matters')): big(s, x - 6, 510, 560, 90, t, 46); text(s, x - 6, 598, 560, 50, sub, 24)
source(s, '§III-A', color='ink')
assert len(prs.slides) == 12

# ---- parts to copy (hidden) --------------------------------------------------
H = lambda t, n: slide(prs, 'Parts: ' + t, n + '\n\nThis page is hidden in the slide show. Copy a part, paste it on your slide, then edit the text.', HIDE)
s = H('boxes and labels', 'Click a box and type. The shadow and the text move with it. To change the colour use Shape Fill; the theme colours are the Raw Grid colours.')
for i, (f, n) in enumerate((('paper', 'White'), ('green', 'Green'), ('pink', 'Pink'), ('grey', 'Grey'), ('ink', 'Black'))): box(s, 48 + i * 243, 136, 212, 100, n, f)
for i, (f, n) in enumerate((('paper', 'Title'), ('green', 'Title'), ('pink', 'Title'))): box(s, 48 + i * 404, 276, 376, 130, n, f, 28, 'one short line', 18)
box(s, 48, 446, 376, 190, '00', 'pink', 72, 'big number', 20)
for i in range(6): box(s, 452 + i * 62, 446, 44, 44, str(i + 1), 'ink', 18, shadow=4, pad=2)
box(s, 452, 520, 170, 44, 'LABEL', 'ink', 15, shadow=4); box(s, 646, 520, 170, 44, 'LABEL', 'paper', 15, shadow=4)
text(s, 446, 590, 380, 50, 'Plain text', 20)
box(s, 856, 446, 376, 190, 'Takeaway in one sentence', 'ink', 26)

s = H('arrows', 'These arrows are connectors. Drag an end onto a box until dots appear and it sticks; after that it follows the box.')
for i, (kw, n) in enumerate((({}, 'one way'), ({'both': True}, 'both ways'), ({'dash': True}, 'dashed'), ({'head': False}, 'line'))):
    y = 165 + i * 72; free_arrow(s, 60, y, 330, y, **kw); text(s, 360, y - 20, 160, 40, n, 18, 'muted')
a = box(s, 640, 136, 200, 90, 'A'); b = box(s, 1032, 136, 200, 90, 'B', 'green'); arrow(s, a, b); text(s, 900, 140, 70, 34, 'yes', 18, align='c')
a = box(s, 640, 276, 200, 90, 'A'); b = box(s, 1032, 346, 200, 90, 'B', 'green'); arrow(s, a, b, elbow=True)
a = box(s, 48, 500, 200, 90, 'A'); b1 = box(s, 400, 446, 200, 80, 'yes', 'pink'); b2 = box(s, 400, 566, 200, 80, 'no', 'grey'); arrow(s, a, b1, elbow=True); arrow(s, a, b2, elbow=True)
a = box(s, 760, 480, 180, 60, 'A', size=18); b = box(s, 760, 590, 180, 60, 'B', 'green', 18); arrow(s, a, b, 'bt')
box(s, 1010, 480, 222, 170, 'Arrow', 'green', 24, shape=MSO_SHAPE.RIGHT_ARROW, name='Block arrow')

s = H('flows', 'Whole diagrams to start from. Delete the boxes you do not need; the arrows stay glued to the ones you move.')
k = [box(s, 48 + i * 317, 136, 233, 100, f'Step {i+1}', 'pink' if i == 1 else 'paper') for i in range(4)]
for p, q in zip(k, k[1:]): arrow(s, p, q)
k = [box(s, x, y, 180, 90, t, f, 20) for x, y, t, f in ((48, 330, 'Start', 'green'), (308, 330, 'Do', 'paper'), (308, 540, 'Check', 'paper'), (48, 540, 'Repeat', 'pink'))]
for p, q, d in ((0, 1, 'rl'), (1, 2, 'bt'), (2, 3, 'lr'), (3, 0, 'tb')): arrow(s, k[p], k[q], d)
for i, f in enumerate(('green', 'pink')): box(s, 640 + i * 306, 330, 286, 66, 'Before' if i == 0 else 'After', 'ink', 20); box(s, 640 + i * 306, 418, 286, 212, 'Text', f, 24)

s = H('lines and colour', 'Open parts, for everything that is not a transaction. Colour fields sit at the back: right-click > Send to Back.')
field(s, 0, 102, 320, 618, 'green'); big(s, 0, 220, 320, 260, '7', 200, align='c', name='Big number'); rule(s, 320, 100, 320, 720)
for a, b in ((190, 260), (280, 350), (10, 80), (100, 170)): arc(s, 480, 250, 100, a, b)
group(s, [dot(s, 660 + (i % 3) * 44 + (22 if i > 2 else 0), 280 - (i // 3) * 38, 40, 'pink' if i == 4 else 'green', name='Seed') for i in range(5)], 'Seeds')
path(s, [(860, 300), (960, 300), (960, 200), (1080, 200), (1080, 260), (1200, 260)], 6); dot(s, 1200, 260, 22, 'pink')
for i, (e, c) in enumerate(((900, 'ink'), (1000, 'mid'), (1150, 'ink'))): rule(s, 380, 420 + i * 46, e, 420 + i * 46, 4, c, name='Run'); dot(s, e, 420 + i * 46, 20, c)
for i, t in enumerate(('One point', 'Another')): big(s, 374, 560 + i * 76, 400, 60, t, 26); text(s, 860, 560 + i * 76, 372, 60, 'short note', 18, 'muted', align='r'); rule(s, 380, 626 + i * 76, 1232, 626 + i * 76)

s = H('SMARTIAN cards', 'Transaction cards f, g, h look the same on every slide. The lower rows hold the Fig 2 steps and the storage slots for the method part.')
for i, (f, w) in enumerate((('f(33)', 'deployer'), ('g(72)', 'any user'), ('h()', 'any user'), ('name( )', 'sender'))): tx_card(s, 48 + i * 236, 130, f, w)
for i, n in enumerate(('S_A', 'S_B', 'S_0')): text(s, 1010, 128 + i * 64, 100, 60, n, 32, font=TITLE)
for i, (t, f) in enumerate((('f( )', 'paper'), ('g( )', 'paper'), ('h( )', 'pink'))): box(s, 1100, 134 + i * 64, 132, 48, t, f, 18)
k = [box(s, 48 + i * 404, 360, 320, 96, t, f, 24, sub, 16) for i, (t, sub, f) in enumerate((('InfoGather', 'static analysis', 'green'), ('SeedPoolInit', 'static analysis', 'green'), ('DataFlowFuzz', 'dynamic analysis', 'pink')))]
arrow(s, k[0], k[1]); arrow(s, k[1], k[2])
g_ = []
for i, (n, v) in enumerate((('owner', 'deployer'), ('stateA', '33'), ('stateB', '62'), ('CONST', '32'))):
    x = 48 + i * 200; fr = box(s, x, 510, 176, 130, name='Slot frame'); h_ = box(s, x, 510, 176, 40, n, 'green', 16, shadow=0); v_ = box(s, x, 550, 176, 90, v, size=22, shadow=0); group(s, [fr, h_, v_], f'Storage slot {n}')
box(s, 880, 510, 160, 130, 'Seed pool', 'green', 20); box(s, 1072, 510, 160, 130, 'Bug', 'pink', 24)

s = H('tables and meters', 'The table is a normal PowerPoint table: add rows with right-click > Insert. If you resize it, resize the black shadow behind it too. The meters are groups of small squares; recolour a square to fill it.')
table(s, 48, 136, 740, 62, [['Name', 'Column', 'Column', 'Column'], ['Row', 'text', 'text', 'text'], ['Row', 'text', 'text', 'text'], ['Row to notice', 'text', 'text', 'text']], [230, 170, 170, 170], 18, hi=3)
for i in range(3): mark(s, 880 + i * 60, 165, 1); mark(s, 1080 + i * 60, 165, 0)
for i, n in enumerate((1, 6, 9, 13)): meter(s, 860, 220 + i * 50, n); text(s, 1150, 211 + i * 50, 80, 40, str(n), 18, font=TITLE)
for i, (p, f) in enumerate(((.8, 'pink'), (.5, 'green'), (.25, 'ink'))):
    y = 450 + i * 74; tr = box(s, 48, y, 740, 44, name='Track'); fl = box(s, 48, y, 740 * p, 44, fill=f, shadow=0, name='Fill'); group(s, [tr, fl], 'Progress bar'); text(s, 810, y, 120, 44, f'{int(p*100)}%', 22, font=TITLE)

s = H('charts', 'Sample numbers only. Right-click the chart > Edit Data, then type the real figures from the paper.')
box(s, 48, 136, 578, 500, name='Chart panel'); chart(s, 'bar', 64, 190, 546, 430, ['A', 'B', 'C'], [('Series 1', (4, 7, 9)), ('Series 2', (3, 5, 6))])
box(s, 654, 136, 578, 500, name='Chart panel'); chart(s, 'line', 670, 190, 546, 430, ['0', '20', '40', '60'], [('Series 1', (0, 5, 8, 9)), ('Series 2', (0, 3, 4, 5))])
for x in (64, 670): box(s, x, 150, 170, 38, 'SAMPLE DATA', 'ink', 13, shadow=4)

s = H('icons', 'Resize with Shift held down. Ungroup an icon to recolour its lines.')
for i, n in enumerate(('block', 'contract', 'contractsign', 'coin', 'wallet', 'key', 'lock', 'shield', 'evidence', 'fingerprint', 'globe', 'exchange', 'growth', 'laptop', 'bank', 'vault', 'gavel', 'justice', 'compliance', 'privacy', 'regulator', 'study', 'sun', 'plane')):
    icon(s, n, 80 + (i % 8) * 148, 150 + (i // 8) * 176, 88)
prs.core_properties.title = 'SMARTIAN: motivation and problem'; prs.core_properties.author = ''
finish(prs, OUT); print(OUT, len(prs.slides))

"""Builds smartian-part1.pptx: 11 slides + hidden parts pages. Speaker notes come from the outline."""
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
def source(s, t): text(s, 48, 676, 900, 28, 'Choi et al. 2021, ' + t, 11, 'muted', name='Source')

# 1
s = S('1')
box(s, 48, 150, 700, 220, '3.6M ether', 'pink', 66, 'stolen in 2016', 20)
box(s, 780, 150, 446, 220, '$70M', 'paper', 54, 'value at the time', 20)
a, b, c = [box(s, x, 450, 320, 130, t, f, 28, sub, 18) for x, t, f, sub in ((48, 'Write', 'green', 'code can change'), (477, 'Deploy', 'ink', 'code is locked'), (906, 'Attack', 'paper', 'too late to patch'))]
arrow(s, a, b); arrow(s, b, c); source(s, '§I')

# 2a
s = S('2a')
P = box(s, 48, 180, 230, 110, 'Seed pool', 'green'); M = box(s, 368, 180, 230, 110, 'Mutate'); E = box(s, 688, 180, 230, 110, 'Execute')
O = box(s, 1008, 180, 224, 110, 'Bug?'); Rp = box(s, 1008, 440, 224, 110, 'Report', 'green')
K = box(s, 48, 440, 230, 110, 'Keep it', 'pink'); N = box(s, 688, 440, 230, 110, 'New code?'); D = box(s, 713, 610, 180, 62, 'Discard', 'grey', 18)
for x in ((P, M, 'rl'), (M, E, 'rl'), (E, O, 'rl'), (E, N, 'bt'), (N, K, 'lr'), (K, P, 'tb'), (O, Rp, 'bt'), (N, D, 'bt')): arrow(s, *x)
text(s, 440, 454, 90, 34, 'yes', 18, align='c'); text(s, 1134, 340, 70, 34, 'yes', 18); text(s, 818, 566, 60, 32, 'no', 18)

# 2b
s = S('2b')
q1 = box(s, 48, 140, 260, 96, 'x over 100?'); q2 = box(s, 510, 140, 260, 96, 'x even?'); bg = box(s, 972, 140, 260, 96, 'Bug', 'pink')
n1 = box(s, 98, 306, 160, 60, 'stop', 'grey', 18); n2 = box(s, 560, 306, 160, 60, 'stop', 'grey', 18)
for x in ((q1, q2, 'rl'), (q2, bg, 'rl'), (q1, n1, 'bt'), (q2, n2, 'bt')): arrow(s, *x)
for x in (375, 837): text(s, x, 146, 70, 34, 'yes', 18, align='c')
for x in (190, 652): text(s, x, 254, 60, 32, 'no', 18)
for i, (v, d, f) in enumerate((('0', 'keep', 'green'), ('5', 'discard', 'grey'), ('151', 'keep', 'green'), ('152', 'bug found', 'pink'))):
    x = 48 + i * 303
    box(s, x, 456, 275, 160, v, f, 46, d, 20, name=f'Run {i+1}: check({v})')
    box(s, x, 430, 44, 44, str(i + 1), 'ink', 18, shadow=4, name=f'Run number {i+1}', pad=2)

# 2c
s = S('2c')
cs = [tx_card(s, 48 + i * 290, 180, f, w, w=220, h=240) for i, (f, w) in enumerate((('f(33)', 'deployer'), ('g(72)', 'any user'), ('h()', 'any user')))]
arrow(s, cs[0].frame, cs[1].frame); arrow(s, cs[1].frame, cs[2].frame)
text(s, 930, 128, 300, 40, 'What can change', 18, 'muted')
for y, t in ((180, 'Arguments'), (266, 'Sender')): box(s, 930, y, 302, 66, t, size=20)
box(s, 930, 500, 302, 66, 'Order', 'pink', 20)
free_arrow(s, 48, 533, 848, 533, both=True, name='Order arrow'); text(s, 248, 548, 400, 40, 'swap, insert, remove', 18, 'muted', align='c')

# 3
s = S('3')
for i, (t, sub, ic) in enumerate((('Replayable', 'anyone can rerun it', 'evidence'), ('Public', 'tool and data', 'globe'), ('Broad', 'many kinds of bug', 'shield'))):
    x = 48 + i * 404
    box(s, x, 170, 376, 400, name=f'Card: {t}'); icon(s, ic, x + 128, 220, 120)
    text(s, x + 10, 380, 356, 60, t, 32, font=TITLE, align='c'); text(s, x + 10, 446, 356, 44, sub, 20, 'muted', align='c')

# 4
s = S('4')
rows = [['Tool', 'Kind', 'Replayable', 'Public tool', 'Public data', 'Bug kinds (of 13)', ''],
        ['Manticore', 'symbolic', 1, 1, 1, 9], ['Mythril', 'symbolic', 2, 1, 0, 11], ['Echidna', 'fuzzer', 1, 1, 1, 1], ['ILF', 'fuzzer', 1, 1, 0, 7], ['sFuzz', 'fuzzer', 0, 1, 0, 6], ['SMARTIAN', 'fuzzer', 1, 1, 1, 13]]
cw = [200, 150, 145, 145, 145, 315, 78]; rh = 74; X, Y = 48, 132
table(s, X, Y, sum(cw), rh, [rows[0]] + [[r[0], r[1], '', '', '', '', str(r[5])] if r[2] != 2 else [r[0], r[1], 'partly', '', '', '', str(r[5])] for r in rows[1:]], cw, 18, hi=6)
for i, r in enumerate(rows[1:]):
    cy = Y + rh * (i + 1.5)
    for j in (2, 3, 4):
        if r[j] != 2: mark(s, X + sum(cw[:j]) + 42, cy, r[j])
    meter(s, X + sum(cw[:5]) + 14, cy - 11, r[5])
source(s, 'Table II (6 of 24 tools)')

# 5
s = S('5')
for i, (t, sub) in enumerate((('Reentrancy', 'called again mid-way'), ('Integer bug', 'number wraps around'), ('Mishandled exception', 'failed call ignored'), ('Block state dependency', 'time decides a payment'))):
    box(s, 48 + (i % 2) * 606, 136 + (i // 2) * 142, 578, 116, t, 'pink', 26, sub, 18)
for i, t in enumerate(('Assertion failure', 'Arbitrary write', 'Control-flow hijack', 'Ether leak', 'Multiple send', 'Suicidal contract', 'tx.origin use', 'Freezing ether*', 'Requirement violation*')):
    box(s, 48 + (i % 3) * 404, 440 + (i // 3) * 72, 376, 52, t, size=17, font=BODY)
source(s, 'Table I. * optional')

# 6
s = S('6')
for i, (a, sa, b_, sb, e) in enumerate((('+2', 'now 12', '−12', 'now 0', '0'), ('−12', 'fails', '+2', 'now 12', '12'))):
    y = 190 + i * 250
    k = [box(s, 48, y, 200, 150, '10', 'green', 44, 'balance', 18), box(s, 338, y, 250, 150, a, size=40, sub=sa, subsize=20), box(s, 678, y, 250, 150, b_, size=40, sub=sb, subsize=20), box(s, 1018, y, 214, 150, e, 'pink', 54)]
    for p, q in zip(k, k[1:]): arrow(s, p, q)

# 7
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
def fig1(s, x, y, w=700, h=540, size=14):
    b = box(s, x, y, w, h, name='Fig 1 code'); tf = b.text_frame; tf.margin_left = px(16)
    for i, l in enumerate(code, 1):
        p = tf.paragraphs[0] if i == 1 else tf.add_paragraph(); p.alignment = PP_ALIGN.LEFT
        runs(p, f'{i:>2}  ', size, 'muted', MONO)
        ind = len(l) - len(l.lstrip())
        if ind: runs(p, ' ' * ind, size, 'ink', MONO)
        if l.strip():
            r = p.add_run(); r.text = l.strip(); r.font.size = Pt(size); r.font.name = MONO; r.font.color.theme_color = COL['ink']
            if i in (12, 15, 16, 20):
                r.font.bold = True; r.font.color._xFill.addnext(parse_xml(f'<a:highlight {NS}><a:srgbClr val="F2D4CF"/></a:highlight>'))
    return b
s = S('7'); fig1(s, 48, 124)
k = [box(s, 850, y, 340, 130, t, f, 32, sub, 18) for y, t, f, sub in ((130, 'f(33)', 'paper', 'sent by the deployer'), (325, 'g(72)', 'paper', '72 − 10 = 62'), (520, 'h()', 'pink', 'bug'))]
arrow(s, k[0], k[1], 'bt'); arrow(s, k[1], k[2], 'bt'); source(s, 'Fig. 1')

# 8
s = S('8')
for i, (nm, seq) in enumerate((('S_A', ('f(33)', 'g(0)', 'h()')), ('S_B', ('f(33)', 'h()', 'g(0)')))):
    y = 150 + i * 270
    text(s, 40, y, 90, 130, nm, 40, font=TITLE)
    k = [box(s, 140 + j * 262, y, 200, 130, t, 'pink' if i == 0 and j else 'paper', 30) for j, t in enumerate(seq)]
    if i == 0: arrow(s, k[1], k[2], name='g writes, h reads')
    text(s, 402, y + 144, 462, 40, 'h reads what g wrote' if i == 0 else 'h reads too early', 20, 'ink' if i == 0 else 'muted', align='c')
    box(s, 972, y, 260, 130, 'Coverage', 'green', 24, 'same branches', 18)
text(s, 1052, 300, 100, 100, '=', 54, font=TITLE, align='c'); source(s, '§III-A')

# 9
s = S('9')
for i, n in enumerate(('Echidna', 'ILF', 'sFuzz', 'SMARTIAN')):
    y = 136 + i * 78; text(s, 48, y, 200, 52, n, 22, font=TITLE); last = i == 3
    box(s, 260, y, 14 if last else 720, 52, fill='pink' if last else 'grey', name=f'Time bar {n}', pad=0)
    text(s, 300 if last else 1010, y, 222, 52, 'found in seconds' if last else 'not found', 20, 'ink' if last else 'muted', bold=last)
text(s, 255, 440, 60, 30, '0', 14, 'muted'); text(s, 880, 440, 104, 30, '60 min', 14, 'muted', align='r')
for i, (t, sub) in enumerate((('Generate', 'the right order'), ('Recognise', 'that it matters'))):
    box(s, 48 + i * 606, 510, 578, 130, t, 'paper', 30, sub, 20)
source(s, '§III-A')
assert len(prs.slides) == 11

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

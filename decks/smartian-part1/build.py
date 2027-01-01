"""Builds smartian-part1.pptx: cover, 12 slides, hidden parts pages.
Only real things are boxes with a shadow: transactions (plain), stored values (green strip), the code. Everything else is type, lines, dots or colour fields.
Titles and speaker notes come from the outline; slide numbers there = page numbers here.
--show-parts      parts pages not hidden (for the preview)
--table2 PNG      Table II cropped from PDF p.3, for page 7. The crop is not kept in this public repo.
--out PPTX        save somewhere else"""
import argparse, pathlib, re, sys
HERE = pathlib.Path(__file__).parent; sys.path.insert(0, str(HERE.parents[1] / 'templates/rawgrid/kit'))
from rawgrid_pptx import *
ap = argparse.ArgumentParser(); ap.add_argument('--show-parts', action='store_true'); ap.add_argument('--table2'); ap.add_argument('--out', default=str(HERE / 'smartian-part1.pptx')); args = ap.parse_args()
HIDE, OUT = not args.show_parts, args.out
md = (HERE / 'smartian_part1_outline.md').read_text()
prs = new_deck()

def S(key, title=True):
    sec = re.search(rf'^## Slide {key}\b.*?(?=^## Slide |^# )', md, re.S | re.M).group(0)
    head = re.search(r'\*\*Title:\*\* (.+)', sec).group(1)
    n = re.search(r'\*\*Speaker notes\*\*[^\n]*\n(.*?)\n\n', sec, re.S).group(1)
    src = re.search(r'\*\*Source:\*\* (.+)', sec).group(1)
    clean = lambda t: re.sub(r'[*`]', '', t)
    return slide(prs, head if title else None, clean(n) + '\n\nSource: ' + clean(src))
def source(s, t, x=48, color='muted'): text(s, x - 6, 682, 700, 26, t, 11, color, name='Source')
big = lambda s, x, y, w, h, t, size, **k: text(s, x, y, w, h, t, size, font=TITLE, **k)

# 1: cover
s = slide(prs, notes='- Who we are, in speaking order: Chang Chun-Wei, Gao JianLin, Liu XinYu\n- The paper: SMARTIAN, Choi et al., ASE 2021'); background(s, 'green')
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
big(s, 36, 136, 1244, 250, 'SMARTIAN', 148, name='Title')
text(s, 42, 372, 1220, 50, 'Enhancing Smart Contract Fuzzing with Static and Dynamic Data-Flow Analyses', 21, name='Subtitle')
rule(s, 0, 560, 1280, 560)
for i, n in enumerate(('Chang Chun-Wei', 'Gao JianLin', 'Liu XinYu')):
    if i: rule(s, i * 427, 560, i * 427, 720)
    big(s, i * 427 + 42, 590, 375, 100, n, 24, name=f'Presenter {i+1}')

# 2: two numbers of equal weight
s = S(2); background(s, 'pink'); rule(s, 640, 100, 640, 720); rule(s, 0, 540, 1280, 540)
for x, n, l, a, b in ((0, '3.6M', 'ether stolen', 'reentrancy', 'called again midway'), (640, '$70M', 'value in 2016', 'no patch', 'after a contract is deployed')):
    big(s, x + 10, 170, 620, 230, n, 126, align='c', name=f'Big number {n}'); text(s, x + 10, 402, 620, 50, l, 24, align='c')
    big(s, x + 42, 566, 540, 60, a, 34); text(s, x + 42, 624, 540, 44, b, 20)
source(s, 'Choi et al. 2021, §I', color='ink')

# 3: two steps down, and a field of generated inputs of which one finds the bug (the same dots are the seeds on page 5)
s = S(3, False); field(s, 0, 372, 350, 348, 'green', 'Step 1'); field(s, 349, 520, 931, 200, 'green', 'Step 2'); path(s, [(-4, 372), (350, 372), (350, 520), (1284, 520)], 4, 'Stairs')
group(s, [dot(s, 836 + c * 56, 120 + r * 56, 36, 'pink' if (r, c) == (2, 5) else 'green' if (r * 5 + c * 3) % 7 in (0, 3) else 'paper', name='Bug found' if (r, c) == (2, 5) else 'Input') for r in range(4) for c in range(7)], 'Generated inputs')
big(s, 42, 232, 780, 130, 'What is fuzzing', 64, name='Line 1'); big(s, 380, 380, 890, 130, 'and why it matters', 64, name='Line 2')

# 4: definition
s = S(4, False)
quote(s, 88, 84, 1104, 500, [('Fuzzing refers to a process of ', 'muted'), ('repeatedly running a program with generated inputs', 'ink'), (' …', 'muted')],
      'Manès et al., “The Art, Science, and Engineering of Fuzzing: A Survey”, IEEE TSE 2019', 42)

# 5: a real loop
s = S(5); cx, cy, R = 466, 412, 218
for a, b in ((201, 244), (296, 349), (11, 60), (120, 159)): arc(s, cx, cy, R, a, b)
big(s, cx - 100, cy - R - 28, 200, 56, 'Mutate', 26, align='c'); big(s, cx + R - 90, cy - 28, 190, 56, 'Execute', 26, align='c'); big(s, cx - 110, cy + R - 28, 220, 56, 'New code?', 26, align='c')
L = [dot(s, cx - R + dx, cy + dy, 40, c, name='Seed') for dx, dy, c in ((-44, 22, 'green'), (0, 22, 'green'), (44, 22, 'green'), (-22, -16, 'green'), (22, -16, 'green'), (0, -54, 'pink'))]
group(s, L, 'Seeds'); big(s, 42, cy - 4, 140, 50, 'Seeds', 26)
text(s, cx - 150, cy - 30, 300, 60, 'repeat for one hour', 19, 'muted', align='c')
text(s, 100, cy + 160, 180, 40, 'yes, keep it', 20, align='r')
free_arrow(s, 776, cy, 866, cy); big(s, 872, cy - 28, 110, 56, 'Bug?', 26); free_arrow(s, 986, cy, 1088, cy); text(s, 992, cy - 44, 84, 36, 'yes', 18, align='c'); big(s, 1100, cy - 28, 150, 56, 'Report', 26)
free_arrow(s, 586, cy + R, 740, cy + R); text(s, 616, cy + R - 44, 90, 36, 'no', 18, align='c'); text(s, 752, cy + R - 24, 160, 48, 'discard', 22, 'muted')
small = lambda x, y, w, t, **k: text(s, x, y, w, 34, t, 17, 'muted', **k)
small(646, 236, 130, 'test case'); small(872, cy + 24, 130, 'bug oracle'); small(cx - 90, cy + R + 22, 180, 'coverage', align='c'); small(100, cy - 74, 120, 'picked', align='r')

# 6: three open columns
s = S(6)
for i, (t, sub, ic) in enumerate((('Replayable', 'Can anyone reproduce the bug?', icon_replay), ('Public', 'Can anyone get the tool and data?', None), ('Broad', 'Can it find many kinds of bugs?', icon_lens))):
    x = i * 427
    if i: rule(s, x, 100, x, 720)
    if ic: ic(s, x + 48, 180, 170)
    else: icon(s, 'globe', x + 48, 180, 170, line=4)
    big(s, x + 42, 450, 380, 76, t, 38); text(s, x + 42, 530, 382, 48, sub, 16)
source(s, 'Choi et al. 2021, §I')

# 7: the paper's own table
s = S(7); source(s, 'Choi et al. 2021, Table II')
if args.table2: s.shapes.add_picture(args.table2, px(36), px(122), width=px(1208)).name = 'Table II (PDF p.3)'
else: text(s, 42, 340, 1196, 60, 'Table II goes here (PDF p.3). Not kept in this public copy.', 24, 'muted', align='c')

# 8: black = filled (tools that do it), light grey = empty (the rest of the 23)
s = S(8)
X, U = 400, 36; H = 116
for i, (t, n) in enumerate((('Replayable', 3), ('Public', 7), ('Broad', 7))):
    y = 206 + i * 178
    text(s, 42, y - 50, 350, 100, t, 38, font=TITLE)
    field(s, X, y - H / 2, 23 * U, H, 'grey', f'Out of 23: {t}'); field(s, X, y - H / 2, n * U, H, 'ink', f'Bar {t}')
    c = text(s, X + n * U + 14, y - 62, 420, 124, str(n), 66, font=TITLE, name=f'Count {t}')
    runs(c.text_frame.paragraphs[0], ' out of 23', 26, 'ink', TITLE)
source(s, 'Counted from Choi et al. 2021, Table II. SMARTIAN not included.')

# 9: the number, then all 13 alike
s = S(9); field(s, 0, 102, 470, 618, 'green'); rule(s, 470, 100, 470, 720); big(s, 0, 240, 470, 300, '13', 220, align='c', name='Big number')
KINDS = (('AF', 'Assertion failure'), ('AW', 'Arbitrary write'), ('BD', 'Block state dependency'), ('CH', 'Control-flow hijack'), ('EL', 'Ether leak'), ('FE', 'Freezing ether*'), ('IB', 'Integer bug'),
         ('ME', 'Mishandled exception'), ('MS', 'Multiple send'), ('RE', 'Reentrancy'), ('RV', 'Requirement violation*'), ('SC', 'Suicidal contract'), ('TO', 'Transaction origin use'))
for i, (a, n) in enumerate(KINDS):
    x, y = 512 + (i // 7) * 372, 122 + (i % 7) * 78
    big(s, x - 6, y, 64, 70, a, 20); text(s, x + 54, y, 306, 70, n, 17)
    if i not in (6, 12): rule(s, x, y + 74, x + 346, y + 74, 1)
source(s, 'Choi et al. 2021, Table I.  * optional', 512)

# 10: balances are stored values, deposits and withdrawals happen between them
s = S(10)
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
source(s, 'Our own example')

# 11: the paper's code, transactions beside it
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
s = S(11); b = box(s, 48, 124, 700, 540, name='Fig 1 code'); tf = b.text_frame; tf.margin_left = px(16)
for i, l in enumerate(code, 1):
    p = tf.paragraphs[0] if i == 1 else tf.add_paragraph(); p.alignment = PP_ALIGN.LEFT; hot = i in (12, 15, 16, 20)
    runs(p, f'{i:>2}  ' + ' ' * (len(l) - len(l.lstrip())), 14, 'muted', MONO)
    if l.strip():
        runs(p, l.strip(), 14, 'ink', MONO, hot)
        if hot: p.runs[-1].font.color._xFill.addnext(parse_xml(f'<a:highlight {NS}><a:srgbClr val="F2D4CF"/></a:highlight>'))
k = [box(s, 850, y, 340, 130, t, f, 32, sub, 18, name=f'Transaction {t}') for y, t, f, sub in ((130, 'f(33)', 'paper', 'sent by the deployer'), (325, 'g(72)', 'paper', '72 − 10 = 62'), (520, 'h()', 'pink', 'bug'))]
arrow(s, k[0], k[1], 'bt'); arrow(s, k[1], k[2], 'bt'); source(s, 'Choi et al. 2021, Fig. 1')

# 12: two sequences, one score
s = S(12)
for i, (nm, seq) in enumerate((('S_A', ('f(33)', 'g(0)', 'h()')), ('S_B', ('f(33)', 'h()', 'g(0)')))):
    y = 160 + i * 270
    big(s, 40, y, 90, 130, nm, 40)
    k = [box(s, 140 + j * 256, y, 194, 130, t, 'pink' if i == 0 and j else 'paper', 32, name=f'Transaction {t}') for j, t in enumerate(seq)]
    if i == 0: arrow(s, k[1], k[2], name='g writes, h reads')
    text(s, 396, y + 144, 450, 44, 'h reads what g wrote' if i == 0 else 'h reads too early', 20, 'ink' if i == 0 else 'muted', align='c')
b = s.shapes.add_shape(MSO_SHAPE.RIGHT_BRACKET, px(888), px(160), px(28), px(400)); b._element.remove(b._element.find(qn('p:style'))); b.adjustments[0] = 0; b.fill.background(); b.line.color.theme_color = COL['ink']; b.line.width = Pt(4); b.name = 'Bracket'
big(s, 944, 280, 310, 150, 'Same coverage', 36); source(s, 'Choi et al. 2021, §III-A')

# 13: an hour against a few seconds
s = S(13)
for i, n in enumerate(('Echidna', 'ILF', 'sFuzz', 'SMARTIAN')):
    y = 160 + i * 74; last = i == 3; big(s, 42, y - 28, 210, 56, n, 24)
    if last: dot(s, 287, y, 34, 'pink', name='Found')
    else: rule(s, 270, y, 1000, y, 12, name=f'Time {n}')
    text(s, 320 if last else 1024, y - 28, 420 if last else 220, 56, 'found in seconds' if last else 'not found', 22, 'ink' if last else 'muted', bold=last)
text(s, 880, 406, 126, 34, '60 min', 15, 'muted', align='r')
field(s, 0, 470, 1280, 250, 'green'); rule(s, 0, 470, 1280, 470); rule(s, 640, 470, 640, 720)
for x, t, sub in ((48, 'Generate', 'the right order'), (688, 'Recognise', 'that it matters')): big(s, x - 6, 510, 560, 90, t, 46); text(s, x - 6, 598, 560, 50, sub, 24)
source(s, 'Choi et al. 2021, §III-A', color='ink')
assert len(prs.slides) == 13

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

s = H('big words and quotes', 'In a quote, keep the key words black and turn the rest grey. The quote marks and the two corner lines are separate parts: move them to fit the length of the text.')
quote(s, 48, 126, 760, 440, [('Lead-in in grey, ', 'muted'), ('the key words in black', 'ink')], 'Author, “Title”, venue, year', 32)
quote_marks(s, 880, 136, 30); quote_marks(s, 1060, 136, 30, True, 'green'); big(s, 874, 300, 360, 70, 'First line', 32); big(s, 950, 360, 290, 70, 'second step', 32)
path(s, [(880, 480), (990, 480), (990, 540), (1100, 540), (1100, 600), (1232, 600)], 4, 'Stairs')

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
    icon(s, n, 80 + (i % 8) * 148, 130 + (i // 8) * 142, 88)
icon_replay(s, 80, 556, 88); icon_lens(s, 228, 556, 88)

prs.core_properties.title = 'SMARTIAN: motivation and problem'; prs.core_properties.author = ''
finish(prs, OUT); print(OUT, len(prs.slides))

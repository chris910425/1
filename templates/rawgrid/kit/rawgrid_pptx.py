"""Raw Grid as native, team-editable PowerPoint objects (python-pptx).

Use this when other people will edit the deck. Every box is ONE shape: its hard shadow and its
text belong to it, so it can be dragged, resized and recoloured without falling apart. Arrows are
real connectors glued to the boxes. Units are px on a 1280x720 page.
Rule (user, 2026-12-28): every box has the hard shadow. Only cells inside a framed
group (card rows, table cells, meter squares) go without, because their frame carries it.
"""
import math, copy, pathlib, re
from lxml import etree
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Emu, Pt

A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
NS = f'xmlns:a="{A}"'
COL = {'ink': TC.TEXT_1, 'paper': TC.BACKGROUND_1, 'pink': TC.ACCENT_1, 'green': TC.ACCENT_2,
       'grey': TC.BACKGROUND_2, 'mid': TC.ACCENT_3, 'muted': TC.ACCENT_4}
HEX = ['0A0A0A', 'FFFFFF', '333333', 'F5F5F5', 'F2D4CF', 'E5EDD6', 'BDBDBD', '6B6B6B', 'E2B8B0', 'C9D6B4', '0A0A0A', '6B6B6B']
TITLE, BODY, MONO = 'Segoe UI Black', 'Segoe UI', 'Consolas'
KIT = pathlib.Path(__file__).resolve().parent.parent / 'rawgrid-kit.pptx'
px = lambda v: Emu(int(round(v * 9525)))
SHADOW = lambda d: (f'<a:effectLst {NS}><a:outerShdw blurRad="0" dist="{int(d*1.4142*9525)}" dir="2700000" algn="tl" '
                    f'rotWithShape="0"><a:schemeClr val="tx1"/></a:outerShdw></a:effectLst>')


# ---- file, theme, layouts ---------------------------------------------------
def new_deck():
    prs = Presentation(); prs.slide_width, prs.slide_height = px(1280), px(720)
    m = prs.slide_master
    for rel in m.part.rels.values():
        if rel.reltype.endswith('/theme'): _theme(rel.target_part)
    keep = {'Title Only': 'Raw Grid: title + empty page', 'Blank': 'Raw Grid: blank'}
    for lay in list(prs.slide_layouts):
        if lay.name not in keep: prs.slide_layouts.remove(lay)
        else: lay._element.cSld.set('name', keep[lay.name])
    for part in (m, *prs.slide_layouts):
        for ph in list(part.placeholders):
            t = ph.placeholder_format.type
            if 'TITLE' in str(t): _place(ph, 48, 24, 1100, 64)
            elif 'SLIDE_NUMBER' in str(t):
                _place(ph, 1160, 34, 72, 40)
                ph.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT
            elif 'BODY' in str(t): _place(ph, 48, 130, 1184, 540)
            else: ph._element.getparent().remove(ph._element)
    ts = m._element.find(qn('p:txStyles')).find(qn('p:titleStyle')).find(qn('a:lvl1pPr'))
    ts.set('algn', 'l'); d = ts.find(qn('a:defRPr')); d.set('sz', '2600'); d.set('b', '0')
    for ph in m.placeholders:
        if 'TITLE' in str(ph.placeholder_format.type):
            b = ph._element.txBody.bodyPr; b.set('anchor', 'ctr'); b.set('lIns', '0')
            for c in list(b): b.remove(c)
    lay = next(l for l in prs.slide_layouts if 'title' in l.name)
    r = m.shapes  # the header rule lives on the layout, so nobody moves it by accident
    ln = parse_xml(f'<p:cxnSp xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" {NS}><p:nvCxnSpPr>'
                   f'<p:cNvPr id="90" name="Header rule"/><p:cNvCxnSpPr/><p:nvPr userDrawn="1"/></p:nvCxnSpPr><p:spPr><a:xfrm><a:off x="0" y="{px(100)}"/>'
                   f'<a:ext cx="{px(1280)}" cy="0"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="28575">'
                   f'<a:solidFill><a:schemeClr val="tx1"/></a:solidFill></a:ln></p:spPr></p:cxnSp>')
    lay.shapes._spTree.append(ln)
    return prs


def _place(s, x, y, w, h): s.left, s.top, s.width, s.height = px(x), px(y), px(w), px(h)


def _theme(part):
    root = etree.fromstring(part.blob); q = lambda t: f'{{{A}}}{t}'
    root.set('name', 'Raw Grid')
    cs = next(root.iter(q('clrScheme'))); cs.set('name', 'Raw Grid')
    for node, h in zip(cs, HEX):
        for c in list(node): node.remove(c)
        etree.SubElement(node, q('srgbClr')).set('val', h)
    fs = next(root.iter(q('fontScheme'))); fs.set('name', 'Raw Grid')
    for tag, f in (('majorFont', TITLE), ('minorFont', BODY)): fs.find(q(tag)).find(q('latin')).set('typeface', f)
    # new boxes and lines drawn by teammates start out in the Raw Grid style
    od = root.find(q('objectDefaults'))
    for c in list(od): od.remove(c)
    fill = lambda c: f'<a:solidFill><a:schemeClr val="{c}"/></a:solidFill>'
    od.append(etree.fromstring(f'<a:spDef {NS}><a:spPr>{fill("bg1")}<a:ln w="28575">{fill("tx1")}<a:miter lim="800000"/></a:ln>{SHADOW(6)}</a:spPr>'
        f'<a:bodyPr rtlCol="0" anchor="ctr"/><a:lstStyle><a:defPPr algn="ctr"><a:defRPr sz="1800">{fill("tx1")}</a:defRPr></a:defPPr></a:lstStyle></a:spDef>'))
    od.append(etree.fromstring(f'<a:lnDef {NS}><a:spPr><a:ln w="28575">{fill("tx1")}<a:tailEnd type="triangle" w="lg" len="lg"/></a:ln></a:spPr><a:bodyPr/><a:lstStyle/></a:lnDef>'))
    part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)


def slide(prs, title=None, notes=None, hidden=False):
    lay = next(l for l in prs.slide_layouts if ('title' in l.name) == bool(title))
    s = prs.slides.add_slide(lay)
    if title: runs(s.shapes.title.text_frame.paragraphs[0], title)
    for ph in lay.placeholders:
        if 'SLIDE_NUMBER' in str(ph.placeholder_format.type):
            s.shapes._spTree.append(copy.deepcopy(ph._element))
    if notes: s.notes_slide.notes_text_frame.text = notes
    if hidden: s._element.set('show', '0')
    return s


def finish(prs, out):
    """Give every object on a slide its own id (connectors keep pointing at the right box), then save."""
    for s in prs.slides:
        seen, top = set(), max(int(e.get('id')) for e in s._element.iter(qn('p:cNvPr')))
        for e in s._element.iter(qn('p:cNvPr')):
            if e.get('id') in seen: top += 1; e.set('id', str(top))
            seen.add(e.get('id'))
    prs.save(out)


# ---- text -------------------------------------------------------------------
def runs(p, text, size=None, color=None, font=None, bold=None):
    """'S_A' becomes S with a subscript A."""
    for i, bit in enumerate(re.split(r'(?<=S)_([AB012])', text)):
        if not bit: continue
        r = p.add_run(); r.text = bit; f = r.font
        if size: f.size = Pt(size)
        if color: f.color.theme_color = COL[color]
        if font: f.name = font
        if bold is not None: f.bold = bold
        if i % 2: r._r.get_or_add_rPr().set('baseline', '-25000')


def text(s, x, y, w, h, t, size=18, color='ink', font=BODY, bold=False, align='l', anchor='m', name=None):
    b = s.shapes.add_textbox(px(x), px(y), px(w), px(h)); b.name = name or 'Text: ' + t[:24]
    fill_text(b.text_frame, [(t, size, color, font, bold)], align, anchor); return b


def fill_text(tf, lines, align='c', anchor='m', pad=6):
    tf.word_wrap = True; tf.vertical_anchor = {'m': MSO_ANCHOR.MIDDLE, 't': MSO_ANCHOR.TOP}[anchor]
    tf.margin_left = tf.margin_right = px(pad); tf.margin_top = tf.margin_bottom = px(2)
    for i, (t, size, color, font, bold) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {'c': PP_ALIGN.CENTER, 'l': PP_ALIGN.LEFT, 'r': PP_ALIGN.RIGHT}[align]
        runs(p, t, size, color, font, bold)


# ---- boxes ------------------------------------------------------------------
def box(s, x, y, w, h, t='', fill='paper', size=22, sub=None, subsize=15, shadow=6, align='c', font=TITLE, line=2.25,
        name=None, anchor='m', pad=8, shape=MSO_SHAPE.RECTANGLE):
    """One shape: border, fill, hard shadow, text and optional small second line."""
    b = s.shapes.add_shape(shape, px(x), px(y), px(w), px(h))
    b.name = name or ('Box: ' + (t or fill))[:40]
    st = b._element.find(qn('p:style'))
    if st is not None: b._element.remove(st)
    b.fill.solid(); b.fill.fore_color.theme_color = COL[fill]
    b.line.color.theme_color = COL['ink']; b.line.width = Pt(line)
    b.line._get_or_add_ln().append(parse_xml(f'<a:miter {NS} lim="800000"/>'))
    sp = b._element.spPr
    for e in sp.findall(qn('a:effectLst')): sp.remove(e)
    sp.append(parse_xml(SHADOW(shadow) if shadow else f'<a:effectLst {NS}/>'))
    on = 'paper' if fill == 'ink' else 'ink'
    L = ([(t, size, on, font, False)] if t else []) + ([(sub, subsize, on if fill == 'ink' else 'muted' if fill == 'paper' else 'ink', BODY, False)] if sub else [])
    if L: fill_text(b.text_frame, L, align, anchor, pad)
    return b


def group(s, items, name):
    g = s.shapes.add_group_shape(items); g.name = name; return g


def arrow(s, a, b, sides='rl', both=False, dash=False, elbow=False, head=True, name='Arrow'):
    """Connector glued to shapes a and b. sides: leaving side + entering side, from t l b r."""
    ix = dict(t=0, l=1, b=2, r=3)
    c = s.shapes.add_connector(MSO_CONNECTOR.ELBOW if elbow else MSO_CONNECTOR.STRAIGHT, 0, 0, 0, 0)
    c.begin_connect(a, ix[sides[0]]); c.end_connect(b, ix[sides[1]]); return _ln(c, both, dash, head, name)


def free_arrow(s, x1, y1, x2, y2, both=False, dash=False, elbow=False, head=True, name='Arrow'):
    c = s.shapes.add_connector(MSO_CONNECTOR.ELBOW if elbow else MSO_CONNECTOR.STRAIGHT, px(x1), px(y1), px(x2), px(y2))
    return _ln(c, both, dash, head, name)


def _ln(c, both, dash, head, name):
    c.name = name; st = c._element.find(qn('p:style'))
    if st is not None: c._element.remove(st)
    c.line.color.theme_color = COL['ink']; c.line.width = Pt(2.25); ln = c.line._get_or_add_ln()
    if dash: ln.append(parse_xml(f'<a:prstDash {NS} val="dash"/>'))
    ln.append(parse_xml(f'<a:miter {NS} lim="800000"/>'))
    if both: ln.append(parse_xml(f'<a:headEnd {NS} type="triangle" w="lg" len="lg"/>'))
    if head: ln.append(parse_xml(f'<a:tailEnd {NS} type="triangle" w="lg" len="lg"/>'))
    return c


# ---- composites (each one is a group) ---------------------------------------
def tx_card(s, x, y, fn, sender, ether='0', fill='green', w=210, h=186):
    """Transaction card: function, sender, ether."""
    o = box(s, x, y, w, h, name='Card frame')
    hd = box(s, x, y, w, 66, fn, fill, 28, shadow=0, name='Function')
    r = (h - 66) / 2
    a = box(s, x, y + 66, w, r, f'from  {sender}', size=18, font=BODY, shadow=0, align='l', pad=14, name='Sender')
    b = box(s, x, y + 66 + r, w, r, f'ether  {ether}', size=18, font=BODY, shadow=0, align='l', pad=14, name='Ether')
    g = group(s, [o, hd, a, b], f'Transaction card {fn}'); g.frame = o; return g


def meter(s, x, y, n, total=13, cw=17, h=22, gap=4, dot=False):
    if dot: h = cw
    c = [box(s, x + i * (cw + gap), y, cw, h, fill='ink' if i < n else 'paper', shadow=0, line=1, name=f'Cell {i+1}', shape=MSO_SHAPE.OVAL if dot else MSO_SHAPE.RECTANGLE) for i in range(total)]
    return group(s, c, f'Meter {n} of {total}')


def mark(s, cx, cy, ok, size=22):
    """Tick or cross, drawn as shapes so no font can break it."""
    if ok:
        fb = s.shapes.build_freeform(px(cx - size * .5), px(cy)); fb.add_line_segments([(px(cx - size * .12), px(cy + size * .38)), (px(cx + size * .55), px(cy - size * .42))], close=False)
        m = fb.convert_to_shape(); st = m._element.find(qn('p:style')); m._element.remove(st)
        m.fill.background(); m.line.width = Pt(3.25); m.line.color.theme_color = COL['ink']; m.name = 'Tick'; return m
    k = size * .36
    L = [free_arrow(s, cx - k, cy - k, cx + k, cy + k, head=False), free_arrow(s, cx - k, cy + k, cx + k, cy - k, head=False)]
    for l in L: l.line.color.theme_color = COL['muted']
    return group(s, L, 'Cross')


def table(s, x, y, w, row_h, rows, col_w, size=16, hi=None, header=True, plain=False):
    """Real PowerPoint table on a black backing that gives it the hard shadow. plain=True: no frame, no shadow, only rules between rows."""
    h = row_h * len(rows)
    if not plain:
        bk = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, px(x + 6), px(y + 6), px(w), px(h)); bk._element.remove(bk._element.find(qn('p:style')))
        bk.fill.solid(); bk.fill.fore_color.theme_color = COL['ink']; bk.line.fill.background(); bk.name = 'Table shadow (move with the table)'
    gf = s.shapes.add_table(len(rows), len(col_w), px(x), px(y), px(w), px(h)); gf.name = 'Table'; t = gf.table
    pr = t._tbl.tblPr
    for k in list(pr.attrib): del pr.attrib[k]
    for c in list(pr): pr.remove(c)
    for i, cw in enumerate(col_w): t.columns[i].width = px(cw)
    for r, row in enumerate(rows):
        t.rows[r].height = px(row_h); top = header and r == 0
        for c, v in enumerate(row):
            cell = t.cell(r, c); cell.vertical_anchor = MSO_ANCHOR.MIDDLE; cell.margin_left = cell.margin_right = px(12); cell.margin_top = cell.margin_bottom = px(2)
            cell.fill.solid(); cell.fill.fore_color.theme_color = COL['pink' if r == hi else 'paper' if plain or not top else 'ink']
            runs(cell.text_frame.paragraphs[0], v, 13 if top else size, ('muted' if plain else 'paper') if top else 'ink', TITLE if c == 0 and not top else BODY, top)
            tc = cell._tc.get_or_add_tcPr()
            for i, tag in enumerate(('lnL', 'lnR', 'lnT', 'lnB')):
                on = (tag == 'lnB' and r < len(rows) - 1) or (tag == 'lnT' and r) if plain else tag in ('lnT', 'lnB') or (tag == 'lnL' and c == 0) or (tag == 'lnR' and c == len(row) - 1)
                tc.insert(i, parse_xml(f'<a:{tag} {NS} w="{28575 if on else 0}">' + ('<a:solidFill><a:schemeClr val="tx1"/></a:solidFill>' if on else '<a:noFill/>') + f'</a:{tag}>'))
    return gf


def chart(s, kind, x, y, w, h, cats, series):
    """Native chart (right-click > Edit Data) in Raw Grid colours. kind: bar | line."""
    cd = CategoryChartData(); cd.categories = cats
    for n, v in series: cd.add_series(n, v)
    gf = s.shapes.add_chart({'bar': XL_CHART_TYPE.COLUMN_CLUSTERED, 'line': XL_CHART_TYPE.LINE}[kind], px(x), px(y), px(w), px(h), cd)
    ch = gf.chart; ch.font.size = Pt(14); ch.font.name = BODY; ch.has_title = False; ch.has_legend = len(series) > 1
    if ch.has_legend: ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
    ch.value_axis.has_major_gridlines = False; ch.value_axis.visible = False
    ch.category_axis.format.line.color.theme_color = COL['ink']; ch.category_axis.format.line.width = Pt(2.25)
    pl = ch.plots[0]; pl.has_data_labels = kind == 'bar'
    if kind == 'bar': pl.gap_width = 60; pl.overlap = 0
    for sr, c in zip(pl.series, ('pink', 'green', 'ink', 'mid')):
        if kind == 'bar':
            sr.format.fill.solid(); sr.format.fill.fore_color.theme_color = COL[c]; sr.format.line.color.theme_color = COL['ink']; sr.format.line.width = Pt(2.25)
        else:
            sr.smooth = False
            sr.format.line.color.theme_color = COL[{'pink': 'ink', 'green': 'mid', 'ink': 'muted'}.get(c, c)]; sr.format.line.width = Pt(3.5 if c == 'pink' else 2.25)
            sr.marker.style = None
    gf.name = f'Chart ({kind})'; return gf


# ---- open parts: no frame, no shadow ------------------------------------------
def rule(s, x1, y1, x2, y2, w=2.25, color='ink', name='Rule'):
    l = free_arrow(s, x1, y1, x2, y2, head=False, name=name); l.line.width = Pt(w); l.line.color.theme_color = COL[color]; return l


def field(s, x, y, w, h, c, name='Colour field'):
    """Flat colour area that bleeds to the edges. Not a box, so no border and no shadow."""
    f = box(s, x, y, w, h, fill=c, shadow=0, name=name); f.line.fill.background(); return f


def dot(s, cx, cy, d, c='ink', line=2.25, name='Dot'):
    return box(s, cx - d / 2, cy - d / 2, d, d, fill=c, shadow=0, line=line, shape=MSO_SHAPE.OVAL, name=name)


def arc(s, cx, cy, r, a1, a2, head=True, name='Ring arrow'):
    """Clockwise ring segment. Degrees: 0 right, 90 bottom, 180 left, 270 top."""
    a = s.shapes.add_shape(MSO_SHAPE.ARC, px(cx - r), px(cy - r), px(2 * r), px(2 * r)); a.name = name
    a._element.remove(a._element.find(qn('p:style'))); g = a._element.spPr.find(qn('a:prstGeom'))
    g.remove(g.find(qn('a:avLst'))); g.append(parse_xml(f'<a:avLst {NS}><a:gd name="adj1" fmla="val {int(a1 % 360 * 60000)}"/><a:gd name="adj2" fmla="val {int(a2 % 360 * 60000)}"/></a:avLst>'))
    a.fill.background(); a.line.color.theme_color = COL['ink']; a.line.width = Pt(4)
    if head: a.line._get_or_add_ln().append(parse_xml(f'<a:tailEnd {NS} type="triangle" w="med" len="med"/>'))
    return a


def path(s, pts, w=5, name='Step line'):
    fb = s.shapes.build_freeform(px(pts[0][0]), px(pts[0][1])); fb.add_line_segments([(px(a), px(b)) for a, b in pts[1:]], close=False)
    m = fb.convert_to_shape(); m._element.remove(m._element.find(qn('p:style'))); m.fill.background()
    m.line.width = Pt(w); m.line.color.theme_color = COL['ink']; m.line._get_or_add_ln().append(parse_xml(f'<a:miter {NS} lim="800000"/>')); m.name = name; return m


def swoop(s, x1, y1, x2, y2, rise=100, w=18, fill='pink', shadow=4, name='Curved arrow'):
    """Thick curved arrow over the top of things, from (x1, y1) to a tip at (x2, y2). Colour with black border and hard shadow, so pale colours stay visible."""
    hl, hw = 1.9 * w, 1.35 * w; e = (x2 - 5, y2 - hl); c = ((x1, y1), (x1 + 22, y1 - 1.28 * rise), (e[0] - 9, y1 - 1.28 * rise), e)
    B = lambda t: [sum(k * p[i] for k, p in zip(((1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t * t, t ** 3), c)) for i in (0, 1)]
    up, lo = [], []
    for n in range(41):
        t = n / 40; (ax, ay), (bx, by) = B(max(0, t - .01)), B(min(1, t + .01)); d = math.hypot(bx - ax, by - ay); nx, ny = (by - ay) / d, -(bx - ax) / d; x, y = B(t)
        up.append((x + nx * w / 2, y + ny * w / 2)); lo.append((x - nx * w / 2, y - ny * w / 2))
    P = [(px(a), px(b)) for a, b in up + [(e[0] + nx * hw, e[1] + ny * hw), (x2, y2), (e[0] - nx * hw, e[1] - ny * hw)] + lo[::-1]]
    fb = s.shapes.build_freeform(*P[0]); fb.add_line_segments(P[1:], close=True); m = fb.convert_to_shape(); m._element.remove(m._element.find(qn('p:style')))
    m.fill.solid(); m.fill.fore_color.theme_color = COL[fill]; m.line.color.theme_color = COL['ink']; m.line.width = Pt(2.25)
    m.line._get_or_add_ln().append(parse_xml(f'<a:miter {NS} lim="800000"/>'))
    if shadow: m._element.spPr.append(parse_xml(SHADOW(shadow)))
    m.name = name; return m


def animate(s, *clicks):
    """One list of shapes per mouse click; they simply appear. Everything else is there from the start."""
    n = iter(range(3, 9999)); P = 'http://schemas.openxmlformats.org/presentationml/2006/main'; out = ''
    for shapes in clicks:
        eff = ''.join(f'<p:par><p:cTn id="{next(n)}" presetID="1" presetClass="entr" presetSubtype="0" fill="hold" {"grpId=\"0\" " if sh._element.tag == qn("p:sp") else ""}nodeType="{"withEffect" if i else "clickEffect"}"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                      f'<p:childTnLst><p:set><p:cBhvr><p:cTn id="{next(n)}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sh.shape_id}"/></p:tgtEl>'
                      f'<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set></p:childTnLst></p:cTn></p:par>' for i, sh in enumerate(shapes))
        out += (f'<p:par><p:cTn id="{next(n)}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="{next(n)}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst>'
                f'<p:childTnLst>{eff}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = ''.join(f'<p:bldP spid="{sh.shape_id}" grpId="0"{"" if sh._element.find(qn("p:nvSpPr")).find(qn("p:cNvSpPr")).get("txBox") else " animBg=\"1\""}/>' for c in clicks for sh in c if sh._element.tag == qn('p:sp'))
    s._element.append(parse_xml(f'<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq">'
        f'<p:childTnLst>{out}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>'
        f'</p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{bld}</p:bldLst></p:timing>'))


def background(s, c): s.background.fill.solid(); s.background.fill.fore_color.theme_color = COL[c]


def _shp(s, kind, cx, cy, w, h, fill=None, line=4):
    o = box(s, cx - w / 2, cy - h / 2, w, h, fill=fill or 'paper', shadow=0, line=line * .75, shape=kind, name='Icon part')
    if not fill: o.fill.background()
    return o


def _thin(s, items, name, z):
    """Small icons get thinner lines."""
    for o in items:
        if z < 120 and o.line.width: o.line.width = int(o.line.width * .62)
    return group(s, items, name)


def icon_replay(s, x, y, z=170):
    """Play triangle in a circular arrow: run it again."""
    c, m = x + z / 2, y + z / 2
    t = _shp(s, MSO_SHAPE.ISOSCELES_TRIANGLE, c + z * .035, m, z * .36, z * .31, 'ink'); t.rotation = 90
    return _thin(s, [arc(s, c, m, z * .46, 318, 268), t], 'Icon replay', z)


def icon_lens(s, x, y, z=170):
    """Lens with three shapes: finds many kinds."""
    r = z * .39; c, m = x + r + 3, y + r + 3; u = z / 170
    L = [rule(s, c + r * .72, m + r * .72, x + z - 4, y + z - 4, 4), _shp(s, MSO_SHAPE.OVAL, c, m, 2 * r, 2 * r, line=5.3)]
    L += [_shp(s, MSO_SHAPE.OVAL, c, m - 27 * u, 30 * u, 30 * u), _shp(s, MSO_SHAPE.ISOSCELES_TRIANGLE, c - 25 * u, m + 19 * u, 34 * u, 30 * u), _shp(s, MSO_SHAPE.RECTANGLE, c + 25 * u, m + 19 * u, 27 * u, 27 * u)]
    return _thin(s, L, 'Icon many kinds', z)


def pop(run, fill='green', line=2, shadow=3.5):
    """Makes one word look like a Raw Grid box: theme colour, black outline, hard shadow. Still normal, editable text. For big type only."""
    run.font.color.theme_color = COL[fill]; rp = run._r.get_or_add_rPr(); f = rp.find(qn('a:solidFill'))
    f.addprevious(parse_xml(f'<a:ln {NS} w="{int(Pt(line))}"><a:solidFill><a:schemeClr val="tx1"/></a:solidFill><a:round/></a:ln>'))
    f.addnext(parse_xml(f'<a:effectLst {NS}><a:outerShdw blurRad="0" dist="{int(Pt(shadow) * 1.414)}" dir="2700000" algn="tl" rotWithShape="0"><a:schemeClr val="tx1"/></a:outerShdw></a:effectLst>'))


def quote_marks(s, x, y, r=44, close=False, fill='pink', shadow=6):
    """Pair of round quote marks with border and hard shadow. x, y: top left of the pair; it is about 4.3 r wide and 2.7 r high."""
    bez = lambda a, b, c, d: [tuple((1 - t) ** 3 * p + 3 * (1 - t) ** 2 * t * q + 3 * (1 - t) * t * t * u + t ** 3 * v for p, q, u, v in zip(a, b, c, d)) for t in (i / 12 for i in range(13))]
    o = bez((.5, -1.66), (-.45, -1.55), (-1, -.85), (-1, 0)) + [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(172, -76, -8)] + bez((.2, -.98), (.05, -1.0), (.05, -1.3), (.5, -1.66))
    L = []
    for n in (0, 1):
        cx, cy = x + r + n * 2.3 * r, y + (1 if close else 1.7) * r; d = -1 if close else 1
        P = [(px(cx + d * a * r), px(cy + d * b * r)) for a, b in o]; fb = s.shapes.build_freeform(*P[0]); fb.add_line_segments(P[1:], close=True)
        m = fb.convert_to_shape(); m._element.remove(m._element.find(qn('p:style'))); m.fill.solid(); m.fill.fore_color.theme_color = COL[fill]
        m.line.color.theme_color = COL['ink']; m.line.width = Pt(2.25); m.line._get_or_add_ln().append(parse_xml(f'<a:miter {NS} lim="800000"/>'))
        if shadow: m._element.spPr.append(parse_xml(SHADOW(shadow)))
        m.name = 'Quote mark'; L.append(m)
    return group(s, L, 'Quote marks, close' if close else 'Quote marks, open')


def quote(s, x, y, w, h, bits, by, size=44, r=44):
    """Quotation in an open frame: round marks in two corners, a black corner line in the other two, the source below.
    bits: [(text, colour)], so the key words can be ink and the rest muted."""
    mw, mh = 4.3 * r, 2.7 * r
    path(s, [(x + mw + 32, y + r), (x + w, y + r), (x + w, y + h - mh - 28)], 4, 'Frame corner'); path(s, [(x + r, y + mh + 28), (x + r, y + h - r), (x + w - mw - 32, y + h - r)], 4, 'Frame corner')
    quote_marks(s, x, y, r); quote_marks(s, x + w - mw, y + h - mh, r, close=True)
    b = text(s, x + 2.4 * r, y + mh, w - 4 * r, h - 2 * mh, '', size, name='Quote'); p = b.text_frame.paragraphs[0]; p.line_spacing = 1.08
    for t, c in bits: runs(p, t, size, c, TITLE)
    text(s, x + r - 6, y + h + 26, w - r, 44, by, 18, name='Quote source'); return b


# ---- icons ------------------------------------------------------------------
_icons = {}
def icon(s, name, x, y, size=64, line=2.5):
    """Copy a line icon (native, recolourable shapes) out of rawgrid-kit.pptx."""
    if not _icons:
        sl = Presentation(str(KIT)).slides[8]
        grp = next(g for g in sl.shapes if g.name == 'icons'); _icons.update(_read_icons(grp))
    src = copy.deepcopy(_icons[name]); s.shapes._spTree.append(src); g = s.shapes[-1]
    k = size / max(g.width, g.height); w, h = g.width * k, g.height * k
    _place(g, x + (size - w) / 2, y + (size - h) / 2, w, h); g.name = f'Icon {name}'
    for e in src.iter(qn('a:ln')): e.set('w', str(Pt(line)))
    return g


def _read_icons(grp):
    out, art = {}, []
    labels = []
    for c in grp.shapes:
        if c.has_text_frame and c.text_frame.text.strip(): labels.append(c)
        else: art.append(c)
    for a in art:
        l = min(labels, key=lambda l: abs(l.left + l.width / 2 - a.left - a.width / 2) + (abs(l.top - a.top - a.height) if l.top > a.top else 1e12))
        out.setdefault(l.text_frame.text.strip(), a._element)
    return out

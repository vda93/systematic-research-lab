"""Public illustrations and aggregate exhibits. No strategy execution or price feeds."""
import html
from html import escape
from math import sqrt

INK = "#142941"
BLUE = "#224fc5"
GREEN = "#096b62"
RED = "#a74222"
GREY = "#53657b"
PALE = "#dce3ed"


def render(spec):
    kind = spec["kind"]
    if kind == "history":
        return history_chart(spec)
    height = spec.get("height", 440)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 {height}" role="img">',
             f'<title>{escape(spec["title"])}</title>',
             f'<rect width="920" height="{height}" fill="#ffffff"/>',
             '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, value, color=INK, size=17, anchor="start", bold=False):
        parts.append(f'<text x="{x:.2f}" y="{y:.2f}" fill="{color}" font-size="{size}" '
                     f'font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(str(value))}</text>')

    def rect(x, y, w, h, color):
        parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{color}"/>')

    def line(x, y, a, b, color=PALE, width=1, dash="none"):
        parts.append(f'<path d="M{x:.2f} {y:.2f} L{a:.2f} {b:.2f}" fill="none" stroke="{color}" '
                     f'stroke-width="{width}" stroke-dasharray="{dash}"/>')

    def dot(x, y, color, radius=5):
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')

    def series(points, color):
        for (x, y), (a, b) in zip(points, points[1:]):
            line(x, y, a, b, color, 3)
        for x, y in points:
            dot(x, y, color, 4)

    text(26, 35, spec["title"], size=24, bold=True)
    text(26, 63, spec["unit"], GREY)
    line(26, 79, 894, 79)
    if kind == "bars":
        rows = spec["rows"]
        labels = spec["labels"]
        for j, label in enumerate(labels):
            rect(26 + j * 396, 95, 13, 13, [BLUE, GREEN][j])
            text(47 + j * 396, 108, label, size=16)
        vals = [v for row in rows for v in row[1:]]
        lo, hi = min(0, min(vals)), max(0, max(vals))
        scale = 562 / (hi - lo)
        zero = 217 - lo * scale
        line(zero, 127, zero, height - 25, GREY)
        space = (height - 152) / len(rows)
        for i, row in enumerate(rows):
            mid = 127 + (i + .5) * space
            text(26, mid + 5, row[0], size=16)
            for j, v in enumerate(row[1:]):
                y = mid + (j - (len(labels) - 1) / 2) * 22
                end = zero + scale * v
                rect(min(zero, end), y - 7, abs(v * scale), 14, [BLUE, GREEN][j])
                text(end + (8 if v >= 0 else -8), y + 5, format(v, spec["format"]),
                     INK, 16, "start" if v >= 0 else "end", True)
    elif kind == "coverage":
        counts = spec["counts"]
        for tick in (0, 60, 120, 180, 240):
            y = 375 - tick
            line(74, y, 882, y)
            text(61, y + 5, tick, GREY, 16, "end")
        for i, value in enumerate(counts):
            x = 100 + i * 58
            rect(x - 17, 375 - value, 34, value, BLUE)
            text(x, 365 - value, value, INK, 16, "middle", True)
            text(x, 402, f"{i + 2}R", GREY, 16, "middle")
    elif kind == "band":
        data = spec["example"]
        for level in range(-4, 5, 2):
            y = 255 - level * 28
            line(62, y, 870, y, GREY if not level else PALE)
            text(49, y + 6, level, GREY, 15, "end")
        for sign in (-1, 1):
            series([(88 + 76*i, 255 - sign * round(28*sqrt(i+1)) * 1.4)
                    for i in range(len(data))], GREEN)
        points = [(88 + 76*i, 255 - v * 28) for i, v in enumerate(data)]
        series(points, BLUE)
        for i, (x, y) in enumerate(points):
            text(x, 416, i + 1, GREY, 16, "middle")
        dot(*points[3], RED, 7)
        line(316, 161, 280, 118, RED, 1.5)
        text(85, 110, "First close outside: +3.10", RED, 16, bold=True)
        text(858, 102, "Upper band", GREEN, 16, "end")
        text(858, 379, "Lower band", GREEN, 16, "end")
        text(854, 245, "Reference", GREY, 15, "end")
    elif kind in ("fx", "london"):
        london = kind == "london"
        rect(42, 202, 336, 120, "#edf3ff")
        line(378, 98, 378, 366, GREY, 1, "5 4")
        for y, label, color in [(202, "Range high", BLUE), (322, "Stop" if london else "Range low", RED if london else BLUE)]:
            line(42, y, 721, y, color, 1.7, "6 4")
            text(733, y + 5, label, color, 16, bold=True)
        if not london:
            line(42, 262, 721, 262, RED, 1.8, "6 4")
            text(733, 268, "Midpoint stop", RED, 16, bold=True)
            line(378, 82, 721, 82, GREEN, 2)
            text(733, 94, "Target", GREEN, 16, bold=True)
        candles = [(279,249,234,298),(249,292,227,303),(292,275,267,322),
                   (275,232,202,284),(232,257,224,274),(257,238,211,265),
                   (238,221,215,251),(221,179,170,227),(179,167,155,197),
                   (167,188,161,193),(188,140,130,196),(140,119,106,162)]
        candles.append((119,144,112,160) if london else (119,86,80,126))
        for i, (op, cl, top, bottom) in enumerate(candles):
            x = 68 + i * 48
            color = GREEN if cl < op else "#8c9eb6"
            line(x, top, x, bottom, color, 2)
            rect(x - 11, min(op, cl), 22, abs(op-cl), color)
        dot(404, 198 if london else 179, RED, 5)
        line(401, 195 if london else 171, 352, 140, RED, 1.5)
        text(347, 133, "First bid above high" if london else "Close above high", RED, 16, "end", True)
        text(46, 385, "06:00 to 09:00 London" if london else "Build the bid range", INK, 17, bold=True)
        text(399, 385, "09:00 to 10:00 entry window" if london else "Check the ask against the target", INK, 17, bold=True)
        text(46, 416, "If still open, exit from 18:00 London." if london else "Less than 1:1 remaining? Wait for a retest of the high.", GREY)
    else:
        raise ValueError(kind)
    return ("".join(parts) + "</g></svg>\n").encode()


def history_chart(spec):
    """Draw cumulative month-end R with a dated chronological split."""
    key = spec["key"]
    title, unit = spec["title"], spec["unit"]
    start, stop = spec["bounds"]
    cut, ticks = int(spec["split"][:4]), spec["ticks"]
    lines = zip(spec["labels"], spec["series"], strict=True)
    def mx(i):return 71+(771-71)*(i-start)/(stop-start)
    def my(r):return 403-270*(r-ticks[0])/(ticks[-1]-ticks[0])
    split=(cut-2020)*12
    x=mx(split)
    colors=['#214db4','#087266']
    unit='budget-R' if key=='fx' else 'R'
    bits=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 488" role="img"><title>'+title+'</title><rect width="920" height="488" fill="white"/><g font-family="Arial, Helvetica, sans-serif">']
    def text(x,y,s,color='#162d45',size=17,anchor='start',bold=False):
        bits.append(f'<text x="{x:.2f}" y="{y:.2f}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{html.escape(s)}</text>')
    def line(a,b,c,d,color='#d8e1ec',w=1,dash='none'):
        bits.append(f'<path d="M{a:.2f} {b:.2f} L{c:.2f} {d:.2f}" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
    def dot(a,b,col):
        bits.append(f'<circle cx="{a:.2f}" cy="{b:.2f}" r="5" fill="{col}" stroke="white" stroke-width="1.6"/>')
    text(25,34,title,size=23,bold=True)
    bits.append(f'<rect x="{x:.2f}" y="82" width="{771-x:.2f}" height="321" fill="#eef6fc"/>')
    text(72,109,'DISCOVERY',size=15,bold=True)
    phase = {'fx': 'RETROSPECTIVE', 'nasdaq': 'RESERVED TEST', 'london': 'PRIOR EXPOSURE'}
    text(x+12,109,phase[key],size=15,bold=True)
    text(x-14,109,f'1 Jan {cut}',color='#9a431a',size=16,anchor='end',bold=True)
    for tick in ticks:
        text(56,my(tick)+6,str(tick),anchor='end',size=16)
        line(71,my(tick),771,my(tick),'#73869e' if tick==0 else '#d2dce7',1.5 if tick==0 else 1)
    for pos in [start,12,24,36,48,60,72,stop]:
        if pos not in [start,stop,split]:line(mx(pos),133,mx(pos),403,'#e2e8ef')
        text(mx(pos),431,str(2020+pos//12) if pos!=stop else ('Jul 26' if stop==79 else 'Nov 26'),anchor='middle',size=15)
    line(x,83,x,405,'#a44414',2.3,'6 4')
    for j,(label,ledger) in enumerate(lines):
        label = {"Two-way baseline (P0)": "Two-rule baseline",
                 "Three-way challenger (P3)": "Three-rule alternative"}.get(label, label)
        col=colors[j]
        line(25+362*j,60,53+362*j,60,col,4)
        text(64+362*j,66,label,col,17,bold=True)
        vals={start:0}
        for month,value in sorted(ledger.items()):
            year, number = map(int, month.split("-"))
            vals[(year-2020)*12+number] = value
        d=vals[split-1 if key=='fx' else split]
        def path(pts):
            pp=' '.join(f'{mx(t):.2f},{my(v):.2f}' for t,v in pts)
            bits.append(f'<polyline points="{pp}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
        if key=='fx':
            path([(t,v) for t,v in vals.items() if t<split])
            line(mx(47),my(d),x,my(d),col,2,'2 3')
            path([(split,d)]+[(t,v) for t,v in vals.items() if t>split])
        else:path(vals.items())
        dot(x,my(d),col);dot(mx(stop),my(vals[stop]),col)
        text(783,my(vals[stop])+6,f'{vals[stop]:+.2f}',col,18,bold=True)
    scope = {'fx': 'Weights chosen with hindsight. December 2023 was for settlement.',
             'nasdaq': 'Originally reserved, then reused for diagnostics.',
             'london': 'Related yen research had used some of the later dates.'}
    text(25,469,'Cumulative '+unit+' at month-end. '+scope[key],color=GREY,size=16)
    return ("".join(bits)+"</g></svg>").encode()


def period_chart(spec):
    """Plot dated, cumulative observations. Separate segments never interpolate missing windows."""
    ticks = spec["ticks"]
    def month(date):
        return int(date[:4]) * 12 + int(date[4:]) - 1

    start, end = map(month, spec["bounds"])
    def x(date):
        return 83 + 704 * (month(date) - start) / (end - start)

    def y(value):
        return 391 - 255 * (value - ticks[0]) / (ticks[-1] - ticks[0])

    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 488" role="img">',
           '<title>' + escape(spec["title"]) + '</title><rect width="920" height="488" fill="white"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def label(a, b, content, size=16, color=INK, anchor="start", weight=400):
        out.append(f'<text x="{a:.2f}" y="{b:.2f}" font-size="{size}" fill="{color}" '
                   f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(content))}</text>')

    def line(a, b, c, d, color=PALE, width=1, dash="none"):
        out.append(f'<path d="M{a:.2f} {b:.2f} L{c:.2f} {d:.2f}" stroke="{color}" '
                   f'stroke-width="{width}" stroke-dasharray="{dash}"/>')

    label(25, 34, spec["title"], 23, weight=700)
    cut = x(spec["boundary"])
    out.append(f'<rect x="{cut:.2f}" y="84" width="{787-cut:.2f}" height="308" fill="#eef6fc"/>')
    left, date, right = spec["periods"]
    label(83, 111, left, 15, weight=700)
    label(cut - 12, 111, date, 15, RED, "end", 700)
    label(cut + 12, 111, right, 15, weight=700)
    for tick in ticks:
        label(71, y(tick) + 5, f"{tick:,}", anchor="end")
        line(83, y(tick), 787, y(tick), GREY if tick == 0 else PALE)
    for date, name in spec["axis"].items():
        label(x(date), 420, name, 15, anchor="middle")
    line(cut, 84, cut, 396, RED, 2, "6 4")
    for i, series in enumerate(spec["series"]):
        color = [BLUE, GREEN, "#884598"][i]
        key = 25 + i * (870 / len(spec["series"]))
        line(key, 61, key + 27, 61, color, 4)
        label(key + 38, 67, series["label"], 17, color, weight=700)
        for segment in series["segments"]:
            points = " ".join(f"{x(t):.2f},{y(v):.2f}" for t, v in segment)
            out.append(f'<polyline points="{points}" fill="none" stroke="{color}" '
                       'stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
            for t, v in (segment[0], segment[-1]):
                out.append(f'<circle cx="{x(t):.2f}" cy="{y(v):.2f}" r="4" fill="{color}"/>')
        t, v = series["segments"][-1][-1]
        label(x(t) + 10, y(v) + series.get("offset", 5), f"{v:+,.2f}", 17, color, weight=700)
    for i, note in enumerate(spec["notes"]):
        label(25, 451 + i * 22, note, 16, GREY)
    return ("".join(out) + "</g></svg>\n").encode()

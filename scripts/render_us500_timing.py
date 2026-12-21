"""Rebuild the US500 extension's passive SVGs from its reviewed aggregate JSON.

These figures reproduce presentation arithmetic, not the underlying market replay
or the synthetic Monte Carlo experiment.
"""
from __future__ import annotations

from html import escape
import json
from pathlib import Path

INK, SUB, BLUE = "#182737", "#455b69", "#215e79"
ORANGE, TEAL, GRID = "#b75c47", "#218574", "#d7e1e7"


def text_el(x, y, label, size=22, color=INK, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(label))}</text>'


def rect(x, y, w, h, fill, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}"/>'


def line(x1, y1, x2, y2, color=GRID, w=1):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}"/>'


def circle(x, y, r, fill, stroke="none", w=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'


def start(h, title, subtitle):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 {h}" role="img" font-family="Arial, sans-serif">',
        f'<title>{escape(title)}</title>', rect(0, 0, 1120, h, "#ffffff"),
        text_el(34, 44, title, 31, INK, 700), text_el(34, 76, subtitle, 19, SUB),
    ]


def end(parts):
    return "\n".join([*parts, "</svg>"]) + "\n"


def scale(v, lo, hi, left, right):
    return left + (v-lo)*(right-left)//(hi-lo)


def fmt(v, digits, signed=False):
    n = str(abs(v)).zfill(digits+1)
    prefix = "-" if v < 0 else "+" if signed and v > 0 else ""
    return prefix + (n[:-digits] + "." + n[-digits:] if digits else n)


def round_div(v, d):
    return (1 if v >= 0 else -1)*((abs(v)+d//2)//d)


def validate(data):
    if (data.get("clock") != "America/New_York"
            or data.get("grid_anchor_minutes") != list(range(0, 1440, 15))):
        raise ValueError("Discovery clock or anchor identity mismatch")
    rows = data["grid"]
    values = [v for row in rows for v in row["mean_milli_R"]]
    pairs = data["oos"]["pairs"]
    identities = {(r["anchor"], r["or_minutes"], r["direction"]) for r in pairs}
    expected = [(side, width) for side in ("LONG", "SHORT", "BOTH") for width in (5,15,30,60)]
    if ([(r["direction"],r["or_minutes"]) for r in rows] != expected
            or any(len(row["mean_milli_R"]) != 96 for row in rows)
            or len(values) != 1152 or values.count(None) != 15
            or values.count("NO_OPENING_QUOTES") != 36
            or any(v is not None and v != "NO_OPENING_QUOTES" and type(v) is not int for v in values)):
        raise ValueError("Discovery surface identity or state mismatch")
    if (len(pairs) != 93 or len(identities) != 93 or sum(r["oos_trades"] for r in pairs) != 36229
            or sum(r["inference_eligible"] for r in pairs) != 76
            or sum(r["oos_total_micro_R"] > 0 for r in pairs) != 23
            or sum(r["oos_total_micro_R"] > 50000*r["oos_trades"] for r in pairs) != 3
            or sum(r["role"] == "PRIMARY" for r in pairs) != 1
            or sum(r["role"] == "COMPARISON_CONTROL" for r in pairs) != 1):
        raise ValueError("Frozen OOS family mismatch")


def heat(d):
    a = start(778, "The full US500 timing surface", "Discovery mean price R per closed trade | New York anchor | 1,152 configurations")
    palette = ["#963f37","#c96f57","#e5a898","#f6e4de","#edf3f6","#91c8bc","#409a8a","#176858"]

    def col(v):
        if v is None:
            return "#84919a"
        if isinstance(v, str):
            return "#ffffff"
        return palette[0 if v < -500 else 1 if v < -250 else 2 if v < -100 else 3 if v < 0 else 4 if v == 0 else 5 if v < 100 else 6 if v < 200 else 7]

    for k in range(3):
        y = 112+k*186
        a.append(text_el(34,y,d["grid"][k*4]["direction"],24,INK,700))
        for j in range(4):
            row, yy = d["grid"][k*4+j], y+12+j*31
            a.append(text_el(34,yy+21,f'OR {row["or_minutes"]}',19,SUB))
            for i,v in enumerate(row["mean_milli_R"]):
                x=112+i*10
                a.append(rect(x,yy,10,28,col(v),GRID if isinstance(v,str) else "none"))
                if v is None:
                    a.append(line(x+1,yy+3,x+9,yy+25,"#ffffff",1))
        for hour in range(0,25,4):
            x=112+hour*40
            a.extend([line(x,y+11,x,y+136,"#506272",1),text_el(x,y+157,f"{hour:02d}:00",17,SUB,400,"middle")])
        if k == 0:
            a.append(rect(502,y+12+3*31,10,28,"none",INK))
    labels=["< -0.50","-0.50 to -0.25","-0.25 to -0.10","-0.10 to 0","0","0 to 0.10","0.10 to 0.20",">= 0.20"]
    for j,label in enumerate(labels):
        x=34+j*136
        a.extend([rect(x,681,24,19,palette[j]),text_el(x,722,label,15,SUB)])
    a.extend([rect(34,738,18,18,"#84919a"),text_el(62,753,"Invalid",17,SUB),
              rect(190,738,18,18,"#ffffff",GRID),text_el(218,753,"No opening quotes / no trades",17,SUB),
              text_el(1086,753,"Outline: 09:45 OR60 LONG",17,SUB,400,"end")])
    return end(a)


def scatter(d):
    a=start(690,"Discovery ranking did not transfer","All frozen candidates and comparison control | raw price R per closed trade")

    def x_pos(v):
        return scale(v,-50,200,120,1020)

    def y_pos(v):
        return scale(v,-350,150,552,114)

    for v in [-50,0,50,100,150,200]:
        x=x_pos(v)
        a.extend([line(x,114,x,552),text_el(x,581,fmt(v,3),18,SUB,400,"middle")])
    for v in [-350,-250,-150,-50,0,50,150]:
        y=y_pos(v)
        a.extend([line(120,y,1020,y),text_el(105,y+6,fmt(v,3),18,SUB,400,"end")])
    a.extend([line(x_pos(0),114,x_pos(0),552,INK,2),line(120,y_pos(0),1020,y_pos(0),INK,2),
              line(x_pos(-50),y_pos(-50),x_pos(150),y_pos(150),"#9aa9b4",2)])
    for r in d["oos"]["pairs"]:
        x=r["discovery_total_micro_R"]//(r["discovery_trades"]*1000)
        y=r["oos_total_micro_R"]//(r["oos_trades"]*1000)
        if not (-50<=x<=200 and -350<=y<=150):
            raise ValueError("Scatter domain")
        stressed=r["oos_total_micro_R"]>50000*r["oos_trades"]
        primary=r["role"]=="PRIMARY"
        eligible=r["inference_eligible"]
        c=BLUE if primary else TEAL if stressed else "#899aa4" if eligible else "#ffffff"
        a.append(circle(x_pos(x),y_pos(y),10 if primary else 6,c,INK if primary else "none" if eligible else "#899aa4",2 if primary else 1))
    a.extend([text_el(572,618,"Discovery mean R/trade",22,INK,600,"middle"),
              text_el(34,103,"Later mean R/trade",18,SUB),circle(45,649,6,BLUE,INK),
              text_el(60,656,"Primary",18,SUB),circle(210,649,6,TEAL),
              text_el(225,656,"Positive after debit",18,SUB),circle(452,649,6,"#ffffff","#899aa4"),
              text_el(467,656,"Inference-ineligible",18,SUB),text_el(1080,656,"Diagonal = unchanged",18,SUB,400,"end")])
    return end(a)


def bars(title,subtitle,rows,lo,hi,ticks,digits,series,foot,unit=""):
    h=146+len(rows)*72+70
    a=start(h,title,subtitle)
    lx=35
    for name,color in series:
        a.extend([rect(lx,99,20,17,color),text_el(lx+29,113,name,18,SUB)])
        lx+=len(name)*10+70

    def x_pos(v):
        return scale(v,lo,hi,320,947)

    x0=x_pos(0)
    for v in ticks:
        x=x_pos(v)
        a.extend([line(x,137,x,138+len(rows)*72,INK if v==0 else GRID,2 if v==0 else 1),
                  text_el(x,134,fmt(v,digits)+unit,16,SUB,400,"middle")])
    for i,(label,*vals) in enumerate(rows):
        y=158+i*72
        a.append(text_el(34,y+18,label,21,INK,600))
        for j,v in enumerate(vals):
            x=x_pos(v)
            a.extend([rect(min(x,x0),y+j*24,max(1,abs(x-x0)),17,series[j][1]),
                      text_el(1084,y+j*24+15,fmt(v,digits,True)+unit,19,INK,500,"end")])
        a.append(line(34,y+53,1084,y+53,GRID))
    a.append(text_el(34,h-20,foot,17,SUB))
    return end(a)


def forest(d):
    a=start(596,"Did ordinary market behaviour change?","60-minute later test minus discovery | opening-range widths | exploratory date-block intervals")

    def x_pos(v):
        return scale(v,-18000,12000,375,1050)

    for v in [-18000,-12000,-6000,0,6000,12000]:
        x=x_pos(v)
        a.extend([line(x,119,x,520,INK if v==0 else GRID,2 if v==0 else 1),
                  text_el(x,110,fmt(v,5,True),17,SUB,400,"middle")])
    for i,(name,estimate,lo,hi,dn,on) in enumerate(d["benchmark_60min"]):
        y,c=151+i*76,TEAL if i==4 else BLUE
        a.extend([text_el(34,y,name,20,INK,600),text_el(34,y+23,f"n = {dn} / {on}",16,SUB),
                  line(x_pos(lo),y+4,x_pos(hi),y+4,c,4),line(x_pos(lo),y-4,x_pos(lo),y+12,c,2),
                  line(x_pos(hi),y-4,x_pos(hi),y+12,c,2),circle(x_pos(estimate),y+4,8,c),
                  text_el(x_pos(estimate),y+34,fmt(estimate,5,True),17,c,600,"middle")])
    a.append(text_el(34,566,"Paired dates condition on fills; actual entry times differ from the fixed 10:45 clock.",17,SUB))
    return end(a)


def cal(d):
    a=start(760,"The prospective method did not qualify","V002 synthetic validation only | supported paths | joint events across registered shifts")

    def x_pos(v):
        return scale(v,0,15000,320,735)

    def c_pos(v):
        return scale(v,60000,100000,820,1060)

    a.extend([text_el(320,110,"False positives (%)",19,INK,600),text_el(820,110,"All-shift coverage (%)",19,INK,600)])
    for v in [0,5000,10000,15000]:
        a.extend([line(x_pos(v),135,x_pos(v),674),text_el(x_pos(v),130,fmt(v,3),16,SUB,400,"middle")])
    for v in [60000,80000,100000]:
        a.extend([line(c_pos(v),135,c_pos(v),674),text_el(c_pos(v),130,fmt(v,3),16,SUB,400,"middle")])
    a.extend([line(x_pos(1000),135,x_pos(1000),674,ORANGE,3),line(c_pos(95000),135,c_pos(95000),674,ORANGE,3)])
    for i,(name,reject,miss,n) in enumerate(d["calibration"]):
        y=149+i*52
        fp,cover=round_div(reject*100000,n),round_div((n-miss)*100000,n)
        c=ORANGE if i==9 else BLUE
        a.extend([text_el(34,y+21,name,20,INK,700 if i==9 else 400),
                  rect(x_pos(0),y+3,max(1,x_pos(fp)-x_pos(0)),21,c),
                  text_el(785,y+20,fmt(fp,3),17,INK,500,"end"),
                  circle(c_pos(cover),y+14,7,c),text_el(1085,y+39,fmt(cover,3),16,SUB,400,"end")])
    a.extend([text_el(34,716,"Reference lines: 1% maximum false positives; 95% minimum all-shift interval coverage.",18,SUB),
              text_el(34,742,"The long-regime challenge fails both. These are synthetic errors, not US500 market evidence.",17,SUB)])
    return end(a)


def build(d):
    validate(d)
    p=d["primary_payoff"]
    frequency, winner, loser=(p[key] for key in ("frequency_component_micro_R","winner_size_component_micro_R","loser_size_component_micro_R"))
    return {
        "us500-timing-surface.svg":heat(d),
        "us500-timing-transfer.svg":scatter(d),
        "us500-timing-annual.svg":bars("The primary candidate across calendar years","09:45 NY OR60 LONG | totals by signal-origin cohort",
            [(f'{y}{"*" if y in (2020,2023,2026) else ""} | n={n}',round_div(r,10000),round_div(s,10000))
             for y,n,_,r,s in d["primary_annual"]],
            -1000,4000,[-1000,0,1000,2000,3000,4000],2,[("Raw quote-side R",BLUE),("After 0.05R / trade",TEAL)],
            "* Partial origin years: 2020 begins February; 2023 ends November; 2026 ends September."),
        "us500-timing-decomposition.svg":bars("Why recorded expectancy fell","Symmetric arithmetic decomposition | change in raw R per trade",
            [("Win/loss frequency",frequency),("Average winning size",winner),("Average loss magnitude",loser),("Total change",frequency+winner+loser)],
            -160000,20000,[-150000,-100000,-50000,0],6,[("Contribution (R/trade)",BLUE)],"Descriptive attribution, not a causal or independently significant structural break."),
        "us500-timing-passage.svg":bars("Target conversion after the initial move","Original held paths | first +0.25R or -0.25R milestone",
            [(r["state"],round_div(r["discovery_targets"]*10000,r["discovery_count"]),round_div(r["oos_targets"]*10000,r["oos_count"]))
             for r in d["first_passage"]],0,6500,[0,2000,4000,6000],2,[("Discovery",BLUE),("Later history",ORANGE)],
            "Rates use the number of original paths in each first-state group; both change intervals include zero.","%"),
        "us500-timing-benchmark.svg":forest(d),
        "us500-timing-calibration.svg":cal(d),
    }


if __name__ == "__main__":
    root=Path(__file__).resolve().parents[1]
    data=json.loads((root/"data/us500-timing-public.json").read_text(encoding="utf-8"))
    for name,svg in build(data).items():
        (root/"figures"/name).write_bytes(svg.encode("utf-8"))

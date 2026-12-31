"""Rebuild Exhibit 5 and its data. See Ulixa-first-line.md for the source trail."""
from csv import writer
from decimal import Decimal as D
from pathlib import Path
from xml.sax.saxutils import escape
import sys

ROOT = Path(__file__).resolve().parent
# Study, treatment, measure, visit, active baseline, placebo baseline,
# reported quantity, active result, placebo result, modeled advantage (if available).
DATA = [
    ("Gironell 1999","Propranolol","TCRS part 3","2 weeks","10.69","11.13","endpoint","5.50","10.06","4.50"),
    ("Gunal 2000","Primidone","Functional score","4 weeks","8.00","8.00","endpoint","5.17","7.80",""),
    ("Essential3 Study 1","Ulixacaltamide","mADL11","Day 56","18.5","18.4","change","-4.3","-1.7","2.57"),
    ("Essential3 Study 1","Ulixacaltamide","mADL11","Mean of days 77 and 84","18.5","18.4","change","-3.4","-1.9",""),
]
def rates(row):
    _,_,_,_,a,p,kind,x,y,adjusted = row
    a,p,x,y = map(D,(a,p,x,y))
    assert a > 0 and p > 0 and kind in ("endpoint","change")
    da,dp = (a-x,p-y) if kind == "endpoint" else (-x,-y)
    active,placebo = 100*da/a,100*dp/p
    return (da,dp,active,placebo,active-placebo,100*(da-dp)/a,
            100*D(adjusted)/a if adjusted else None)

def write_data(results):
    with (ROOT/'Exhibit-05.csv').open('w',newline='',encoding='utf-8') as f:
        out = writer(f,lineterminator='\n')
        out.writerow('study drug outcome time active_baseline placebo_baseline input_type active_input placebo_input reported_model_advantage_pts active_improvement_pts placebo_improvement_pts active_pct placebo_pct gap_pp gap_pts_as_pct_active_baseline model_advantage_pct_active_baseline'.split())
        for row,calc in zip(DATA,results):
            out.writerow([*row,*[f'{v:.6f}' if v is not None else '' for v in calc]])

def draw(results):
    ink,muted,red,slate,rule = '#1d2735','#526373','#790d23','#486477','#dce3e7'
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="788" viewBox="0 0 1200 788" role="img" aria-labelledby="title desc">',
           '<title id="title">How much did daily function scores improve?</title>',
           '<desc id="desc">The gap between treatment and placebo as a share of baseline was 38.9 percentage points for propranolol, 32.9 for primidone, and 14.0 then 8.1 for ulixacaltamide. These studies used different measures and cannot establish a drug ranking.</desc>',
           '<rect width="1200" height="788" fill="#ffffff"/>',
           '<g font-family="Helvetica">']
    def text(x,y,s,size=19,c=ink,bold=False,align="start"):
        weight='bold' if bold else 'normal'
        svg.append(f'<text font-family="sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{align}" font-weight="{weight}">{escape(s)}</text>')
    def line(x,y,x2,y2,c=rule,w=1):
        svg.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="{c}" stroke-width="{w}" fill="none"/>')
    def dot(x,y,c,solid):
        fill=c if solid else 'white'
        svg.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{fill}" stroke="{c}" stroke-width="3"/>')
    text(36,40,'EXHIBIT  5      /      PRAX      •      ESSENTIAL TREMOR',17,red,True)
    text(36,92,'How much did daily function scores improve?',42,ink,True)
    text(36,132,'Mean score improvement as a share of each group’s baseline. Larger values indicate greater improvement.',21,muted)
    line(36,156,1164,156)
    text(36,192,'STUDY AND VISIT',16,muted,True)
    dot(409,186,ink,False)
    text(430,193,'Placebo',20)
    dot(559,186,ink,True)
    text(580,193,'Active drug',20)
    text(1162,192,'GAP (PP)',16,muted,True,'end')
    def pos(p):
        return round(400+float(p)*11.8,2)
    for p in range(0,51,10):
        x=pos(p)
        text(x,233,f'{p}%',17,muted,False,'middle')
        line(x,248,x,621,rule,1.2)
    line(36,430,1164,430,rule,2)
    rows = [
        ('Propranolol  /  2 weeks','TCRS part 3  ·  n = 16',287),
        ('Primidone  /  4 weeks','Functional score  ·  n = 19',380),
        ('Ulixa  /  Week 8','mADL11  ·  Day 56',485),
        ('Ulixa  /  Week 12','mADL11  ·  mean of Days 77 and 84',578),
    ]
    for i,((label,detail,y),r) in enumerate(zip(rows,results)):
        c=slate if i<2 else red
        a,p,gap=r[2:5]
        text(36,y-3,label,24,c,True)
        text(36,y+24,detail,17,muted)
        line(pos(p),y,pos(a),y,c,4)
        dot(pos(p),y,c,False)
        dot(pos(a),y,c,True)
        for x in (pos(p)-86, pos(a)+13):
            svg.append(f'<rect x="{x}" y="{y-15}" width="73" height="30" fill="#ffffff"/>')
        text(pos(p)-17,y+7,f'{p:.1f}%',20,ink,False,'end')
        text(pos(a)+17,y+7,f'{a:.1f}%',20,c,True)
        text(1162,y+10,f'{gap:.1f}',32,c,True,'end')
    line(36,635,1164,635)
    text(36,666,'Different scales, durations and trial designs limit comparisons across drugs.',21,ink,True)
    text(36,695,'The two older studies used crossover designs. Essential3 analyzed 199 on ulixa and 233 on placebo in parallel.',18,muted)
    text(36,720,'Gaps use unrounded values and are in percentage points. A second disability measure for propranolol was nonsignificant (p = 0.11).',17,muted)
    text(36,761,'Sources   Gironell et al. (1999), Table 1    /    Gunal et al. (2000), Table 1    /    Praxis, October 2025 Form 8-K and MDS 2026',16,muted)
    svg.append('</g></svg>')
    (ROOT/'Exhibit-05.svg').write_text('\n'.join(svg)+'\n',encoding='utf-8')

if __name__ == '__main__':
    values = list(map(rates,DATA))
    assert [f'{v[4]:.1f}' for v in values] == ['38.9','32.9','14.0','8.1']
    assert [f'{v[6]:.1f}' for v in values if v[6] is not None] == ['42.1','13.9']
    write_data(values)
    draw(values)
    if '--png' in sys.argv:
        import fitz  # optional PyMuPDF
        with fitz.open(str(ROOT/'Exhibit-05.svg')) as doc:
            doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(str(ROOT/'Exhibit-05.png'))

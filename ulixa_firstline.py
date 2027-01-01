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
    ("Essential3 Study 1","Ulixacaltamide","CGI-S","Day 56","","","change","-0.41","-0.12","0.29"),
]
SCALES = {"TCRS part 3":(0,28), "Functional score":(0,11), "mADL11":(0,33), "CGI-S":(1,7)}

def rates(row):
    _,_,_,_,a,p,kind,x,y,adjusted = row
    low,high = SCALES[row[2]]
    x,y = D(x),D(y)
    assert kind in ("endpoint","change") and high > low
    assert bool(a) == bool(p)
    a,p = (D(a),D(p)) if a else (None,None)
    da,dp = (a-x,p-y) if kind == "endpoint" else (-x,-y)
    active,placebo = (100*da/a,100*dp/p) if a else (None,None)
    gap = active-placebo if a else None
    return (da,dp,active,placebo,gap,100*(da-dp)/a if a else None,
            100*D(adjusted)/a if adjusted and a else None,
            low,high,da-dp,100*(da-dp)/(high-low))

def write_data(results):
    with (ROOT/'Exhibit-05.csv').open('w',newline='',encoding='utf-8') as f:
        out = writer(f,lineterminator='\n')
        out.writerow('study drug outcome time active_baseline placebo_baseline input_type active_input placebo_input reported_model_advantage_pts active_improvement_pts placebo_improvement_pts active_pct placebo_pct gap_pp gap_pts_as_pct_active_baseline model_advantage_pct_active_baseline scale_min scale_max net_points net_pct_scale_range'.split())
        for row,calc in zip(DATA,results):
            out.writerow([*row,*[f'{v:.6f}' if v is not None else '' for v in calc]])

def draw(results):
    ink,muted,red,slate,rule = '#1d2735','#526373','#790d23','#486477','#dce3e7'
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="788" viewBox="0 0 1200 788" role="img" aria-labelledby="title desc">',
           '<title id="title">How much did scores improve over placebo?</title>',
           '<desc id="desc">Net score improvements as shares of scale range and as gaps in percent improvement from baseline. Only the scale range is available for clinician-rated severity.</desc>',
           '<rect width="1200" height="788" fill="#ffffff"/>',
           '<g font-family="Helvetica">']
    def text(x,y,s,size=19,c=ink,bold=False,align="start"):
        weight='bold' if bold else 'normal'
        svg.append(f'<text font-family="sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{align}" font-weight="{weight}">{escape(s)}</text>')
    def line(x,y,x2,y2,c=rule,w=1):
        svg.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="{c}" stroke-width="{w}" fill="none"/>')
    text(36,39,'EXHIBIT  5      /      PRAX      •      ESSENTIAL TREMOR',17,red,True)
    text(36,92,'How much did scores improve over placebo?',42,ink,True)
    text(36,130,'In Essential3, the mADL11 gap narrowed between Week 8 and Week 12 under both calculations.',22,muted)
    line(36,156,1164,156)
    text(36,195,'Treatment and visit',22,ink,True)
    text(36,222,'Measure and scoring range',17,muted)
    text(345,195,'% of possible scale range',23,ink,True)
    text(345,222,'Net point improvement ÷ scale width',17,muted)
    text(765,195,'Improvement from baseline',23,ink,True)
    text(765,222,'Active % minus placebo % (percentage points)',17,muted)
    for x0,unit in [(345,'%'),(765,'')]:
        for tick in range(0,41,10):
            x=x0+tick*7.35
            text(x,258,f'{tick}{unit}',16,muted,False,'middle')
            line(x,270,x,619 if x0==345 else 538,rule,1.2)
    line(36,399,1164,399,rule)
    line(36,541,1164,541,rule)
    rows = [
        ('Propranolol  /  2 weeks','TCRS part 3',298),
        ('Primidone  /  4 weeks','Functional score',365),
        ('Ulixa  /  Week 8','mADL11',435),
        ('Ulixa  /  Week 12','mADL11',505),
        ('Ulixa  /  Week 8','CGI-S severity',581),
    ]
    assert len(rows)==len(results)
    for i,((label,detail,y),r) in enumerate(zip(rows,results)):
        c=slate if i<2 else red
        text(36,y-1,label,22,c,True)
        text(36,y+22,f'{detail}  ·  {r[7]}–{r[8]}',17,muted)
        for x0,value,unit,end in [(345,r[10],'%',725),(765,r[4],' pp',1164)]:
            if value is None:
                text(x0,y+7,'Baseline score unavailable',19,muted)
                continue
            assert 0 <= value <= 40
            width=round(float(value)*7.35,2)
            svg.append(f'<rect x="{x0}" y="{y-11}" width="{width}" height="22" fill="{c}"/>')
            text(end,y+8,f'{value:.1f}{unit}',22,c,True,'end')
    line(36,636,1164,636)
    text(36,669,'Different outcomes, durations and trial designs limit comparisons across drugs.',21,ink,True)
    text(36,699,'Crossover trials analyzed 16 people for propranolol and 19 for primidone. Essential3 analyzed 199 on ulixa and 233 on placebo.',17,muted)
    text(36,725,'Week 12 averages Days 77 and 84. A separate disability measure for propranolol did not reach significance (p = 0.11).',17,muted)
    text(36,761,'Sources   Gironell (1999)   /   Gunal (2000)   /   BMJ Clinical Evidence   /   Praxis 8-K and MDS 2026   /   NCT06087276',16,muted)
    svg.append('</g></svg>')
    (ROOT/'Exhibit-05.svg').write_text('\n'.join(svg)+'\n',encoding='utf-8')

if __name__ == '__main__':
    values = list(map(rates,DATA))
    assert [f'{v[4]:.1f}' for v in values if v[4] is not None] == ['38.9','32.9','14.0','8.1']
    assert [f'{v[6]:.1f}' for v in values if v[6] is not None] == ['42.1','13.9']
    assert [f'{v[10]:.1f}' for v in values] == ['14.7','23.9','7.9','4.5','4.8']
    assert values[-1][2:7] == (None,)*5
    write_data(values)
    draw(values)
    if '--png' in sys.argv:
        import fitz  # optional PyMuPDF
        with fitz.open(str(ROOT/'Exhibit-05.svg')) as doc:
            doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(str(ROOT/'Exhibit-05.png'))

"""Rebuild Figure 1 with Python 3 and PyMuPDF from the two CSV files."""
from datetime import date
import csv
from pathlib import Path
from statistics import median
from xml.sax.saxutils import escape
import fitz
root=Path(__file__).resolve().parent
def rows(key):
    with (root/f'Exhibit-01-{key}.csv').open(encoding='utf8') as f:
        return list(csv.DictReader(f))
data=rows("prices")
prices={r['date']:float(r['close_usd']) for r in data}
assert list(prices)==sorted(prices) and len(prices)==len(data)==389
brokers=rows("brokers")
mid=median((int(r['plot_pct'])+int(r['upper_pct'] or r['plot_pct']))/2 for r in brokers[:-1])
our=int(brokers[-1]['plot_pct'])
start,end='2023-12-29','2026-12-31'
before,after='2025-10-15','2025-10-17'
gain=prices[after]-prices[before]
share=100*gain/(prices[end]-prices[start])
jump=100*gain/prices[before]
assert (round(share,1),round(jump),mid,our)==(43.9,231,85,40)
ink='#172939'; red='#84132C'; slate='#4D687B'; muted='#516475'; rule='#D7E0E5'; white='#FFFFFF'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="882" viewBox="0 0 1540 882" role="img" aria-labelledby="title desc">',
'<title id="title">Wall Street Has Already Declared Victory</title>',
'<desc id="desc">PRAX moved from $57.35 to $189.99 in two sessions. Eight selected broker estimates have a median of 85% against 40% in our model.</desc>']
def txt(x,y,s,size=20,c=ink,b=False,a='start'):
    w='bold' if b else 'normal'
    svg.append(f'<text font-family="sans-serif" font-size="{size}" font-weight="{w}" x="{x}" y="{y}" text-anchor="{a}" fill="{c}">{escape(str(s))}</text>')
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def path(pts,c,w=1,fill='none'):
    d='M'+' L'.join(f'{x:.2f},{y:.2f}' for x,y in pts)
    svg.append(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
def dot(x,y,r,c):
    svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="white" stroke-width="2" fill="{c}"/>')
def line(x,y,u,v,c=rule,w=1):
    path([(x,y),(u,v)],c,w)
rect(0,0,1540,882,white)
rect(42,32,8,23,red)
txt(63,51,'FIGURE  1     /     PRAX     •     INVESTMENT SETUP',18,red,True)
txt(1497,51,'31 DEC 2026     /     NASDAQ: PRAX',17,muted,True,'end')
txt(42,117,'Wall Street Has Already Declared Victory',52,ink,True)
txt(44,162,f'The median ulixa approval estimate across eight broker reports is {mid:.0f}%, {mid-our:.0f} percentage points above our model.',25,muted)
line(42,191,1498,191,ink,2)
line(946,219,946,693,rule,1.5)
txt(43,238,'PRAX share price',28,ink,True)
txt(620,238,f'Last close   ${prices[end]:.2f}',21,slate,True,'end')
txt(977,238,'Ulixa approval estimates',28,ink,True)
txt(1498,238,'NOV–DEC 2026',15,muted,True,'end')
def x(d):
    return 106+795*(date.fromisoformat(d)-date.fromisoformat(start)).days/(date.fromisoformat(end)-date.fromisoformat(start)).days
def y(p):return 640-.87*p
def xy(d):return x(d),y(prices[d])
pts=[xy(d) for d in prices]
path(pts+[(901,640),(106,640)],'none',0,'#EEF3F6')
for p in range(0,401,100):
    line(106,y(p),901,y(p),rule,1.3)
    txt(92,y(p)+6,f'${p}',18,muted,False,'end')
for d,l in [('2024-01-01','Jan ’24'),('2024-07-01','Jul ’24'),('2025-01-01','Jan ’25'),('2025-07-01','Jul ’25'),('2026-01-01','Jan ’26'),('2026-07-01','Jul ’26'),('2026-12-31','Dec ’26')]:
    line(x(d),641,x(d),648,muted)
    txt(x(d),674,l,17,muted,False,'middle')
rect(120,301,349,210,white)
path(pts,slate,2.8)
path([xy(d) for d in prices if before<=d<=after],red,5)
for d in [before,after,end]:dot(*xy(d),6,red)
txt(135,335,'OCT 16–17, 2025   /   ESSENTIAL3',17,red,True)
txt(132,399,f'+{jump:.0f}%',62,red,True)
txt(135,435,'in two trading sessions',24,ink,True)
txt(135,469,'$57.35 to $189.99 after ulixa results',20,ink)
txt(135,499,f'{share:.1f}% of the three-year dollar gain',20,ink,True)

path([(424,416),(515,416),(x(after)-6,y(prices[after])-2)],red,1.6)
# Labels follow the dates of the share-price observations.
def mark(d,u,v,lab,cap,side,lead):
    xx,yy=xy(d)
    path([(xx,yy),(xx,lead[1]),lead],muted,1.2)
    dot(xx,yy,5.5,ink)
    txt(u,v,lab,15,muted,True,side)
    txt(u,v+23,cap,17,ink,True,side)
mark('2025-02-28',436,550,'FEB 2025','Futility call','start',(429,558))
mark('2025-12-05',593,313,'DEC 2025','EMBOLD positive','end',(601,321))
mark('2026-06-02',765,483,'JUN 2026','POWER1 miss','start',(759,490))
mark('2026-12-16',879,248,'DEC 2026','Relutrigine CRL','end',(886,256))
x0=1160
for tick in [0,25,50,75,100]:
    xx=x0+tick*2.44
    txt(xx,280,f'{tick}%',16,muted,False,'middle')
    line(xx,291,xx,624,rule)
for i,r in enumerate(brokers):
    ours=i==8
    yy=315+41*i+(28 if ours else 0)
    if ours:rect(964,640,544,62,'#F9EEF1')
    c=red if ours else slate
    txt(977,yy+7,r['name'],20,red if ours else ink,ours)
    w=int(r['plot_pct'])*2.44
    rect(x0,yy-9,244,18,'#EAF0F3' if not ours else '#E8D9DE')
    rect(x0,yy-9,w,18,c)
    if r['upper_pct']:rect(x0+w,yy-9,int(r['upper_pct'])*2.44-w,18,'#9CB0BF')
    txt(1497,yy+7,r['display'],21,c,True,'end')
line(42,724,1498,724,ink,1.6)
txt(44,765,'NEXT CATALYST',17,red,True)
txt(224,765,'January 29, 2027',24,ink,True)
txt(455,765,'FDA target action date for ulixacaltamide in essential tremor',22,ink)
line(42,790,1498,790)
txt(44,822,'PRAX closes in USD. Digrin month-ends through June 2025, then ChartExchange daily from July 15, 2025. Event timing alone cannot establish causation.',17,muted)
txt(44,852,'Approval estimates from selected Nov–Dec 2026 broker excerpts. Original notes pending verification. Jefferies range shown in two shades.',17,muted)
svg.append('</svg>')
out=root/'Exhibit-01.svg'
out.write_text('\n'.join(svg)+'\n',encoding='utf8')
with fitz.open(str(out)) as doc:
    doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).save(str(root/'Exhibit-01.png'))

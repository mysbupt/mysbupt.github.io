"""Generate the approved v6 LMF logo: equal spacing, four-dot F bars."""
from pathlib import Path
from math import ceil,hypot,sqrt
ROOT=Path(__file__).resolve().parents[1]/"assets/img"
valley=16+sqrt(72**2-48**2)
segments=[
 ((16,16),(16,112)),((16,112),(88,112)),((88,112),(88,16)),
 ((88,16),(136,valley)),((136,valley),(184,16)),((184,16),(184,112)),
 ((184,16),(256,16)),((184,64),(256,64)),
]
points=set()
for a,b in segments:
 n=round(hypot(b[0]-a[0],b[1]-a[1])/24)
 for i in range(n+1):
  points.add((round(a[0]+(b[0]-a[0])*i/n,6),round(a[1]+(b[1]-a[1])*i/n,6)))
def svg(color,bg=None,icon=False):
 view='0 0 272 132' if not icon else '0 -70 272 272'
 rect=f'<rect x="0" y="0" width="272" height="132" rx="0" fill="{bg}"/>' if bg else ''
 dots=''.join(f'<circle cx="{x}" cy="{y}" r="6.2"/>' for x,y in sorted(points))
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" role="img" aria-label="LMF"><title>LMF — Lab for Multimodality and Forecasting</title>{rect}<g fill="{color}">{dots}</g></svg>\n'
for name,color,bg,icon in [
 ('lmf-logo.svg','#147db3',None,False),
 ('lmf-logo-light.svg','#ffffff',None,False),
 ('lmf-blue-on-white.svg','#147db3','#ffffff',False),
 ('lmf-white-on-blue.svg','#ffffff','#147db3',False),
 ('favicon.svg','#147db3',None,True),
]:
 (ROOT/name).write_text(svg(color,bg,icon))
print(f'Created five SVG variants, {len(points)} dots per logo.')

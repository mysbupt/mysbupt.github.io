"""Generate the approved mixed-shape, warm-color LMF identity."""
from pathlib import Path
from math import hypot,sqrt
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
 for i in range(n+1):points.add((round(a[0]+(b[0]-a[0])*i/n,6),round(a[1]+(b[1]-a[1])*i/n,6)))
NAVY='#173B52';TEAL='#278C88';APRICOT='#E9AF75'
def mark(x,y,theme):
 warm=(x,y) in [(16,112),(88,112),(184,16)]
 if x==256:
  kind='slant'
 elif x==16:
  kind='round' if y in [40,88] else 'square'
 elif y==112:
  kind='round' if x in [40,88] else 'square'
 elif 88<x<184:
  kind='round' if abs(x-136)<.01 else ('slant' if x>136 else 'square')
 elif x==88:
  kind='round' if y in [40,88] else 'square'
 else:
  kind='round' if y in [40,88] else 'square'
 if warm:kind='round'
 color=NAVY if (x<88 or (x==88 and y>=64)) else TEAL
 if x>=184 and (y==112 or x==256):color=NAVY
 if warm:color=APRICOT
 if theme=='dark' and color==NAVY:color='#E8F0F3'
 if theme=='dark' and color==TEAL:color='#78C8BC'
 if theme=='blue':color=NAVY
 if theme=='white':color='#FFFFFF'
 if kind=='round':shape=f'<circle cx="{x}" cy="{y}" r="6.8"/>'
 elif kind=='square':shape=f'<rect x="{x-6.6}" y="{y-6.6}" width="13.2" height="13.2" rx="3.1"/>'
 else:shape=f'<path d="M{x-3.2},{y-6.6}h13.2l-6.4,13.2h-13.2Z"/>'
 return f'<g fill="{color}">{shape}</g>'
def svg(theme,icon=False):
 vb='0 -70 272 272' if icon else '0 0 272 132'
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="LMF"><title>LMF — Lab for Multimodality and Forecasting</title>'+''.join(mark(x,y,theme) for x,y in sorted(points))+'</svg>\n'
for name,theme,icon in [('lmf-logo.svg','light',False),('lmf-logo-light.svg','dark',False),('lmf-monochrome-blue.svg','blue',False),('lmf-monochrome-white.svg','white',False),('favicon.svg','blue',True)]:
 (ROOT/name).write_text(svg(theme,icon))
print(f'Created 5 logo variants using {len(points)} equal-spaced nodes.')

(ROOT/'lmf-blue-on-white.svg').write_text(svg('blue').replace('<title>', '<rect width="272" height="132" fill="#fff"/><title>', 1))
(ROOT/'lmf-white-on-blue.svg').write_text(svg('white').replace('<title>', '<rect width="272" height="132" fill="#173B52"/><title>', 1))

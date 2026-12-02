#!/usr/bin/env python3
"""Generate the connected LMF dot-matrix wordmark as resolution-independent SVG."""
from pathlib import Path
from math import hypot
ROOT = Path(__file__).resolve().parents[1]
# Distinct letterforms connected by the L foot and the M/F shoulder.
segments = [
 ((2,2),(2,15)), ((2,15),(12,15)),
 ((12,15),(12,2)), ((12,2),(19,10)), ((19,10),(26,2)), ((26,2),(26,15)),
 ((26,2),(40,2)), ((26,8),(39,8)),
]
def distance(x,y,a,b):
 dx,dy=b[0]-a[0],b[1]-a[1]
 t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy)))
 return hypot(x-a[0]-t*dx,y-a[1]-t*dy)
def logo(light=False,icon=False):
 dots=[]
 for y in range(18):
  for x in range(43):
   if min(distance(x+.5,y+.5,a,b) for a,b in segments) <= .95:
    colors = ['#74d8ee','#58c6eb','#a0e9f3'] if light else ['#087ba7','#2675ae','#0899bc']
    fill=colors[(x*7+y*11)%3]
    dots.append(f'<circle cx="{x*8+4}" cy="{y*8+4}" r="2.65" fill="{fill}"/>')
 group=''.join(dots)
 if icon:
  return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#03192a"/><g transform="translate(3 18) scale(.169)">'+group+'</g></svg>\n'
 return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 344 144" role="img" aria-labelledby="title"><title id="title">LMF — Lab for Multimodality and Forecasting</title>'+group+'</svg>\n'
for name,light,icon in [('lmf-logo.svg',False,False),('lmf-logo-light.svg',True,False),('favicon.svg',True,True)]:
 (ROOT/'assets/img'/name).write_text(logo(light,icon))

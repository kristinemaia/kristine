#!/usr/bin/env python3
"""Rama pentru camera mică la streamurile de gătit (PNG transparent 1920x1080, se pune în OBS PESTE camera mică).
Camera mică stă fix la X 44, Y 196, 512 x 288.  Rulezi: python3 brand/twitch/build_cam2_frame.py"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_stream_videos as B
X, Y, W, H = 44, 196, 512, 288
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'overlay', 'rama-camera-2.png')
# gaură rotunjită + ramă; umbra e mascată ca să nu cadă peste imaginea camerei
html = f'''<div class="s"><svg width="1920" height="1080" style="position:absolute;inset:0">
<defs><mask id="m"><rect width="1920" height="1080" fill="#fff"/><rect x="{X+2}" y="{Y+2}" width="{W-4}" height="{H-4}" rx="18" fill="#000"/></mask>
<filter id="b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter></defs>
<g mask="url(#m)"><rect x="{X-12}" y="{Y-4}" width="{W+24}" height="{H+24}" rx="30" fill="#000" opacity=".45" filter="url(#b)"/>
<rect x="{X-12}" y="{Y-12}" width="{W+24}" height="{H+24}" rx="28" fill="#FFF9F6"/>
<rect x="{X-1}" y="{Y-1}" width="{W+2}" height="{H+2}" rx="21" fill="#B4532A"/></g></svg>
<span class="pill" style="position:absolute;left:{X+14}px;top:{Y+H-50}px;background:#B4532A;color:#fff;font-size:19px;letter-spacing:.06em;padding:7px 16px">KITCHEN CAM</span></div>'''

# varianta de Crăciun: ghirlandă cu luminițe, globuri și căciulă de Moș
def craciun():
    r = random.Random(24); g = []
    x0, x1 = X - 12, X + W + 12
    def gy(x): return Y - 5 + 5 * math.sin((x - x0) / (x1 - x0) * math.pi * 4)
    for col, ln in (('#14532D', 17), ('#1F7A3F', 15), ('#3FA35C', 11)):
        for i in range(330):
            x = x0 + (x1 - x0) * i / 329; a = r.uniform(0, 2 * math.pi); l = ln * r.uniform(.6, 1)
            g.append(f'<line x1="{x:.1f}" y1="{gy(x):.1f}" x2="{x+l*math.cos(a):.1f}" y2="{gy(x)+l*.8*math.sin(a):.1f}" stroke="{col}" stroke-width="2.4" stroke-linecap="round"/>')
    for i in range(12):
        x = x0 + 22 + i * (x1 - x0 - 44) / 11; y = gy(x) + (5 if i % 2 else -3); c = ('#FFD76A', '#FF6B5E', '#FFF3D0')[i % 3]
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{c}" opacity=".45" filter="url(#g)"/><circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{c}"/>')
    for x, d, c, k in ((x0+4, 30, '#C62828', 12), (x0+27, 21, '#E0A526', 9), (x1-5, 34, '#C62828', 12), (x1-27, 22, '#E0A526', 9)):
        y = gy(x) + d
        g.append(f'<line x1="{x}" y1="{gy(x):.1f}" x2="{x}" y2="{y-k:.1f}" stroke="#E0A526" stroke-width="2"/><rect x="{x-3}" y="{y-k-4:.1f}" width="6" height="6" rx="1" fill="#F2D27A"/>'
                 f'<circle cx="{x}" cy="{y:.1f}" r="{k}" fill="{c}"/><circle cx="{x-k*.35:.1f}" cy="{y-k*.35:.1f}" r="{k*.25:.1f}" fill="#fff" opacity=".7"/>')
    hat = (f'<g transform="translate({x1-52} {Y-14}) rotate(14)"><path d="M-44 0 C-38 -44 -8 -74 34 -66 C58 -60 66 -36 62 -16 C54 -34 44 -40 34 -38 C40 -24 43 -12 44 0 Z" fill="#C62828"/>'
           '<path d="M34 -38 C24 -44 14 -42 6 -34" fill="none" stroke="#8E1B1B" stroke-width="3" stroke-linecap="round"/>'
           '<rect x="-52" y="-9" width="104" height="22" rx="11" fill="#fff" stroke="#E3E3EA" stroke-width="1.5"/><circle cx="62" cy="-12" r="12" fill="#fff" stroke="#E3E3EA" stroke-width="1.5"/></g>')
    extra = '<filter id="g" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="4"/></filter></defs>'
    h = html.replace('</defs>', extra).replace('#B4532A', '#B3262B').replace('KITCHEN CAM', "SANTA'S KITCHEN")
    return h.replace('</svg>', ''.join(g) + hat + '</svg>')
OUT2 = OUT.replace('.png', '-craciun.png')
B.render([(OUT, html), (OUT2, craciun())])
print('gata', OUT, OUT2)

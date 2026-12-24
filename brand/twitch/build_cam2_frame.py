#!/usr/bin/env python3
"""Rama pentru camera mică la streamurile de gătit (PNG transparent 1920x1080, se pune în OBS PESTE camera mică).
Camera mică stă fix la X 44, Y 196, 512 x 288.  Rulezi: python3 brand/twitch/build_cam2_frame.py"""
import os, sys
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
B.render([(OUT, html)])
print('gata', OUT)

#!/usr/bin/env python3
"""Reclama „7 days free” pentru Level Up (6 dec 2026): reel-ul cu clipurile din program + pop-up-uri (ca BF-A),
plus postarea 4:5 și story-ul 9:16. Rulezi: python3 studio/custom-program/build_trial_ad.py
-> studio/custom-program/out/trial/TRIAL-reel.mp4, TRIAL-post-4x5.png, TRIAL-story.png"""
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import build_bf_reels as bf
OUT = os.path.join(HERE, 'out', 'trial'); os.makedirs(OUT, exist_ok=True)

TAG = '<span class="tag">✨ 7 DAYS FREE</span>'
bf.CARDS.update({
    'hook': '''<div class="card" style="padding:50px 56px 54px">%s
<p style="font-size:52px;font-weight:800;margin:26px 0 0">try my training program</p>
<h1 style="font-size:190px;margin-top:14px">FREE</h1>
<p style="color:#FF5A67;font-size:46px;font-weight:800;margin:14px 0 0">for 7 days</p></div>''' % TAG,
    'top': '<div class="top">LEVEL UP · 7 DAYS FREE ✨</div>',
    'final': '''<div class="card">%s
<h1 style="font-size:200px;margin-top:36px">7 days</h1><p style="font-size:70px;font-weight:800;margin:0">free</p>
<p style="font-size:48px;font-weight:800;margin:24px 0 0">Level Up, my training program</p>
<p style="color:rgba(255,255,255,.75);font-size:38px;font-weight:600;line-height:1.4;margin:26px 0 0">Your plan from a 2-minute quiz.<br>Gym or home, step by step.<br>Then $15/month.</p>
<div style="background:#E11D2E;color:#fff;font-weight:800;font-size:44px;border-radius:999px;padding:32px;margin-top:36px">Take the quiz · link in bio</div></div>''' % TAG,
})

def build_reel(tmp):
    segs = [('picioare-hip-thrust', 1.5, 2.6), ('picioare-goblet-a', 2.0, 2.0), ('spate-lat-pulldown', 1.0, 2.0),
            ('cardio-banda', 1.0, 2.0), ('picioare-rdl', 2.0, 2.0), ('picioare-genuflexiune', 1.0, 5.0)]
    parts = []
    for i, (cid, ss, d) in enumerate(segs):
        p = os.path.join(tmp, f't{i}.mp4'); bf.seg_clip(os.path.join(bf.CLIPS, cid + '.mov'), ss, d, p, dark=(i == len(segs) - 1)); parts.append(p)
    base = os.path.join(tmp, 't.mp4'); bf.concat(parts, base)
    ev = [('hook', 0.15, 2.6, 540, 820), ('top', 2.6, 10.6, 540, 170, True),
          ('c-video', 2.75, 4.6, 540, 1500), ('c-timer', 4.75, 6.6, 540, 1500), ('c-home', 6.75, 8.6, 540, 1500), ('c-kg', 8.75, 10.6, 540, 1500),
          ('final', 10.8, 15.6, 540, 960)]
    out = os.path.join(OUT, 'TRIAL-reel.mp4'); bf.compose(base, ev, out, 15.6); return out

def build_images():
    sys.path.insert(0, os.path.join(ROOT, 'brand/lansare'))
    from build_lansare import s, render, FOTO
    card = bf.CARDS['final'].replace('class="card"', 'class="card" style="position:absolute;left:50%%;top:50%%;transform:translate(-50%%,-50%%) scale(%s)"')
    css = ('<style>.card{width:860px;background:#0e0c10;border:8px solid #E11D2E;border-radius:56px;padding:64px 56px 56px;text-align:center;color:#fff;'
           'box-shadow:0 30px 80px rgba(0,0,0,.55)}</style>')
    bg = '<img class="photo" src="%s" style="object-position:42%% 30%%;filter:brightness(.55)">' % FOTO
    render([(os.path.join(OUT, 'TRIAL-story.png'), s(css + bg + card % '1.0')),
            (os.path.join(OUT, 'TRIAL-post-4x5.png'), '<div class="s" id="s" style="height:1350px">' + css + bg + card % '0.8' + '</div>')])

if __name__ == '__main__':
    tmp = tempfile.mkdtemp()
    bf.CARD_IMG = bf.render_cards(tmp)
    r = build_reel(tmp); bf.cover(r, 1.2, r.replace('.mp4', '-coperta.jpg'))
    build_images()
    print('gata', OUT)

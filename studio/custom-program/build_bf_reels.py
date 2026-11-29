#!/usr/bin/env python3
"""Black Friday (27–30 nov 2026): două reel-uri Level Up cu pop-up-uri care „sar” peste clipuri.
BF-A: clipurile tale din program (originalele 1080 × 1920) + pop-up-uri cu ce primești → cardul roșu de final.
BF-B: aplicația (quiz → Start → greutăți) + notificări pop-up ca pe telefon → cardul roșu de final.
Fără muzică: pui un sunet în trend din TikTok / Instagram.
Rulezi: python3 studio/custom-program/build_bf_reels.py -> studio/custom-program/out/black-friday/BF-*.mp4 + coperta .jpg"""
import base64, json, os, subprocess, sys, tempfile
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'studio/montaj'))
from curat import GRADE
W, H, FPS = 1080, 1920, 30
OUT = os.path.join(HERE, 'out', 'black-friday'); os.makedirs(OUT, exist_ok=True)
CLIPS, DEMO = os.path.join(HERE, 'clips'), os.path.join(HERE, 'clips', 'demo')

# ---------- pop-up-urile (HTML → PNG transparent) ----------
CSS = """*{box-sizing:border-box}body{margin:0;background:transparent;font-family:Figtree,sans-serif}
#s{display:inline-block;padding:40px}
.card{width:860px;background:#0e0c10;border:8px solid #E11D2E;border-radius:56px;padding:64px 56px 56px;text-align:center;color:#fff;box-shadow:0 30px 80px rgba(0,0,0,.55)}
.tag{display:inline-block;background:#E11D2E;color:#fff;font-weight:800;letter-spacing:.08em;border-radius:999px;padding:12px 30px;font-size:34px}
h1{font-family:'Bricolage Grotesque',sans-serif;font-weight:800;letter-spacing:-.035em;margin:0;line-height:.95}
.chip{display:inline-flex;align-items:center;gap:22px;background:#fff;color:#0e0c10;border-radius:40px;padding:30px 44px;font-size:52px;font-weight:800;box-shadow:0 24px 60px rgba(0,0,0,.45);border:6px solid #E11D2E}
.top{display:inline-block;background:#0e0c10;color:#fff;border-radius:999px;padding:16px 34px;font-size:36px;font-weight:800;border:5px solid #E11D2E}
.notif{width:960px;background:rgba(245,245,247,.97);border-radius:46px;padding:30px 34px;display:flex;gap:26px;align-items:center;box-shadow:0 24px 60px rgba(0,0,0,.4);color:#111}
.ico{flex:none;width:108px;height:108px;border-radius:26px;background:#E11D2E;color:#fff;font:800 44px 'Bricolage Grotesque';display:flex;align-items:center;justify-content:center}
.nt{font-size:40px;font-weight:800}.nb{font-size:36px;font-weight:600;color:#333;margin-top:4px;line-height:1.25}.nw{font-size:28px;color:#777;font-weight:600}"""
FINAL = """<div class="card"><span class="tag">🖤 BLACK FRIDAY</span>
<h1 style="font-size:250px;margin-top:36px">$10<span style="font-size:70px;letter-spacing:0">/month</span></h1>
<p style="font-size:48px;font-weight:800;margin:20px 0 0">Level Up, my training program</p>
<p style="color:rgba(255,255,255,.75);font-size:38px;font-weight:600;line-height:1.4;margin:28px 0 0">This weekend only.<br>From Tuesday, 1 December,<br>it's $15/month.</p>
<p style="color:#FF5A67;font-size:40px;font-weight:800;margin:30px 0 0">⏳ Ends Monday, 23:59</p>
<div style="background:#E11D2E;color:#fff;font-weight:800;font-size:44px;border-radius:999px;padding:32px;margin-top:36px">Take the 2-min quiz · link in bio</div></div>"""
HOOK = """<div class="card" style="padding:50px 56px 54px"><span class="tag">🖤 BLACK FRIDAY</span>
<p style="font-size:52px;font-weight:800;margin:26px 0 0">my training program is</p>
<h1 style="font-size:210px;margin-top:14px">$10<span style="font-size:64px;letter-spacing:0">/month</span></h1>
<p style="color:#FF5A67;font-size:44px;font-weight:800;margin:18px 0 0">this weekend only</p></div>"""
def chip(icon, text): return '<div class="chip"><span>%s</span><span>%s</span></div>' % (icon, text)
def notif(title, body): return ('<div class="notif"><div class="ico">LU</div><div style="flex:1"><div style="display:flex;justify-content:space-between">'
                                '<span class="nw">LEVEL UP</span><span class="nw">now</span></div><div class="nt">%s</div><div class="nb">%s</div></div></div>' % (title, body))
CARDS = {
    'hook': HOOK, 'final': FINAL,
    'top': '<div class="top">LEVEL UP · $10/month 🖤 BLACK FRIDAY</div>',
    'c-video': chip('▶️', 'a video for every exercise'),
    'c-timer': chip('⏱️', 'a timer for every set and rest'),
    'c-home': chip('🏠', 'gym or home · 10 to 40 min'),
    'c-kg': chip('📈', 'it remembers your weights'),
    'n-bf': notif('🖤 Black Friday', 'Level Up is $10/month, this weekend only'),
    'n-plan': notif('Your plan is ready ✅', '3 days a week · gym · 35 minutes'),
    'n-start': notif('Day 1 · Lower body', 'Press Start, the timer does the rest'),
    'n-kg': notif('Saved 📈', 'Hip thrust · 20 kg × 10 · ready for next week'),
}
JS = r"""const { chromium } = require('playwright');
(async () => { const items = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8')); const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1200,height:1600}});
 for (const [file, html] of items) { await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
   await (await p.$('#s')).screenshot({ path: file, omitBackground: true }); }
 await b.close(); })();"""

def render_cards(tmp):
    head = ('<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Figtree:wght@600;700;800&display=swap" rel="stylesheet"><style>%s</style></head><body>' % CSS)
    items = [[os.path.join(tmp, k + '.png'), head + '<div id="s">' + v + '</div></body></html>'] for k, v in CARDS.items()]
    jf = os.path.join(tmp, 'c.json'); json.dump(items, open(jf, 'w')); jsf = os.path.join(tmp, 'r.js'); open(jsf, 'w').write(JS)
    env = dict(os.environ); env['NODE_PATH'] = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
    subprocess.run(['node', jsf, jf], check=True, env=env)
    return {k: Image.open(os.path.join(tmp, k + '.png')).convert('RGBA') for k in CARDS}

# ---------- fundalul (clipurile) ----------
def seg_clip(src, ss, d, out, dark=False):
    vf = 'fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,' + GRADE + (',eq=brightness=-0.18' if dark else '') + ',setsar=1,format=yuv420p'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', src, '-vf', vf, '-an', '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', out], check=True)

def seg_demo(src, ss, d, out, speed=1.0, dark=False):
    fc = (f'[0:v]setpts=(PTS-STARTPTS)/{speed},fps=30,split[a][b];'
          '[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];'
          '[b]scale=-2:1780:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2' + (',eq=brightness=-0.2' if dark else '') + ',setsar=1,format=yuv420p[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-i', src, '-filter_complex', fc, '-map', '[o]', '-t', str(d), '-an',
                    '-c:v', 'libx264', '-crf', '17', '-preset', 'fast', out], check=True)

def concat(parts, out):
    lst = out + '.txt'; open(lst, 'w').write(''.join("file '%s'\n" % p for p in parts))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)

# ---------- pop-up-urile peste video, cadru cu cadru ----------
def ease(t):   # 0 → 1 cu un mic „boing” (0.6 → 1.08 → 1)
    if t >= 1: return 1.0
    if t < 0.6: return 0.6 + 0.48 * (t / 0.6)
    return 1.08 - 0.08 * ((t - 0.6) / 0.4)

def compose(base, events, out, total):
    """events: (card, t0, t1, cx, cy[, drop]) — cardul apare la t0 cu „pop” (sau coboară de sus, dacă drop), dispare la t1."""
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', base, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    cache, n = {}, 0
    while True:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        t = n / FPS; n += 1
        fr = Image.frombytes('RGB', (W, H), raw).convert('RGBA')
        for ev in events:
            card, t0, t1, cx, cy = ev[:5]; drop = len(ev) > 5 and ev[5]
            if not (t0 <= t < t1): continue
            p = min(1.0, (t - t0) / 0.22)
            out_p = max(0.0, 1 - (t1 - t) / 0.15)          # ieșire rapidă
            if drop:
                sc = 1.0; y = cy - int((1 - p) ** 2 * 260)
                alpha = min(p * 2, 1) * (1 - out_p)
            else:
                sc = ease(p) * (1 - 0.15 * out_p); y = cy
                alpha = min(p * 3, 1) * (1 - out_p)
            key = (card, round(sc, 3))
            im = cache.get(key)
            if im is None:
                src = CARD_IMG[card]
                im = src if sc == 1 else src.resize((max(1, int(src.width * sc)), max(1, int(src.height * sc))), Image.LANCZOS)
                cache[key] = im
            if alpha < 1:
                a = im.getchannel('A').point(lambda v, k=alpha: int(v * k)); im = im.copy(); im.putalpha(a)
            fr.alpha_composite(im, (int(cx - im.width / 2), int(y - im.height / 2)))
        enc.stdin.write(fr.convert('RGB').tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()

def build_a(tmp):
    segs = [('picioare-hip-thrust', 1.5, 2.6), ('picioare-goblet-a', 2.0, 2.0), ('spate-lat-pulldown', 1.0, 2.0),
            ('cardio-banda', 1.0, 2.0), ('picioare-rdl', 2.0, 2.0), ('picioare-genuflexiune', 1.0, 5.0)]
    parts = []
    for i, (cid, ss, d) in enumerate(segs):
        p = os.path.join(tmp, f'a{i}.mp4'); seg_clip(os.path.join(CLIPS, cid + '.mov'), ss, d, p, dark=(i == len(segs) - 1)); parts.append(p)
    base = os.path.join(tmp, 'a.mp4'); concat(parts, base)
    ev = [('hook', 0.15, 2.6, 540, 820), ('top', 2.6, 10.6, 540, 170, True),
          ('c-video', 2.75, 4.6, 540, 1500), ('c-timer', 4.75, 6.6, 540, 1500), ('c-home', 6.75, 8.6, 540, 1500), ('c-kg', 8.75, 10.6, 540, 1500),
          ('final', 10.8, 15.6, 540, 960)]
    out = os.path.join(OUT, 'BF-A-program-clips.mp4'); compose(base, ev, out, 15.6); return out

def build_b(tmp):
    parts = []
    for i, (f, ss, d, sp, dark) in enumerate([('quiz', 2.0, 5.0, 1.6, False), ('start', 0.5, 4.5, 1.3, False),
                                               ('weights', 1.66, 4.0, 1.0, False), ('weights', 5.0, 4.5, 1.0, True)]):
        p = os.path.join(tmp, f'b{i}.mp4'); seg_demo(os.path.join(DEMO, f + '.webm'), ss, d, p, sp, dark); parts.append(p)
    base = os.path.join(tmp, 'b.mp4'); concat(parts, base)
    ev = [('n-bf', 0.3, 4.9, 540, 190, True), ('n-plan', 3.0, 5.0, 540, 400, True),
          ('n-start', 5.3, 9.4, 540, 190, True), ('n-kg', 10.0, 13.5, 540, 190, True),
          ('final', 13.7, 18.0, 540, 960)]
    out = os.path.join(OUT, 'BF-B-app-notifications.mp4'); compose(base, ev, out, 18.0); return out

def cover(video, t, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', video, '-frames:v', '1', '-q:v', '2', out], check=True)

if __name__ == '__main__':
    tmp = tempfile.mkdtemp()
    CARD_IMG = render_cards(tmp)
    a = build_a(tmp); cover(a, 1.2, a.replace('.mp4', '-coperta.jpg'))
    b = build_b(tmp); cover(b, 2.0, b.replace('.mp4', '-coperta.jpg'))
    print('gata:', a, b)

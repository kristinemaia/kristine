"""Beat original de Crăciun pentru stream (fără sample-uri): 100 BPM, 16 măsuri, loop curat."""
import subprocess, wave, pathlib
import numpy as np
SR, BPM, BARS = 48000, 100, 16
B = 60 / BPM
N = round(BARS * 4 * B * SR)
L, R = np.zeros(N), np.zeros(N)
rng = np.random.default_rng(24)

def add(beat, s, vol, pan=0.0):
    i = (round(beat * B * SR) + np.arange(len(s))) % N   # coada trece la început: loop fără pocnet
    np.add.at(L, i, s * vol * np.sqrt((1 - pan) / 2))
    np.add.at(R, i, s * vol * np.sqrt((1 + pan) / 2))

def t(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def fade(s, a=.002, r=.01):
    n, m = int(a * SR), int(r * SR)
    s = s.copy(); s[:n] *= np.linspace(0, 1, n); s[-m:] *= np.linspace(1, 0, m); return s
def bell(m, d=1.6):
    x, f = t(d), hz(m)
    return fade(sum(a * np.sin(2*np.pi*f*k*x) * np.exp(-x*q) for k, a, q in
                ((1, 1, 3), (2.76, .35, 6), (5.4, .15, 11), (2, .3, 4))))
def highpass(s, w=6): return s - np.convolve(s, np.ones(w) / w, 'same')
def sleigh():
    x = t(.16)
    n = highpass(rng.standard_normal(len(x))) * .5
    n += sum(np.sin(2*np.pi*f*x + p) for f, p in ((5200, 0), (6470, 1), (7910, 2), (9130, 3))) * .25
    return fade(n * np.exp(-x * 28))
def kick():
    x = t(.4); return fade(np.sin(2*np.pi*(48*x + 110/35*(1-np.exp(-35*x)))) * np.exp(-x*8))
def clap():
    x = t(.25); n = highpass(rng.standard_normal(len(x)), 14)
    e = sum(np.where(x >= d, np.exp(-(x-d)*k), 0) for d, k in ((0, 120), (.012, 120), (.024, 20)))
    return fade(n * e * .5)
def hat(d=.05):
    x = t(d); return fade(highpass(rng.standard_normal(len(x)), 3) * np.exp(-x*70))
def bass(m, beats):
    x = t(beats * B); return fade(np.tanh(1.8*np.sin(2*np.pi*hz(m)*x)) * np.exp(-x*1.3), .005, .04)
def pluck(m, d=.35):
    x, f = t(d), hz(m)
    return fade(sum(np.sin(2*np.pi*f*k*x)/k**1.6 for k in range(1, 7)) * np.exp(-x*11))

# Re minor: Dm Bb Gm A (jucăuș, „Moș Crăciun cu atitudine”)
CH = [(38, (62, 65, 69)), (34, (62, 65, 70)), (31, (62, 67, 70)), (33, (61, 64, 69))]
MEL = [[(0,81),(.5,77),(1,81),(1.5,84),(2.5,81),(3,79)],
       [(0,77),(.5,74),(1,77),(1.5,82),(2.5,81),(3,77)],
       [(0,79),(.5,74),(1,79),(1.5,82),(2.5,79),(3,77)],
       [(0,76),(1,73),(1.5,76),(2,81),(3,85)]]
for bar in range(BARS):
    b0, (root, tri) = bar * 4, CH[bar % 4]
    full = bar >= 4
    for i in range(8):
        add(b0 + i/2, sleigh(), .30 if i % 2 == 0 else .16, .25)
    if bar < 12 or bar >= 14:                 # măsurile 13-14: loc pentru voce
        for p, m in MEL[bar % 4]: add(b0 + p, bell(m), .34 if full else .46, -.2)
    if full:
        for p in (0, 1.5, 2.5): add(b0 + p, kick(), .68)
        for p in (1, 3): add(b0 + p, clap(), .55)
        for i in range(16): add(b0 + i/4, hat(), .16 if i % 4 == 2 else .08, -.35)
        for p, l in ((0, 1.4), (1.5, .9), (2.5, 1.4)): add(b0 + p, bass(root, l), .24)
        for p in (.5, 1.5, 2.5, 3.5):
            for m in tri: add(b0 + p, pluck(m), .14, .4)
    else:
        for m in tri: add(b0, bell(m, 2.2), .16, .3)
    if bar in (7, 11, 15):
        for i in range(4): add(b0 + 3 + i/4, clap(), .2 + .09*i)
x = np.tanh(np.stack([L, R], 1) * 1.1)
x *= 10 ** (-2.5/20) / np.abs(x).max()
out = pathlib.Path(__file__).parent
wav = out / 'santa-wishlist-beat.wav'
with wave.open(str(wav), 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(wav), '-b:a', '256k', str(wav.with_suffix('.mp3'))], check=True)

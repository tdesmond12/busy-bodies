# A simple upbeat 60 s backing track: 120 bpm, kick, offbeat hats, bass and soft chord stabs (C, Am, F, G).
import numpy as np, wave
SR, BPM, DUR = 44100, 120, 60.0
n = int(SR * DUR); t = np.arange(n) / SR; out = np.zeros(n)
beat = 60 / BPM
def env(length, a=0.005, d=0.25):
    x = np.arange(int(SR * length)) / SR
    return np.minimum(1, x / a) * np.exp(-x / d)
def add(sig, at):
    i = int(at * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i]
def note(f): return 440 * 2 ** ((f - 69) / 12)
chords = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]
bassn = [36, 33, 29, 31]
rng = np.random.default_rng(3)
beats = int(DUR / beat)
for b in range(beats):
    at = b * beat; bar = b // 4; ch = chords[bar % 4]
    intro = b < 8; outro = b >= beats - 4
    # kick
    if not intro or b % 2 == 0:
        L = 0.35; x = np.arange(int(SR * L)) / SR; f = 50 + 90 * np.exp(-x * 30)
        add(0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 9), at)
    # offbeat hat
    if not intro:
        L = 0.06; add(0.12 * rng.standard_normal(int(SR * L)) * env(L, .001, .015), at + beat / 2)
    # clap on 2 and 4
    if not intro and b % 4 in (1, 3):
        L = 0.18; add(0.22 * rng.standard_normal(int(SR * L)) * env(L, .001, .05), at)
    # bass: eighth notes
    for k in range(2):
        L = beat / 2; x = np.arange(int(SR * L)) / SR; fr = note(bassn[bar % 4])
        sig = (np.sign(np.sin(2 * np.pi * fr * x)) * 0.3 + np.sin(2 * np.pi * fr * x)) * env(L, .005, .12) * 0.28
        add(sig, at + k * beat / 2)
    # chord stabs on the and of 2 and on 4
    if b % 4 in (1, 3):
        L = 0.5; x = np.arange(int(SR * L)) / SR
        sig = sum(np.sin(2 * np.pi * note(m + 12) * x) + 0.3 * np.sin(2 * np.pi * note(m + 24) * x) for m in ch)
        add(0.07 * sig * env(L, .01, .18), at + (beat / 2 if b % 4 == 1 else 0))
# soft pad underneath
for bar in range(int(DUR / (4 * beat)) + 1):
    L = 4 * beat; x = np.arange(int(SR * L)) / SR
    sig = sum(np.sin(2 * np.pi * note(m) * x + np.sin(2 * np.pi * 0.3 * x)) for m in chords[bar % 4])
    add(0.035 * sig * np.minimum(1, x / 0.4) * np.minimum(1, (L - x) / 0.4), bar * L)
fade = np.minimum(1, t / 1.0) * np.minimum(1, (DUR - t) / 2.0)
out *= fade; out /= np.max(np.abs(out)) * 1.12
pcm = (out * 32767).astype(np.int16)
with wave.open('/home/claude/promo/music.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')

# Makes the promo voiceover with Kokoro (voice af_heart), one clip per scene, fitted into each scene's time.
import numpy as np, soundfile as sf, sys
from kokoro_onnx import Kokoro
k = Kokoro("kokoro-v1.0.onnx", "voices-v1.0.bin")
VOICE = sys.argv[1] if len(sys.argv) > 1 else "af_heart"
LINES = [  # (start, end of the scene in seconds, line)
  (0, 5, "Busy parent? Meet Busy Bodies. Fitness built around family life."),
  (5, 12, "Your whole day, on one screen: your workout, your food, and a twenty-minute version when time is short."),
  (12, 18, "Not sure where to start? Answer four questions, and get your three best plans, matched to your gear."),
  (18, 24, "Life happens. Move a workout to another day, in one tap."),
  (24, 31, "Hit Play for timers and voice cues. Your sets log themselves, even on the TV."),
  (31, 36, "Log food by search, barcode, or a quick photo."),
  (36, 50, "And now, you can log right from your Home Screen. Tap Done as planned, and today's workout lands in your history. Want to change it? Set the weight for every set, in two and a half pound steps, from your last weight."),
  (50, 55, "A built-in coach and progress charts keep you on track."),
  (55, 60, "Busy Bodies. Fitness that fits your week."),
]
SR = 24000
out = np.zeros(int(SR * 60), dtype=np.float32)
for a, b, text in LINES:
    room = (b - a) - 0.6 if b < 60 else (b - a) - 1.0
    speed = 1.05
    while True:
        audio, sr = k.create(text, voice=VOICE, speed=speed, lang="en-us")
        if len(audio) / sr <= room or speed >= 1.35: break
        speed += 0.05
    start = a + (0.5 if a == 0 else 0.3)
    i = int(start * SR); out[i:i + len(audio)] += audio[: len(out) - i]
    print(f"{a:>2}-{b:<2}s speed {speed:.2f} length {len(audio)/sr:.2f}s of {room:.1f}")
out /= max(1e-6, np.abs(out).max()) / 0.9
sf.write("voiceover.wav", out, SR)

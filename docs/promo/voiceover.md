# Promo voiceover script (60 seconds)

About 130 words, read at an easy, upbeat pace. Times match the scenes in `promo.html`.

| Time | Scene | Line |
|---|---|---|
| 0:00–0:05 | Title | Busy parent? Meet Busy Bodies. Fitness built around family life. |
| 0:05–0:12 | Today | Your whole day, on one screen: your workout, your food, and a twenty-minute version when time is short. |
| 0:12–0:18 | Find my plan | Not sure where to start? Answer four questions and get your three best plans, matched to your gear. |
| 0:18–0:24 | Change days | Life happens. Move a workout to another day in one tap. |
| 0:24–0:31 | Play and TV | Hit Play for timers and voice cues. Your sets log themselves, even on the TV. |
| 0:31–0:36 | Food | Log food by search, barcode or a quick photo. |
| 0:36–0:50 | iPhone widget | And now you can log right from your Home Screen. Tap Done as planned, and today's workout lands in your history. Want to change it? Set the weight for every set, in two-and-a-half-pound steps from your last weight. |
| 0:50–0:55 | Coach and progress | A built-in coach and progress charts keep you on track. |
| 0:55–1:00 | End card | Busy Bodies. Fitness that fits your week. |

The current voice is made with Kokoro (voice af_heart): `pip install kokoro-onnx soundfile`, download kokoro-v1.0.onnx and voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0), then `python3 voiceover.py af_heart`. To use a recording instead: save it as `voiceover.m4a` (or .wav), then mix it over quieter music:

    ffmpeg -i video.mp4 -i music.wav -i voiceover.m4a -filter_complex "[1:a]volume=0.35[m];[m][2:a]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart Busy-Bodies-Promo-VO.mp4

# Promo voiceover script (60 seconds)

About 145 words, read at an easy, upbeat pace. Times match the scenes in `promo.html`.

| Time | Scene | Line |
|---|---|---|
| 0:00–0:05 | Title | Busy parent? Meet Busy Bodies: workouts, food and coaching built around family life. |
| 0:05–0:12 | Today | Open it and your whole day is on one screen: today's workout, calories and protein, and a twenty-minute version when time is short. |
| 0:12–0:18 | Find my plan | Not sure where to start? Answer four questions and get your three best plans, matched to your gear. |
| 0:18–0:24 | Change days | Life happens. Move a workout to another day in one tap. |
| 0:24–0:31 | Play and TV | Hit Play for timers and voice cues. Your sets log themselves, even on the TV. |
| 0:31–0:36 | Food | Log food by search, barcode or a quick photo. |
| 0:36–0:50 | iPhone widget | And now you can log right from your Home Screen. Tap Done as planned, and today's workout lands in your history. Want to change it? Set the weight for every set, in two-and-a-half-pound steps from your last weight. |
| 0:50–0:55 | Coach and progress | A built-in coach and progress charts keep you on track. |
| 0:55–1:00 | End card | Busy Bodies. Fitness that fits your week. |

To add a recording: save it as `voiceover.m4a` (or .wav), then mix it over quieter music:

    ffmpeg -i video.mp4 -i music.wav -i voiceover.m4a -filter_complex "[1:a]volume=0.35[m];[m][2:a]amix=inputs=2:duration=first:normalize=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart Busy-Bodies-Promo-VO.mp4

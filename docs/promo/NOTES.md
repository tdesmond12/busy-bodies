# Promo video (Busy-Bodies-Promo.mp4)

60 seconds, 1080×1920, 30 fps. Nine scenes in `promo.html` (`?s=1` … `?s=9`), drawn with Chrome from the
screenshots in `docs/img` (refresh them first with `docs/capture.py`).

Build: `python3 music.py`, then `python3 render.py video`, then join the scenes:

    for i in 1 2 3 4 5 6 7 8 9; do echo "file 'scene$i.mp4'"; done > list.txt
    ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4
    ffmpeg -i video.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart Busy-Bodies-Promo.mp4

Check single frames first: `python3 render.py frames "7:2,7:5.5"`.

## Done
- Jan 1, 2027: the widget scene (14 s) shows Done as planned, then Adjust setting the weight of a set (35 → 37.5 lb, 2.5 lb steps from your last weight).

- Jan 1, 2027: voiceover added (Kokoro, voice af_heart; `voiceover.py`, script in `voiceover.md`), mixed over the music at 28% and normalized to -16 LUFS:

    ffmpeg -i video.mp4 -i music.wav -i voiceover.wav -filter_complex "[1:a]aresample=44100,volume=0.28[m];[2:a]aresample=44100[v];[m][v]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart Busy-Bodies-Promo.mp4

- Jan 2, 2027: supersets (🔗 between two exercises in the builder or a day's Edit; A1/A2 labels; Play alternates with 15 s between). Show this in the builder scene next time.

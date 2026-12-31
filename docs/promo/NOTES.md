# Promo video (Busy-Bodies-Promo.mp4)

60 seconds, 1080×1920, 30 fps. Nine scenes in `promo.html` (`?s=1` … `?s=9`), drawn with Chrome from the
screenshots in `docs/img` (refresh them first with `docs/capture.py`).

Build: `python3 music.py`, then `python3 render.py video`, then join the scenes:

    for i in 1 2 3 4 5 6 7 8 9; do echo "file 'scene$i.mp4'"; done > list.txt
    ffmpeg -f concat -safe 0 -i list.txt -c copy video.mp4
    ffmpeg -i video.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart Busy-Bodies-Promo.mp4

Check single frames first: `python3 render.py frames "7:2,7:5.5"`.

## To add next time the video is made
- **Widget weights (added Dec 31, 2026):** the widget now logs the weight for each set, in 2.5 lb steps,
  starting from your prior weight. Show it in the widget scene (scene 7): Adjust stepping through
  "Set 2 of 3" with − / + going 35 → 37.5 lb, or the large widget's set rows. Suggested caption:
  "Log the weight for every set".

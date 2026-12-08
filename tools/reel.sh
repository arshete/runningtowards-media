#!/usr/bin/env bash
# Transforme les 5 slides TikTok (1080x1920) d'un dossier en Reel diaporama (reel.mp4, ~16 s, sans son).
# Usage : bash tools/reel.sh posts/AAAA-MM-JJ-<créneau>
set -euo pipefail
D="$1"
ffmpeg -y -loglevel error \
  -loop 1 -t 3.5 -i "$D/slide1.jpg" -loop 1 -t 3.5 -i "$D/slide2.jpg" -loop 1 -t 3.5 -i "$D/slide3.jpg" \
  -loop 1 -t 3.5 -i "$D/slide4.jpg" -loop 1 -t 3.5 -i "$D/slide5.jpg" \
  -f lavfi -t 15.9 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "[0][1]xfade=transition=slideleft:duration=0.4:offset=3.1[a];[a][2]xfade=transition=slideleft:duration=0.4:offset=6.2[b];[b][3]xfade=transition=slideleft:duration=0.4:offset=9.3[c];[c][4]xfade=transition=slideleft:duration=0.4:offset=12.4,format=yuv420p[v]" \
  -map "[v]" -map 5:a -r 30 -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 128k -shortest -movflags +faststart \
  "$D/reel.mp4"
echo "$D/reel.mp4"

#!/bin/bash
# overlay.sh <video_raw.mp4> <head.mp4> <captions.srt> <out.mp4> [end_seconds]  presenter in a ring, top right
set -e
D=236; X=$((1920-D-34)); Y=26; END=${5:-999999}
/tmp/venv/bin/python - <<PY
from PIL import Image, ImageDraw
S=4; d=$D+16; im=Image.new("RGBA",(d*S,d*S),(0,0,0,0)); g=ImageDraw.Draw(im)
g.ellipse([2*S,2*S,(d-2)*S,(d-2)*S],outline="#4cc9f0",width=5*S)
im.resize((d,d),Image.LANCZOS).save("/tmp/pres/ring.png")
PY
ffmpeg -v error -y -i "$1" -i "$2" -i /tmp/pres/ring.png -i "$3" -filter_complex \
"[1:v]crop=280:280:52:14,scale=$D:$D,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='if(lte(hypot(X-$D/2,Y-$D/2),$D/2-1),255,0)'[h];\
[0:v][h]overlay=$X:$Y:enable='lt(t,$END)'[v1];[v1][2:v]overlay=$((X-8)):$((Y-8)):enable='lt(t,$END)'[v]" \
 -map "[v]" -map 0:a -map 3 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a copy -c:s mov_text -metadata:s:s:0 language=eng -movflags +faststart "$4"

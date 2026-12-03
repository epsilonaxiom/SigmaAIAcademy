#!/bin/bash
# build.sh <slug> [quality l|h]  -> /tmp/ai/<slug>/{video_raw.mp4,captions.srt,...}
set -e
SLUG=$1; Q=${2:-h}; P=/mnt/project-files/ai-channel/pipeline; W=/tmp/ai/$SLUG; mkdir -p $W
cd $W
/tmp/venv/bin/python - <<PY
import sys, json; sys.path.insert(0, "/mnt/project-files/ai-channel/data")
m = __import__("$SLUG")
json.dump(m.S, open("deck.json", "w")); json.dump(m.META, open("meta.json", "w"))
sc = {"segments": [s["say"] for s in m.S], "voice": "am_puck", "speed": 1.0}
snd = {str(i): s["sound"] for i, s in enumerate(m.S) if s.get("sound")}
if snd: sc["sounds"] = snd
json.dump(sc, open("script.json", "w"))
PY
if [ ! -f audio/timings.json ] || [ script.json -nt audio/timings.json ]; then
  [ -f audio/script.json ] && cmp -s script.json audio/script.json || { rm -rf audio; KOKORO_DIR=/tmp/kokoro /tmp/venv/bin/python $P/make_audio.py script.json audio; cp script.json audio/; }
fi
N=$(python3 -c "import json;print(len(json.load(open('deck.json'))))")
CH=${CHUNKS:-4}; rm -rf media chunks; mkdir -p chunks
for c in $(seq 0 $((CH-1))); do
  A=$((N*c/CH)); B=$((N*(c+1)/CH))
  ( DECK=$W/deck.json TIMINGS=$W/audio/timings.json SLIDES=$A:$B /tmp/venv/bin/manim -q$Q --disable_caching --media_dir $W/media/c$c -o c$c $P/deck.py Deck > chunks/c$c.log 2>&1; grep -E "WARNING slide|Traceback|Error" chunks/c$c.log || true ) &
done
wait
: > chunks/list.txt
for c in $(seq 0 $((CH-1))); do f=$(find media/c$c -name "c$c.mp4" | head -1); echo "file '$W/$f'" >> chunks/list.txt; done
python3 -c "
import json;T=json.load(open('audio/timings.json'))
open('chunks/alist.txt','w').write(''.join(f\"file '{t['file']}'\n\" for t in T))"
ffmpeg -v error -y -f concat -safe 0 -i chunks/alist.txt -c:a pcm_s16le audio/full.wav
ffmpeg -v error -y -f concat -safe 0 -i chunks/list.txt -i audio/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k video_raw.mp4
cp audio/captions.srt captions.srt
ffprobe -v error -show_entries format=duration -of csv=p=0 video_raw.mp4

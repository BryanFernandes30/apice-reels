#!/bin/bash
# uso: mk.sh N nome beat shift cuts dur
cd "$(dirname "$0")"
N=$(printf "%02d" $1); NAME=$2
node render.mjs specs/v$N.json out/video$N-silent.mp4 >/dev/null 2>&1 || { echo "falhou render $N"; exit 1; }
python3 music.py /tmp/trilha$N.wav $6 $3 0.0 $5 $4 >/dev/null
ffmpeg -y -v error -i out/video$N-silent.mp4 -i /tmp/trilha$N.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=7" -c:a aac -b:a 160k -shortest -movflags +faststart out/video$N-$NAME.mp4 && echo "ok $N $NAME"

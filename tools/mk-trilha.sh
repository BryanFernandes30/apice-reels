#!/bin/bash
# uso: tools/mk-trilha.sh specs/tNN.json saida.mp4 [beat]
# renderiza um vídeo no estilo "trilha até o topo" (template-trilha.html) e põe a trilha sonora
set -e; cd "$(dirname "$0")"; SPEC=$1; OUT=$2; BEAT=${3:-0.55}
read DUR CUTS < <(python3 -c "
import json,sys;s=json.load(open('$SPEC'));M=s.get('move',1.15);t=0;c=[]
for i,st in enumerate(s['stops']):
  t+=st['hold']
  if i<len(s['stops'])-1: t+=M; c.append(round(t,2))
print(round(t,2), ','.join(map(str,c)))")
mkdir -p out; node render.mjs "$SPEC" out/_trilha_silent.mp4 >/dev/null
python3 music.py /tmp/_trilha.wav $DUR $BEAT 0.0 $CUTS ${4:-1} >/dev/null
ffmpeg -y -v error -i out/_trilha_silent.mp4 -i /tmp/_trilha.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=7" -c:a aac -b:a 160k -shortest -movflags +faststart "$OUT"
echo "ok $OUT ${DUR}s"

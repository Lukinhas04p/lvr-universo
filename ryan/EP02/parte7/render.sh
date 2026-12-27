#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
for n in rei bar taberna ambiente briga;do ffmpeg -loglevel error -i "$n.mp3" -ar 48000 -ac 2 -y "$n.wav";done
ffmpeg -loglevel error -i ryan.m4a -ar 48000 -ac 2 -y ryan.wav
ffmpeg -loglevel error -i ../parte6/mus3.mp3 -ar 48000 -ac 2 -y palace.wav
ffmpeg -loglevel error -i ../parte6/mus0.mp3 -ar 48000 -ac 2 -y ending.wav
ffmpeg -loglevel error -i ../parte3/passos.mp3 -ar 48000 -ac 2 -y passos.wav
ffmpeg -hide_banner -i ryan.wav -af silencedetect=n=-36dB:d=0.25 -f null - 2>silence.log
python mix.py
cp shots_final.json shots.json
ffmpeg -loglevel error -i mix.wav -af 'loudnorm=I=-18:TP=-2:LRA=10,aresample=48000' -c:a aac -b:a 192k -y final.m4a
bash chunk.sh 0 164
bash chunk.sh 164 225
bash chunk.sh 225 274
bash chunk.sh 274 303
bash join.sh

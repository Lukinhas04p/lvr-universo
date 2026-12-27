#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
bash -e refs.sh
for f in guarda pao real rei coroa real2 real3 mus0 mus1 mus2 mus3 ruidos ../parte2/fx ../parte3/passos ../parte3/amb ../parte4/foley;do ffmpeg -loglevel error -i "$f.mp3" -ar 48000 -ac 2 -y "${f##*/}.wav";done
ffmpeg -loglevel error -i ryan.m4a -ar 48000 -ac 2 -y ryan.wav
python mix.py
ffmpeg -loglevel error -i mix.wav -af 'loudnorm=I=-18:TP=-2:LRA=10,aresample=48000' -c:a aac -b:a 224k -y final.m4a
bash chunk.sh 0 233
bash chunk.sh 233 275
bash chunk.sh 275 563
bash chunk.sh 563 594
bash join.sh

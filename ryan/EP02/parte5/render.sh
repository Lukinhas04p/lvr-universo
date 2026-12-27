#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
for f in rei guarda soldado campeao sfx score;do ffmpeg -loglevel error -i "$f.mp3" -ar 48000 -ac 2 -y "$f.wav";done
ffmpeg -loglevel error -i ryan.m4a -ar 48000 -ac 2 -y ryan.wav
ffmpeg -loglevel error -i ../parte2/fx.mp3 -ar 48000 -ac 2 -y fx.wav
ffmpeg -loglevel error -i ../parte3/passos.mp3 -ar 48000 -ac 2 -y passos.wav
ffmpeg -loglevel error -i ../parte4/foley.mp3 -ar 48000 -ac 2 -y foley.wav
for pair in 5:7 4:8 7:9 3:10;do cp "../parte4/${pair%:*}.png" "${pair#*:}.png";done
python mix.py
bash chunk.sh 0 164
ffmpeg -loglevel error -y -i v5.mp4 -i mix.wav -c:v copy -af 'volume=0.4dB,alimiter=limit=0.8:level=false:latency=true' -c:a aac -b:a 224k -movflags faststart Ryan_EP02_Parte5_O_Duelo.mp4

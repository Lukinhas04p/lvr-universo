#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
for f in nar men knight coroa amb music passos; do if [ ! -f "$f.wav" ];then ffmpeg -loglevel error -i "$f.mp3" -ar 48000 -ac 2 "$f.wav";fi;done
if [ ! -f orbit.mp4 ];then
g++ -O3 orbit.cpp -o orbit
./orbit|ffmpeg -loglevel error -f rawvideo -s 1920x1080 -pix_fmt bgr24 -r 24 -i - -vf scale=1280:720 -threads 3 -crf 12 -preset veryfast -y orbit.mp4
fi
python mix.py
python film.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i pipe:0 -i mix.wav -c:v libx264 -threads 6 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 224k -af 'loudnorm=I=-21:TP=-2:LRA=10,aresample=48000' -movflags +faststart Ryan_EP02_Parte3_Valeris.mp4

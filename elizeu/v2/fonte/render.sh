#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
blender -b Elizeu.blend -t 5 -P exportar.py
g++ -O3 -ffast-math tinta.cpp -o tinta
python3 rotulos.py
./tinta | ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size 1600x900 -framerate 24 -i - -filter_threads 3 -vf "scale=1280:720:flags=lanczos,ass=rotulos.ass,format=yuv420p" -c:v libx264 -threads 5 -preset veryfast -crf 18 -maxrate 1910k -bufsize 2100k -movflags +faststart ../Elizeu_Movimento_v2.mp4

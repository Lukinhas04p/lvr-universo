#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
mkdir -p ../estudo ../video ../som cache
blender -b Elizeu_v3.blend -t 6 -P exportar.py
python3 rotulos.py
g++ -O3 -ffast-math tinta.cpp -o tinta
./tinta | ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1600x900 -r 24 -i - -filter_threads 3 -vf 'scale=1280:720:flags=lanczos,ass=rotulos.ass,format=yuv420p' -threads 5 -c:v libx264 -crf 18 -preset veryfast -maxrate 1540k -bufsize 1650k -movflags +faststart ../video/Elizeu_Movimentos_v3.mp4
ALFA=1 ./tinta $(seq 145 240) $(seq 721 792) $(seq 865 960) $(seq 1225 1308) | ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgba -s 1600x900 -r 24 -i - -threads 5 -compression_level 2 cache/%04d.png
blender -b Elizeu_v3.blend -t 5 -P lamina.py
python3 som.py
for tipo in v h; do
 if [ "$tipo" = v ]; then size=720x1280; nome=Vertical; else size=1280x720; nome=Horizontal; fi
 node cena.cjs "$tipo" | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgba -s "$size" -framerate 24 -i - -i cache/mix.wav -filter_threads 2 -pix_fmt yuv420p -c:v libx264 -preset veryfast -crf 17 -maxrate 3700k -bufsize 3700k -threads 4 -c:a aac -b:a 192k -movflags +faststart "../video/Elizeu_Tres_Batidas_$nome.mp4"
done
python3 visor.py

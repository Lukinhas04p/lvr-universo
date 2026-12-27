set -eo pipefail
cd "$(dirname "$0")"
for f in cap convite mesa king scoreA scoreB foley;do ffmpeg -loglevel error -i "$f.mp3" -ar 48000 -ac 2 -y "$f.wav";done
ffmpeg -loglevel error -i ryan.m4a -ar 48000 -ac 2 -y ryan.wav
ffmpeg -loglevel error -i ../parte2/fx.mp3 -ar 48000 -ac 2 -y fx.wav
ffmpeg -loglevel error -i ../parte3/passos.mp3 -ar 48000 -ac 2 -y passos.wav
cp ../parte3/4.png 8.png
cp ../parte3/2.png 9.png
cp ../parte3/1.png 10.png
cp ../parte2/2.png 11.png
cp ../parte2/3.png 12.png
cp ../parte3/3.png 13.png
python mix.py
bash chunk.sh 0 161
bash chunk.sh 161 304
bash join.sh

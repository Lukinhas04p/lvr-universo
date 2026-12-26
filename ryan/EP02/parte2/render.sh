set -eo pipefail
cd "$(dirname "$0")"
for f in fx score old; do if [ ! -f "$f.wav" ]; then ffmpeg -loglevel error -i "$f.mp3" -ar 48000 -ac 2 "$f.wav"; fi; done
python timing.py
python mix.py
python film.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i pipe:0 -i mix.wav -c:v libx264 -threads 6 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 224k -af 'loudnorm=I=-21:TP=-2:LRA=10,aresample=48000' -movflags +faststart Ryan_EP02_Parte2.mp4

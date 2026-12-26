set -eo pipefail
python prod/mix.py
python prod/film.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i pipe:0 -i mix.wav -c:v libx264 -threads 5 -crf 17 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 224k -af 'loudnorm=I=-16:TP=-1.5:LRA=10,aresample=48000' -movflags +faststart /mnt/data/Ryan_EP02_Introducao.mp4

set -eo pipefail
python film.py "$1" "$2"|ffmpeg -loglevel error -y -f rawvideo -pix_fmt bgr24 -s 1280x720 -r 24 -i pipe:0 -c:v libx264 -threads 6 -crf 17 -preset veryfast -pix_fmt yuv420p -video_track_timescale 24000 cut$1.mp4

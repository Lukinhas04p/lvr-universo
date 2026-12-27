set -eo pipefail
printf 'file cut0.mp4\nfile cut164.mp4\nfile cut225.mp4\nfile cut274.mp4\n' > list.txt
ffmpeg -loglevel error -f concat -safe 0 -i list.txt -i final.m4a -map 0:v -map 1:a -c copy -movflags +faststart -y Ryan_EP02_Parte7_Antes_da_Guerra.mp4

set -eo pipefail
printf 'file cut%s.mp4\n' 0 233 275 563 >list.txt
ffmpeg -loglevel error -f concat -safe 0 -i list.txt -i final.m4a -map 0:v -map 1:a -c copy -movflags +faststart -y Ryan_EP02_Parte6_O_Preco_da_Coroa.mp4

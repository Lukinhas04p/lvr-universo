set -eo pipefail
printf "file cut0.mp4\nfile cut161.mp4\n" >list.txt
ffmpeg -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -af 'loudnorm=I=-21:TP=-2:LRA=10,aresample=48000' -movflags +faststart -y Ryan_EP02_Parte4_A_Recusa.mp4

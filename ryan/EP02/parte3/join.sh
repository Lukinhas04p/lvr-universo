set -eo pipefail
for i in 0 1 2 3; do echo "file cut$i.mp4";done >list.txt
ffmpeg -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 224k -af 'loudnorm=I=-21:TP=-2:LRA=10,aresample=48000' -movflags +faststart -y Ryan_EP02_Parte3_Valeris.mp4
ffprobe -v error -show_entries stream=duration,nb_frames,width,height,codec_name,sample_rate Ryan_EP02_Parte3_Valeris.mp4
ffmpeg -v error -xerror -i Ryan_EP02_Parte3_Valeris.mp4 -f null -

#!/bin/bash
set -euo pipefail
files=(earlier/Ryan_EP02_Dublado.mp4 earlier/Ryan_EP02_Parte2_Dublado.mp4 earlier/Ryan_EP02_Parte3_Voz_do_Rei.mp4 part4.mp4)
for i in 1 2 3 4; do
 if [ ! -f v$i.mp4 ] || [ ! -f a$i.wav ];then
 ffmpeg -loglevel error -i "${files[i-1]}" -map 0:v -c copy -video_track_timescale 24000 -y v$i.mp4 -map 0:a -c:a pcm_s16le -y a$i.wav
 fi
done
printf "file v%d.mp4\n" 1 2 3 4 5 >sequence.txt
ffmpeg -loglevel error -y -i v5.mp4 -i mix.wav -c:v copy -af 'volume=0.4dB,alimiter=limit=0.8:level=false:latency=true' -c:a aac -b:a 224k -movflags faststart Ryan_EP02_Parte5_O_Duelo.mp4
ffmpeg -v warning -y -f concat -safe 0 -i sequence.txt -i a1.wav -i a2.wav -i a3.wav -i a4.wav -i mix.wav -filter_complex "
[1:a]atrim=duration=161,volume=-2.4dB,afade=t=out:st=160.94:d=0.06[a];
[2:a]atrim=duration=156,volume=-2dB,afade=t=in:d=0.03,afade=t=out:st=155.94:d=0.06[b];
[3:a]atrim=duration=168,volume=2.9dB,afade=t=in:d=0.03,afade=t=out:st=167.94:d=0.06[c];
[4:a]atrim=duration=304,volume=3dB,afade=t=in:d=0.03,afade=t=out:st=303.94:d=0.06[d];
[5:a]volume=0.4dB[e];
[a][b][c][d][e]concat=n=5:v=0:a=1,alimiter=limit=0.8:level=false:latency=true[m]" -map 0:v -map '[m]' -c:v copy -c:a aac -b:a 224k -movflags +faststart -metadata title='Terras Eternas • Episódio 2 • Ryan Lincon' -metadata artist='LvR Studios' Ryan_EP02_Partes_1_a_5.mp4

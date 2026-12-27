#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
# Set FIRST to approved parts 1–5 and SIXTH to approved part 6 before running.
FIRST="${FIRST:-../p5/Ryan_EP02_Partes_1_a_5.mp4}"
SIXTH="${SIXTH:-../p6/Ryan_EP02_Parte6_O_Preco_da_Coroa.mp4}"
LAST=Ryan_EP02_Parte7_Antes_da_Guerra.mp4
first="$(realpath "$FIRST")";sixth="$(realpath "$SIXTH")"
printf "file '%s'\nfile '%s'\n" "$first" "$sixth" >previous.txt
if ! test -s previous.mp4;then
 ffmpeg -loglevel error -f concat -safe 0 -i previous.txt -map 0:v -map 0:a -c:v libx264 -threads 8 -preset veryfast -crf 21 -maxrate 2500k -bufsize 5000k -pix_fmt yuv420p -video_track_timescale 24000 -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -y previous.mp4
fi
offset=$(ffprobe -v error -select_streams v:0 -show_entries stream=start_pts -of csv=p=0 previous.mp4)
ffmpeg -loglevel error -copyts -i previous.mp4 -map 0:v:0 -c copy -bsf:v "setts=pts=PTS-$offset:dts=DTS-$offset" -avoid_negative_ts disabled -video_track_timescale 24000 -y previous_video.mp4
printf "file previous_video.mp4\nduration 1547.000\nfile %s\nduration 303.000\n" "$LAST" >complete.txt
ffmpeg -loglevel error -f concat -safe 0 -i complete.txt -i previous.mp4 -i "$LAST" -filter_complex '[1:a]atrim=duration=1547,asetpts=PTS-STARTPTS[a];[2:a]atrim=duration=303,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[out]' -map 0:v:0 -map '[out]' -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart -y Ryan_EP02_Completo.mp4

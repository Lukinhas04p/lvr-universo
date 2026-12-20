#!/bin/bash
set -eo pipefail
node ep/cena.cjs | ffmpeg -y -loglevel error -framerate 24 -f rawvideo -pix_fmt rgba -s 1280x720 -i - -i ep/mix.wav -filter_threads 3 -pix_fmt yuv420p -c:v libx264 -preset veryfast -threads 6 -crf 16 -c:a aac -b:a 192k -movflags +faststart Elizeu_Pedra_Alta_Sem_Legendas.mp4
ffmpeg -y -loglevel error -i Elizeu_Pedra_Alta_Sem_Legendas.mp4 -vf "subtitles=ep/Falas.srt:force_style='FontName=Lato,FontSize=16,Bold=1,PrimaryColour=&H00F2F7FF,OutlineColour=&H00140708,BorderStyle=1,Outline=1.35,Shadow=0.6,MarginV=22,Alignment=2'" -c:v libx264 -threads 6 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a copy -movflags +faststart Elizeu_Pedra_Alta_Abertura.mp4

set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
ln -s "$PWD" "$tmp/prod"
cd "$tmp"
for n in 20 32 40; do ffmpeg -loglevel error -i prod/audio/$n.mp3 -ar 48000 -ac 2 "$n.wav"; done
ffmpeg -loglevel error -i prod/audio/Valnorath.mp3 -ar 48000 -ac 2 score.wav
ffmpeg -loglevel error -i 20.wav -af 'asetrate=43600,aresample=48000' guard.wav
sed "s|/mnt/data/Ryan_EP02_Introducao.mp4|$tmp/Ryan_EP02_Introducao.mp4|" prod/render.sh >local.sh
bash local.sh
echo "$tmp/Ryan_EP02_Introducao.mp4"

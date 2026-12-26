set -eu
cd "$(dirname "$0")"
root="$PWD"
tmp=$(mktemp -d)
ln -s "$PWD" "$tmp/prod"
cd "$tmp"
ffmpeg -loglevel error -i "$root/../../vozes/audio/RYN01_REF.m4a" -ar 48000 ryan.wav
for n in 20 32 40; do ffmpeg -loglevel error -i prod/audio/$n.mp3 -ar 48000 -ac 2 "$n.wav"; done
ffmpeg -loglevel error -i prod/audio/Valnorath.mp3 -ar 48000 -ac 2 score.wav
ffmpeg -loglevel error -i 20.wav -af 'asetrate=43600,aresample=48000' guard.wav
sed "s|/mnt/data/Ryan_EP02_Dublado.mp4|$tmp/Ryan_EP02_Dublado.mp4|" prod/render.sh >local.sh
bash local.sh
echo "$tmp/Ryan_EP02_Dublado.mp4"

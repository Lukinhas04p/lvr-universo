from pathlib import Path as P
import subprocess,base64
subprocess.run('ffmpeg -loglevel error -i ../video/Elizeu_Movimentos_v3.mp4 -vf scale=896:504 -threads 5 -c:v libx264 -crf 22 -preset veryfast -movflags +faststart -y cache/visor.mp4'.split(),check=True)
t=P('visor.html').read_text().replace('POINTS',P('../estudo/pontos.json').read_text()).replace('SHOTS',P('../estudo/planos.json').read_text()).replace('MP4',base64.b64encode(P('cache/visor.mp4').read_bytes()).decode())
P('../Elizeu_Anatomia_v3.html').write_text(t)

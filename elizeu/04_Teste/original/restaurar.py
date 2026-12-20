"""Reconstitui o vídeo sem alterar a cópia de exibição."""
import hashlib
from pathlib import Path
base = Path(__file__).resolve().parent
dados = b''.join((base / f'maca.mp4.part{i:02d}').read_bytes() for i in range(2))
soma, nome = (base / 'SHA256SUMS').read_text().split()
if hashlib.sha256(dados).hexdigest() != soma:
    raise SystemExit('Partes incompletas ou alteradas')
with (base / Path(nome).name).open('xb') as f:
    f.write(dados)
print('Original verificado e restaurado em', base)

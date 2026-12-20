# Elizeu • O Demônio do Medo | A chegada a Pedra Alta

Primeira montagem em 2D desenhado. A prévia reduzida tem 53 segundos, 24 fps, música, ambiente, efeitos e falas em legenda. O original tem 1280 × 720. As vozes ficam para gravação. Os tempos das bocas ainda são provisórios.

- [Assistir à prévia](Previa.mp4)
- [Texto para as vozes](ep/Dublagem.txt) e [legendas](ep/Falas.srt)
- [Novas pranchas](ep/arte/)

## Montagem
A abertura apresenta a aldeia, a chegada, a maçã, o líder, o depoimento do mineiro e três batidas. A lanterna treme nas mãos do mineiro. Elizeu permanece sereno. O irmão ainda não aparece. Manter a decisão registrada em MUNDO.md. Para a revisão de desenho, conferir continuidade da trança, da posição das mãos e da cruz. Para uma animação mais fluida, completar as poses intermediárias da caminhada e dos diálogos depois da gravação.

## Reprodução
Executar na pasta deste arquivo, em uma cópia completa do acervo. Linux com Bash, Node e @napi-rs/canvas 0.1.100, FFmpeg com libass e libx264, Python 3 com NumPy e SciPy, Blender 4.3, fontes Lato e Cormorant Garamond. O script substitui saídas locais homônimas.

```bash
mkdir -p fruit
blender -b -t 5 -P fruit.py
python3 ep/trilha.py
python3 ep/sub.py
bash ep/montar.sh
```

O personagem usa pranchas desenhadas. Blender gera a maçã em queda. Os três arquivos WAV começam no instante zero. Para mixagem, escolher o mix pronto ou os canais separados. O áudio deste corte não usa efeitos de armadura metálica.

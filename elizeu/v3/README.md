# Elizeu • O Guerreiro Santificado | Biblioteca 3.0

**[Direção atual de Elizeu](../../producao/DIRECAO.md)** — seguir a [ficha original](../01_Elenco/Elizeu.webp) para o desenho e as proporções. Priorizar atuação fluida e passos naturais, sem batidas metálicas ao andar. Os testes 3D servem para estudar movimento e câmera.

**Comece pelo [guia](Elizeu_Guia_v3.pdf)** e pelo [teaser vertical](video/Elizeu_Tres_Batidas_Vertical.mp4) ou [horizontal](video/Elizeu_Tres_Batidas_Horizontal.mp4). Os vídeos têm 21 segundos, som original de referência, texto e nenhuma voz. Para postar, use apenas o MP4 desejado e confira as [sugestões de descrição](producao/publicacao.md) e [legendas acessíveis](producao/acessibilidade.srt). A montagem antecipa a mina e não altera a ordem narrativa do episódio.

## Para dirigir uma cena
1. Consultar o [mundo compartilhado](../../MUNDO.md), as [pranchas de Elizeu](../v2/arte/) e os [estudos novos](arte/). A proposta de elenco ainda precisa de desenhos específicos para cada cena. Preservar o capuz, a fenda preta, a cruz clara nas costas, o porte esguio e a espada.
2. Abrir a [primeira conversa](producao/primeiro_episodio.md). Duplicar o [modelo](producao/plano.md) por corte e registrar a versão. Para a referência técnica, abrir a [animação](video/Elizeu_Movimentos_v3.mp4) ou baixar o [visor](Elizeu_Anatomia_v3.html) e abri-lo em navegador com JavaScript. No iPhone, a prévia de arquivos pode bloquear os controles.
3. Conferir os [16 trechos](estudo/planos.json). O quadro inicial vale 1. O vídeo do estudo não tem som. O visor usa prévia reduzida e 15 pontos projetados. A trilha do teaser, o ambiente e os efeitos estão separados em [som](som/). São WAV estéreo a 48 kHz com início comum. A mixagem aplica saturação suave após somar as faixas.
4. Usar os [oito planos](producao/teaser.csv) para auditar a montagem. Há composições individuais em paisagem e retrato. O material usa fundos ilustrados e movimento 3D com pintura gráfica. O desenho quadro a quadro de acabamento e a atuação dos coadjuvantes ficam para cada cena.
5. Rever a ação sem som, em velocidade normal e nos contatos. Conferir a montagem também no celular. O arquivo de publicação permanece separado da cena editável.

## Projeto e reprodução
Abra uma cópia de [Elizeu_v3.blend](fonte/Elizeu_v3.blend) no Blender 4.3.2. Selecione a câmera ou os objetos pais do corpo para editar os movimentos gravados. Cada dedo tem três segmentos. Os punhos e as articulações são objetos animados. A coleção oculta “Mina | maquete” serve para estudar escala e posição de câmera. A barra da capa possui limite de piso, sem colisão geral com cada placa. O texto da espada é um objeto de fonte para detalhes no Blender. O renderizador gráfico exporta malhas e não reproduz a inscrição.

Para reproduzir os vídeos, trabalhe numa cópia em Linux com Bash, Blender 4.3, g++, Python 3, NumPy, SciPy, FFmpeg com libass e libx264, Node.js com @napi-rs/canvas 0.1.100 e fontes Lato, Playfair Display, Barlow Condensed e Cormorant Garamond. Execute `bash fonte/render.sh`. O processo usa o .blend, substitui as saídas geradas e cria arquivos temporários. Não execute personagem.py em uma cena aberta. Ele reinicia a cena e reconstrói o projeto base.

Com o mesmo intervalo de animação, execute `cd fonte && blender -b Elizeu_v3.blend -P medir.py` para atualizar os [apoios](estudo/apoios.json). Na pasta v3, execute `python3 producao/verificar.py` com FFmpeg e ffprobe para checar os vídeos, pontos, áudios, intervalos e medidas já salvas. O teste de contato se limita às fases de apoio de caminhada e corrida. Se alterar a duração dos movimentos, atualize também o mapa de quadros de cena.cjs, rotulos.py, visor.html e os testes.

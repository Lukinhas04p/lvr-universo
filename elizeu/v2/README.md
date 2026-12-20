# Elizeu • O Guerreiro Santificado | 2.0

Estudos para animação. Comece pelo [guia ilustrado](Elizeu_Guia_v2.pdf) e pelo [vídeo de 43 segundos](Elizeu_Movimento_v2.mp4). O vídeo é silencioso. Baixe [o visualizador de anatomia](Elizeu_Anatomia_v2.html) e abra em navegador com JavaScript para selecionar trechos, mostrar as articulações, repetir ou avançar quadro a quadro. O visualizador incorpora uma prévia menor. A visualização de anexos no iOS pode limitar a interação.

- [Pranchas](arte/) de vistas, marcha e corrida, atuação e espada. Estudos de desenho 2D, com diferenças de detalhe entre as vistas.
- [Marcação](estudo/planos.json) a partir do quadro 1. O primeiro trecho é uma órbita de câmera, seguida de onze ações. A caminhada e a corrida são ciclos no lugar.
- [Cena de Blender 4.3](fonte/Elizeu.blend) com hierarquia de peças articuladas, poses gravadas, formas do manto e marcadores de tempo. Para editar, faça uma cópia. Os controles são objetos pais e não um esqueleto com controles de dedos. Os itens de cena ficam abaixo do enquadramento quando não estão em uso.
- O acabamento gráfico do vídeo é calculado fora do Blender. Na pasta fonte, use bash render.sh com Blender 4.3, Python 3, g++, FFmpeg com libass, Lato e Barlow Condensed. Isso recria o vídeo e os dados de movimento. O script elizeu.py reconstrói o arquivo .blend desde o início se executado no Blender em modo de segundo plano. Ele reinicia a cena e sobrescreve o projeto local. Mantenha uma cópia de suas alterações.
- O JSON de pontos contém coordenadas de tela em 1600 × 900. Ordem de cada quadro em grupos de três pontos — pelve, tórax e elmo, braço direito, perna direita, braço esquerdo e perna esquerda. As extremidades correspondem ao centro da luva e ao tornozelo.

## Próxima revisão artística

Conferir colisões do manto e os apoios no piso da cena definitiva. Desenhar as mãos separadamente nas ações com objetos. Refinar a gravura da espada e a leitura do metal gasto. As vistas ilustradas orientam o acabamento, a maquete 3D orienta volume e tempo. A versão 1 continua no diretório superior.

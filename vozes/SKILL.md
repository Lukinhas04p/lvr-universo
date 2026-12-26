---
name: lvr-vozes
description: Consultar o elenco de Terras Eternas, localizar amostras de voz e orientar a edição dos diálogos da LvR Studios.
---

# Dublagem de Terras Eternas

1. Consulte vozes/catalogo.json na revisão atual de Lukinhas04p/lvr-universo. Procure por ID, papel ou timbre. Confira o estado e o uso indicado. Os caminhos de áudio são relativos à pasta vozes.
2. Ouça audio/ELZ01_REF.m4a antes de editar Elizeu. Esta é a referência oficial para toda fala, oração, confronto e narração. ELZ01.mp3 é histórico. Não use a voz alternativa gerada. Para Ryan Lincon usar audio/RYN01_REF.m4a, voz oficial enviada por Lucas em 26/12/2026. Não trocar sem orientação do autor. M02 é o companheiro de Thomas e também referencia o líder dos mercadores. M03 é o chamado do túnel. V08 é a proposta para a menina da maçã. Registre os códigos nas pautas de dublagem.
3. Os intervalos em segundos apontam para a fonte. A gravação original contém apenas o texto ouvido. Para novas frases, preparar as falas por personagem e usar uma nova interpretação aprovada pelo autor. Uma amostra sozinha não cria uma voz sintetizável.
4. Para reutilizar trechos, trabalhe sobre cópias e deixe efeitos de túnel, eco e distância na mixagem da cena. Ajuste os cortes e as legendas à fala. Verifique o resultado em volume de celular.
5. Ao incorporar novas vozes, preserve os arquivos e IDs publicados. Use ID novo para outra interpretação. Preencha todos os campos do JSON, inclusive SHA-256 do áudio e origem. Só marque uma voz oficial após decisão do autor. Execute python3 vozes/montar.py e confira as mudanças. Para gerar um player independente use python3 vozes/montar.py --portatil Banco_de_Vozes.html.

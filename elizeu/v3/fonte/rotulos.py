import json
N=['Órbita 360°','Caminhada','Corrida','Esquiva','Recolher','Oferecer','Oração','Leitura','Escuta','Salto','Corte','Guarda']
D=['Comparar capuz, placas e cruz a cada oitavo de volta.','Conferir contato, transferência de peso, passagem e novo apoio.','Alternar impulsão, voo e recepção. O tronco toma a frente.','Abrir a base antes de levar o peso para o lado.','Abaixar o centro de massa e levar a mão até a fruta.','Estender o braço sem perder o apoio do joelho.','Unir as mãos antes de baixar o elmo e sustentar a pausa.','Manter o livro apoiado e seguir as linhas com o capacete.','O elmo se volta para o chamado antes dos ombros.','Flexionar na saída e amortecer o peso ao voltar ao solo.','Antecipar acima da cabeça e concluir o arco à frente do corpo.','Erguer o punho e manter a lâmina entre o corpo e a ameaça.']
N+=['Sinal','Recuo','Respirar','Medo']
D+=['Abrir a palma e segurar a ação.','Ceder espaço ao perigo.','Baixar o elmo e recuperar o fôlego.','A mão treme antes da decisão.']
def stamp(n):return '0:00:%05.2f'%(n/24)
A=[];k=0
with open('rotulos.ass','w') as f:
 f.write("""[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: H,Barlow Condensed,49,&H00241A19,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,7,41,30,53,1
Style: S,Lato,18,&H00342B91,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,2,0,1,0,0,7,42,30,32,1
Style: R,Lato,17,&H00241A19,&H000000FF,&H00000000,&H00000000,-1,0,0,0,100,100,2,0,1,0,0,9,42,38,32,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")
 for i,n in enumerate([144,96,72,72,96,72,84,84,72,72,96,72,60,60,72,84]):
  A.append(dict(nome=N[i],inicio=k+1,fim=k+n,nota=D[i]))
  for sty,txt in [('H',N[i].upper()),('S','ELIZEU   /   %02d'% (i+1)),('R','LvR   /   MOVIMENTO     03')]:
   f.write(f'Dialogue: 0,{stamp(k)},{stamp(k+n)},{sty},,0,0,0,,{txt}\n')
  k+=n
json.dump(A,open('../estudo/planos.json','w'),ensure_ascii=False,indent=2)

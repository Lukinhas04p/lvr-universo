def clock(t):
 a=int(round(float(t)*1000));return '00:00:%02d,%03d'%divmod(a,1000)
with open('ep/Falas.srt','w') as srt,open('ep/Dublagem.txt','w') as txt:
 txt.write('ELIZEU • O GUERREIRO SANTIFICADO\nO Demônio do Medo | Pedra Alta | Abertura • 53 segundos\n\nAs faixas começam em 00:00. Gravar as falas separadamente, mantendo o silêncio do início para facilitar o encaixe.\n\n')
 for i,l in enumerate(open('ep/dialogo.tsv')):
  a,b,name,t=l.strip().split('\t')
  srt.write(f'{i+1}\n{clock(a)} --> {clock(b)}\n{t}\n\n')
  txt.write(f'{a} – {b} s  •  {name.upper()}\n{t}\n\n')
 txt.write('Carregador • apressado, desvia de Elizeu.\nMenina • surpresa e gratidão.\nLíder • chama de longe, recupera o fôlego e baixa a voz.\nElizeu • voz firme e gentil, sem medo.\nMineiro • custa a falar. Pausa antes da última frase.\n\nO medo de Elizeu só aparece depois, quando o demônio assume a forma do irmão e o acusa.\n')

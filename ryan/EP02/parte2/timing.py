subs=[
(1,3.5,'Minha cama…'),
(4,7.6,'Ah, não. Eu morri de novo.'),
(8,11.9,'Uma montanha nas costas e o que me dói é o pescoço.'),
(12.3,14.7,'Tenho que trocar esse travesseiro.'),
(15.7,18.7,'Quanto tempo eu fiquei fora dessa vez?'),
(19,22.6,'Eu assei esse pão na manhã em que saí.'),
(23,26.2,'Uns três dias… pelo menos.'),
(26.7,30.6,'Uma vez eu voltei e a vela ainda tava acesa.'),
(31,34.6,'É sempre aqui. Morro onde for, acordo em casa.'),
(35,38.4,'E a mesma cara de dezoito anos.'),
(38.8,42.5,'Imortalidade… Aqui só o pão envelhece.'),
(44,46.9,'Espera… o cristal.'),
(48,51.4,'Esse aqui eu nunca abri.'),
(52.1,56.4,'Página quarenta e dois. Uma ponte de madeira…'),
(56.7,59.2,'…sobre dois pilares de pedra.'),
(61.5,64.6,'Dois pilares. Até as pedras estão no lugar.'),
(65,67.6,'Mas eu nunca vi essa página…'),
(68,71.5,'Navegação… enxertos… encaixes de madeira…'),
(72,75.8,'Funcionou. Eu conheço todos esses livros.'),
(76.4,79.5,'Então vamos lá. Quem me amaldiçoou?'),
(80.5,83.7,'Nada. Claro. Escondido por magia.'),
(84,87.8,'Justo o único capítulo que me interessava.'),
(91,94.6,'Dá pra ver até as torres de Valéris daqui.'),
(96,99.9,'Se eu desviasse um pouco da água ali embaixo…'),
(100.2,103.6,'Dava pra abastecer uma aldeia inteira.'),
(104.1,106.2,'Ué… cadê as minhas alfaces?'),
(107,110.3,'Ah. Eu tô plantando alface pra coelho.'),
(111.4,114.6,'Muito bem. Hoje eu resolvo isso.'),
(118.4,121.4,'Sem fresta embaixo. Portão nivelado.'),
(122,124.4,'Quero ver entrar agora.'),
(126.2,128.7,'…Tinha que ter tirado ele primeiro.'),
(129.1,132.6,'Fiz um restaurante. Com mesa reservada.'),
(133,136.4,'Essa aí eu deixo pra ele. Já tá mordida.'),
(140.6,144.5,'Engraçado… eu sei quanto tempo vive um carvalho.'),
(145.2,149.4,'Mas já perdi a conta de quantos anos eu tenho.'),
(151,153.6,'Amanhã eu faço as contas.')]
def stamp(t):
 return '00:%02d:%02d,%03d'%(t//60,t%60,round(t*1000)%1000)
if __name__=='__main__':
 with open('Ryan_Parte2.srt','w') as s,open('Ryan_Parte2_Falas.txt','w') as f:
  f.write('RYAN LINCON   /   EP02   •   O REFÚGIO\nTempos a partir do primeiro quadro da parte 2. Fala consigo mesmo, sem narrar para o público.\n')
  for i,(a,b,v) in enumerate(subs):
   if i in [0,4,11,19,22,25,32]:f.write('\n'+{0:'QUARTO • acordando dolorido, humor seco',4:'TEMPO • primeiro intrigado, depois resignado',11:'BIBLIOTECA • testa uma suspeita, surpresa crescente',19:'O SEGREDO • esperança e decepção contida',22:'VARANDA • pensando em voz baixa',25:'HORTA • ironia e uma pausa antes de perceber o erro',32:'CARVALHO • sereno, sonolento'}[i]+'\n\n')
   s.write(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{v}\n\n')
   f.write(f'{stamp(a)[3:-2]} – {stamp(b)[3:-2]}   {v}\n')

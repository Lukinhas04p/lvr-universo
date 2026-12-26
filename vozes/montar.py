"""Execute com Python 3 no acervo local. Gera o player e o índice da pasta."""
from pathlib import Path
import json,hashlib,base64,sys
root=Path(__file__).resolve().parent
data=json.loads((root/'catalogo.json').read_text('utf8'))
assert len({r['id'] for r in data})==len(data)
md=['# Terras Eternas • Banco de vozes','', 'Abra [index.html](index.html) em uma cópia local para buscar, ouvir e baixar os áudios. No GitHub, os códigos abaixo levam aos áudios. [Catálogo em JSON](catalogo.json) · [Instruções de produção](SKILL.md).','', 'Cada código representa uma referência sonora. Uma mesma pessoa pode interpretar vários papéis. Os nomes sugeridos são provisórios. Ryan Lincon tem a referência oficial RYN01_REF.','', 'V01 a V08 seguem a ordem do teste da feira. Nas oito gravações, o texto é o anúncio das maçãs, peras, uvas e mel. A frase “Venham” aparece no início. Para outras falas, gravar com a voz correspondente.','']
for cat in dict.fromkeys(r['categoria'] for r in data):
 md+=['## '+cat,'','| Ouvir | Referência | Decisão | Aplicação |','|---|---|---|---|']
 for r in data:
  if r['categoria']==cat:md+=['| [{id}]({arquivo}) | {nome} | {estado} | {uso} |'.format(**r)]
 md+=['']
for r in data:
 path=root/r['arquivo']
 b=path.read_bytes()
 if hashlib.sha256(b).hexdigest()!=r['sha256']:raise ValueError(str(path))
 if '--portatil' in sys.argv:r['src']=('data:audio/mp4;base64,' if path.suffix=='.m4a' else 'data:audio/mpeg;base64,')+base64.b64encode(b).decode()
html=(root/'player.template').read_text('utf8').replace('/*DADOS*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
if '--portatil' in sys.argv:Path(sys.argv[-1]).write_text(html,'utf8')
else:
 (root/'index.html').write_text(html,'utf8')
 (root/'README.md').write_text('\n'.join(md),'utf8')

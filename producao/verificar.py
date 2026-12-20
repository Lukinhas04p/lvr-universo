"""Verifica as fontes do teste de Pedra Alta, sem dependências externas."""
from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]
el = root / 'elizeu'
fichas = json.loads((el / '05_Producao/Indice.json').read_text(encoding='utf8'))['fichas']
def exigir(cond, erro):
    if not cond:
        raise SystemExit(erro)
ids = [d['id'] for d in fichas]
exigir(len(ids) == len(set(ids)) and len(ids) >= 40, 'IDs repetidos ou fichas faltando')
for f in [root / p for p in ('MUNDO.md','producao/DIRECAO.md','ryan/ryan-olhar-poster.webp','ryan/ryan-santuario.webp')] + [el / p for d in fichas for p in d['arquivos']]:
    exigir(f.is_file() and f.stat().st_size > 0, f'Arquivo ausente ou vazio: {f}')
planos = sorted((d['inicio'],d['fim']) for d in fichas if 'inicio' in d)
exigir(len(planos)==11 and [q for a,b in planos for q in range(a,b+1)]==list(range(420)), 'Lacuna ou sobreposição no teste')
print(f'{len(ids)} fichas, 11 planos, 420 quadros. Referências encontradas.')

#!/usr/bin/env python3
"""Busca nas traduções. Uso: grep_pt.py [--pt REGEX] [--en REGEX] [--lotes b010-b019] [--max N]
Imprime lote, id, en, es, pt (JSON) das unidades que casam (todas as condições, sem diferenciar caixa)."""
import sys, json, re, glob, argparse
a = argparse.ArgumentParser(); a.add_argument('--pt'); a.add_argument('--en'); a.add_argument('--lotes'); a.add_argument('--max', type=int, default=200)
o = a.parse_args()
fs = sorted(glob.glob('work/batches/b*.jsonl'))
if o.lotes:
    x, y = o.lotes.split('-'); fs = [f for f in fs if x <= f.split('/')[-1][:4] <= y]
n = 0
for f in fs:
    b = f.split('/')[-1][:4]; out = json.load(open(f'work/out/{b}.json', encoding='utf-8'))
    for l in open(f, encoding='utf-8'):
        u = json.loads(l); pt = out.get(str(u['id']), '')
        if o.pt and not re.search(o.pt, pt, re.I): continue
        if o.en and not re.search(o.en, u['en'], re.I): continue
        print(json.dumps({'lote': b, 'id': u['id'], 'en': u['en'], 'es': u['es'], 'pt': pt}, ensure_ascii=False)); n += 1
        if n >= o.max: print(f'... (parou em {o.max})'); sys.exit()
print(f'{n} resultados', file=sys.stderr)

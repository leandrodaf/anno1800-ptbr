#!/usr/bin/env python3
"""Gera unidades únicas (EN+ES) em ordem de GUID e divide em lotes."""
import sys, json, re, os, collections
sys.path.insert(0, os.path.dirname(__file__)); from load import load
en = load('src/texts_english.xml'); es = load('src/texts_spanish.xml')
units = {}  # en text -> unit
for g in sorted(en):
    t = en[g]
    u = units.get(t)
    if u is None:
        u = units[t] = {'id': len(units), 'en': t, 'es': es.get(g, ''), 'guids': []}
    u['guids'].append(g)
U = list(units.values())
os.makedirs('work', exist_ok=True)
json.dump({u['id']: u['guids'] for u in U}, open('work/unit_guids.json', 'w'))
# lotes por volume de palavras, mantendo ordem (contexto de missões fica junto)
TARGET = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
os.makedirs('work/batches', exist_ok=True)
b, words, n = [], 0, 0
def flush():
    global b, words, n
    if not b: return
    with open(f'work/batches/b{n:03d}.jsonl', 'w', encoding='utf-8') as f:
        for u in b: f.write(json.dumps({'id': u['id'], 'en': u['en'], 'es': u['es']}, ensure_ascii=False) + '\n')
    n += 1; b = []; words = 0
for u in U:
    b.append(u); words += len(u['en'].split())
    if words >= TARGET: flush()
flush()
print('unidades', len(U), 'lotes', n)

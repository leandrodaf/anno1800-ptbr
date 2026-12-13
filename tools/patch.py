#!/usr/bin/env python3
"""Aplica correções {id: novo_texto} (arquivo JSON) em work/out/bNNN.json. Uso: patch.py bNNN correcoes.json"""
import sys, json
b, c = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
p = f'work/out/{b}.json'; d = json.load(open(p, encoding='utf-8'))
ids = set(json.loads(l)['id'] for l in open(f'work/batches/{b}.jsonl', encoding='utf-8'))
bad = [k for k in c if int(k) not in ids]
if bad: sys.exit(f'ids fora do lote: {bad[:5]}')
d.update(c); json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('corrigidos', len(c))

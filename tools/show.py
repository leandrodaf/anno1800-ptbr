#!/usr/bin/env python3
"""Mostra unidades de um lote (EN/ES e PT se já existir) + termos do glossário que aparecem nelas.
Uso: show.py bNNN INICIO FIM   (índices de linha no lote, FIM exclusivo)"""
import sys, json, re, os
b, s, e = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
src = [json.loads(l) for l in open(f'work/batches/{b}.jsonl', encoding='utf-8')][s:e]
gl = json.load(open('work/glossary.json', encoding='utf-8')) if os.path.exists('work/glossary.json') else {}
pt = {}
p = f'work/out/{b}.json'
if os.path.exists(p): pt = json.load(open(p, encoding='utf-8'))
text = ' '.join(u['en'] for u in src)
hits = {k: v for k, v in gl.items() if re.search(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', text, re.I)}
if hits:
    print('=== GLOSSÁRIO (obrigatório) ===')
    for k in sorted(hits, key=str.lower): print(f'{k} => {hits[k]}')
print(f'=== UNIDADES {s}..{min(e, s+len(src))-1} de {b} ===')
for u in src:
    print(json.dumps({'id': u['id'], 'en': u['en'], 'es': u['es'], **({'pt': pt[str(u['id'])]} if str(u['id']) in pt else {})}, ensure_ascii=False))

#!/usr/bin/env python3
"""Mostra contexto de uso de um termo nos textos. Uso: glossfor.py "termo" [N]"""
import sys, json, glob, re
t = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 6
pat = re.compile(r'(?<![A-Za-z])' + re.escape(t) + r'(?![A-Za-z])')
k = 0
for f in sorted(glob.glob('work/batches/*.jsonl')):
    for l in open(f, encoding='utf-8'):
        u = json.loads(l)
        if u['en'] != t and pat.search(u['en']):
            print('EN:', u['en'][:300]); print('ES:', u['es'][:300]); print('--'); k += 1
            if k >= n: sys.exit()

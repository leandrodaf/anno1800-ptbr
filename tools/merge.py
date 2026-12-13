#!/usr/bin/env python3
"""Junta work/out/parts/bNNN_*.json em work/out/bNNN.json. Uso: merge.py bNNN"""
import sys, json, glob
b = sys.argv[1]; out = {}
for f in sorted(glob.glob(f'work/out/parts/{b}_*.json')):
    out.update(json.load(open(f, encoding='utf-8')))
json.dump(out, open(f'work/out/{b}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print('juntados', len(out))

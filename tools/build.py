#!/usr/bin/env python3
"""Monta texts_english.xml substituindo pelo PT-BR (json GUID->texto). Mantém o resto em inglês."""
import json, re, sys, html
src, tr_json, out = sys.argv[1:4]
tr = {int(k): v for k, v in json.load(open(tr_json, encoding='utf-8')).items()}
t = open(src, encoding='utf-8-sig').read()
n = 0
def rep(m):
    global n
    g = int(m.group(2))
    if g in tr:
        n += 1
        return m.group(1) + tr[g] + m.group(4)
    return m.group(0)
t = re.sub(r'(<Text>\s*<GUID>(\d+)</GUID>\s*<Text>)(.*?)(</Text>\s*</Text>)', rep, t, flags=re.S)
open(out, 'w', encoding='utf-8', newline='').write(t)
print('substituídos', n, 'de', len(tr))

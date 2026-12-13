#!/usr/bin/env python3
"""Gera o mod a partir do texts_english.xml ATUAL do jogo + memória de tradução.
Só usa a tradução se a impressão digital do EN da memória bater com o EN atual (senão fica em inglês, nunca em branco).
Uso: build_mod.py <pasta_do_mod>"""
import sys, os, re, json, hashlib
sys.path.insert(0, os.path.dirname(__file__))
tm = {int(k): v for k, v in json.load(open('translations/ptbr.json', encoding='utf-8')).items()}
t = open('src/texts_english.xml', encoding='utf-8').read()
stat = {'pt': 0, 'en_desatualizado': 0, 'en_sem_traducao': 0}
def rep(m):
    g = int(m.group(2)); cur = m.group(3); v = tm.get(g)
    if v and v['h'] == hashlib.sha1(cur.encode('utf-8')).hexdigest()[:16]: stat['pt'] += 1; return m.group(1) + v['pt'] + m.group(4)
    stat['en_desatualizado' if v else 'en_sem_traducao'] += 1; return m.group(0)
t = re.sub(r'(<Text>\s*<GUID>(\d+)</GUID>\s*<Text>)(.*?)(</Text>\s*</Text>)', rep, t, flags=re.S)
out = os.path.join(sys.argv[1], 'data/config/gui/texts_english.xml')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8', newline='').write(t)
print(stat)

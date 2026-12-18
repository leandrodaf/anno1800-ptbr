#!/usr/bin/env python3
"""Gera o mod a partir da memória de tradução (translations/ptbr.json) e do texts_english.xml ATUAL do jogo.

Formato: um único ModOp "add" em /TextExport/Texts com as entradas traduzidas. O jogo usa a última
entrada de cada GUID, então a tradução sobrepõe o inglês; o que não estiver no mod continua em inglês
(nunca fica em branco, mesmo depois de uma atualização do jogo).

Só entra a tradução cuja impressão digital do EN bate com o EN atual (texto alterado pelo jogo
fica em inglês até ser retraduzido).
Sem o src/ (no GitHub Actions, por exemplo), usa translations/en_index.json: para cada GUID do inglês atual, só a
impressão digital do texto (nenhum texto da Ubisoft). O índice é regravado sempre que o build roda com o src/,
então o resultado é idêntico nos dois casos.
Uso: build_mod.py <pasta_do_mod> [versao]   (versão padrão: arquivo VERSION)"""
import sys, os, re, json, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from load import load

H = lambda t: hashlib.sha1(t.encode('utf-8')).hexdigest()[:16]
dest = sys.argv[1]
version = sys.argv[2] if len(sys.argv) > 2 else open('VERSION').read().strip()
tm = {int(k): v for k, v in json.load(open('translations/ptbr.json', encoding='utf-8')).items()}
INDICE = 'translations/en_index.json'
if os.path.exists('src/texts_english.xml') and not os.environ.get('SO_INDICE'):
    enh = {g: H(t) for g, t in load('src/texts_english.xml').items()}
    with open(INDICE, 'w', encoding='utf-8', newline='\n') as f:
        json.dump({str(g): enh[g] for g in sorted(enh)}, f, indent=0)
        f.write('\n')
    origem = 'src/texts_english.xml'
else:
    enh = {int(k): v for k, v in json.load(open(INDICE, encoding='utf-8')).items()}
    origem = INDICE
# Ajustes de apresentação aplicados só no mod (não são tradução de texto):
# 17344 = nome do idioma "English" no menu de opções -> aparece como Português (Brasil).
OVERRIDES = {17344: 'Português (Brasil)'}
stat = {'pt': 0, 'en_desatualizado': 0, 'en_sem_traducao': 0}
parts = []
for g in sorted(enh):
    v = tm.get(g)
    if g in OVERRIDES:
        stat['pt'] += 1
        parts.append(f'    <Text>\r\n      <GUID>{g}</GUID>\r\n      <Text>{OVERRIDES[g]}</Text>\r\n    </Text>\r\n')
    elif v and v['h'] == enh[g]:
        stat['pt'] += 1
        parts.append(f'    <Text>\r\n      <GUID>{g}</GUID>\r\n      <Text>{v["pt"]}</Text>\r\n    </Text>\r\n')
    else:
        stat['en_desatualizado' if v else 'en_sem_traducao'] += 1

doc = ('<ModOps>\r\n  <ModOp Type="add" Path="/TextExport/Texts">\r\n'
       + ''.join(parts) + '  </ModOp>\r\n</ModOps>\r\n')
out = os.path.join(dest, 'data/config/gui/texts_english.xml')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8', newline='').write(doc)

info = {
    "Anno": 7,
    "Version": version,
    "ModID": "traducao-ptbr-completa",
    "Category": {"English": "Translation"},
    "ModName": {"English": "Tradução PT-BR completa (Português do Brasil)"},
    "Description": {"English": "Tradução completa do Anno 1800 e DLCs para português do Brasil, feita comparando o inglês original com a localização oficial em espanhol, com glossário e revisão. Depois de ativar, escolha Português (Brasil) em Opções > Idioma."},
    "CreatorName": "leandrodaf",
    "CreatorContact": "https://github.com/leandrodaf/anno1800-ptbr",
    "ModioResourceId": 6592069,
    "LoadAfterIds": ["*"],
}
json.dump(info, open(os.path.join(dest, 'modinfo.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

import xml.dom.minidom as minidom
minidom.parse(out)
print(stat, '| xml ok |', out, '| inglês de', origem)

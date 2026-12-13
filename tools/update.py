#!/usr/bin/env python3
"""Atualização incremental da tradução quando o jogo muda.

Memória de tradução: translations/ptbr.json = {GUID: {"h": impressão digital (sha1) do EN traduzido, "pt": tradução}}
                     translations/SOURCE_BUILD = build da Steam usada.
O texto EN original (da Ubisoft) não vai para o repositório: fica em work/snapshots/<build>/ só na máquina local,
para mostrar ao tradutor o "antes" de um texto alterado.

  update.py tm            -> (re)gera a memória a partir de work/out/*.json + work/unit_guids.json
  update.py extract       -> extrai texts_english/spanish atuais do jogo para src/ (versão mais nova nos RDAs)
  update.py diff          -> compara src/ com a memória; gera work/update/u000.jsonl... só com o que mudou
  update.py apply         -> aplica work/update/out/*.json na memória
Em cada etapa imprime um resumo."""
import sys, os, json, glob, re, hashlib, shutil
def H(t): return hashlib.sha1(t.encode('utf-8')).hexdigest()[:16]
sys.path.insert(0, os.path.dirname(__file__))
from load import load
TM = 'translations/ptbr.json'
GAME = os.path.expanduser('~/.local/share/Steam/steamapps/common/Anno 1800/maindata')
MANIFEST = os.path.expanduser('~/.local/share/Steam/steamapps/appmanifest_916440.acf')

def buildid():
    m = re.search(r'"buildid"\s+"(\d+)"', open(MANIFEST).read()); return m.group(1) if m else '?'

def load_tm(): return {int(k): v for k, v in json.load(open(TM, encoding='utf-8')).items()} if os.path.exists(TM) else {}
def save_tm(tm):
    os.makedirs('translations', exist_ok=True)
    json.dump({str(k): tm[k] for k in sorted(tm)}, open(TM, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def snapshot():
    d = f'work/snapshots/{buildid()}'; os.makedirs(d, exist_ok=True)
    for f in ('texts_english.xml', 'texts_spanish.xml'): shutil.copy(f'src/{f}', d)

cmd = sys.argv[1]
if cmd == 'tm':
    ug = json.load(open('work/unit_guids.json'))
    en = load('src/texts_english.xml'); tm = load_tm(); n = 0
    for f in glob.glob('work/out/b*.json'):
        for uid, pt in json.load(open(f, encoding='utf-8')).items():
            for g in ug[uid]:
                tm[g] = {'h': H(en[g]), 'pt': pt}; n += 1
    save_tm(tm); open('translations/SOURCE_BUILD', 'w').write(buildid() + '\n'); snapshot()
    print('memória:', len(tm), 'GUIDs; build', buildid())

elif cmd == 'extract':
    import rda
    latest = {}
    files = sorted(glob.glob(GAME + '/data*.rda'), key=lambda p: int(re.search(r'data(\d+)', p).group(1)))
    for p in files:
        for name, info in rda.entries(p):
            if name in ('data/config/gui/texts_english.xml', 'data/config/gui/texts_spanish.xml'):
                latest[name] = (p, info)
    for name, (p, info) in latest.items():
        open('src/' + os.path.basename(name), 'wb').write(rda.read(p, info)); print(name, '<-', os.path.basename(p))
    print('build atual', buildid())

elif cmd == 'diff':
    en = load('src/texts_english.xml'); es = load('src/texts_spanish.xml'); tm = load_tm()
    by_h = {}
    for g, v in tm.items(): by_h.setdefault(v['h'], v['pt'])
    old = {}
    sb = open('translations/SOURCE_BUILD').read().strip() if os.path.exists('translations/SOURCE_BUILD') else ''
    if os.path.exists(f'work/snapshots/{sb}/texts_english.xml'): old = load(f'work/snapshots/{sb}/texts_english.xml')
    same = reused = 0; todo = []
    for g in sorted(en):
        t = en[g]
        if g in tm and tm[g]['h'] == H(t): same += 1; continue
        if H(t) in by_h and g not in tm:  # texto novo idêntico a um já traduzido
            tm[g] = {'h': H(t), 'pt': by_h[H(t)]}; reused += 1; continue
        item = {'id': g, 'en': t, 'es': es.get(g, '')}
        if g in tm: item['old_en'] = old.get(g, '(texto anterior indisponível)'); item['old_pt'] = tm[g]['pt']
        todo.append(item)
    removed = [g for g in tm if g not in en]
    save_tm(tm)
    os.makedirs('work/update/out', exist_ok=True)
    for f in glob.glob('work/update/u*.jsonl'): os.remove(f)
    for i in range(0, len(todo), 300):
        with open(f'work/update/u{i//300:03d}.jsonl', 'w', encoding='utf-8') as f:
            for it in todo[i:i+300]: f.write(json.dumps(it, ensure_ascii=False) + '\n')
    ch = sum('old_en' in t for t in todo)
    print(f'iguais {same} | reaproveitados {reused} | alterados {ch} | novos {len(todo)-ch} | removidos do jogo {len(removed)}')
    print(f'lotes de atualização: {(len(todo)+299)//300} em work/update/')

elif cmd == 'apply':
    tm = load_tm(); n = 0
    src = {}
    for f in glob.glob('work/update/u*.jsonl'):
        for l in open(f, encoding='utf-8'): it = json.loads(l); src[it['id']] = it['en']
    for f in glob.glob('work/update/out/u*.json'):
        for g, pt in json.load(open(f, encoding='utf-8')).items():
            tm[int(g)] = {'h': H(src[int(g)]), 'pt': pt}; n += 1
    save_tm(tm); open('translations/SOURCE_BUILD', 'w').write(buildid() + '\n'); snapshot()
    print('aplicados', n, '| memória', len(tm))

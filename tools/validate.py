#!/usr/bin/env python3
"""Valida traduções de um lote.
Uso: validate.py work/batches/bNNN.jsonl work/out/bNNN.json
Saída: 'OK n/n' ou a lista de problemas (id: motivo). Código de saída 1 se houver problema."""
import sys, json, re, collections
# textos quebrados no EN do jogo (só o marcador); nesses casos a referência é o ES
PLACEHOLDER = re.compile(r'Â§--\d+--Â§')

def brackets(s):
    """Expressões [..] de nível superior, balanceadas."""
    out, depth, start = [], 0, None
    for i, c in enumerate(s):
        if c == '[':
            if depth == 0: start = i
            depth += 1
        elif c == ']' and depth:
            depth -= 1
            if depth == 0: out.append(s[start:i + 1])
    return out, depth

def tokens(s):
    br, _ = brackets(s)
    rest = s
    for b in br: rest = rest.replace(b, ' ', 1)
    tags = re.findall(r'&lt;.*?&gt;', rest)
    rest2 = re.sub(r'&lt;.*?&gt;', ' ', rest)
    ph = re.findall(r'%l?[sdif]|\{[A-Za-z_]*\}', rest2)
    ents = re.findall(r'&[a-z]+;|&#\d+;', re.sub(r'&lt;.*?&gt;', ' ', rest2))
    norm = lambda t: re.sub(r'\s+', '', t)
    return collections.Counter([norm(b) for b in br] + [norm(t) for t in tags] + ph + ents)

def check(en, pt):
    p = []
    if not isinstance(pt, str): return ['não é texto']
    if en.strip() and not pt.strip(): p.append('vazio')
    te, tp = tokens(en), tokens(pt)
    if te != tp:
        falta = te - tp; sobra = tp - te
        if falta: p.append('marcação faltando: ' + '; '.join(list(falta.elements())[:4]))
        if sobra: p.append('marcação a mais/alterada: ' + '; '.join(list(sobra.elements())[:4]))
    if brackets(pt)[1] != brackets(en)[1]: p.append('colchetes desbalanceados')
    bad = re.sub(r'&lt;|&gt;|&amp;|&quot;|&apos;|&#\d+;', '', pt)
    if '<' in bad or '>' in bad: p.append('use &lt; &gt; escapados, nunca < > crus')
    if '&' in bad and '&' not in re.sub(r'&lt;|&gt;|&amp;|&quot;|&apos;|&#\d+;', '', en): p.append('& cru: escreva &amp;')
    if en.endswith('\\') != pt.endswith('\\'): p.append('barra invertida final diferente')
    if en.count('\\n') != pt.count('\\n'): p.append('quantidade de \\n diferente')
    return p

if __name__ == '__main__':
    src = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
    try:
        out = json.load(open(sys.argv[2], encoding='utf-8'))
    except Exception as e:
        print('JSON inválido ou ausente:', e); sys.exit(1)
    probs = []
    for u in src:
        k = str(u['id'])
        if k not in out: probs.append(f'{k}: faltando'); continue
        ref = u['es'] if PLACEHOLDER.fullmatch(u['en'].strip()) and u['es'].strip() else u['en']
        for m in check(ref, out[k]): probs.append(f'{k}: {m}')
    extra = set(out) - {str(u['id']) for u in src}
    if extra: probs.append(f'ids que não são deste lote: {sorted(extra)[:5]}')
    if probs:
        print(f'{len(probs)} PROBLEMAS'); print('\n'.join(probs[:80])); sys.exit(1)
    print(f'OK {len(src)}/{len(src)}')

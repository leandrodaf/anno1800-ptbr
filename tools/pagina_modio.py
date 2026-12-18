#!/usr/bin/env python3
"""Gera a página do mod.io a partir de docs/MODIO.md: dist/pagina/descricao.html e dist/pagina/resumo.txt.

O resumo é a linha depois de "**Resumo (até 250 caracteres):**"; a descrição é tudo depois de "**Descrição:**".
Cobre só o que a página usa: títulos #, ##, ###, listas - e 1., **negrito**, *itálico*, links soltos e parágrafos.
O Action roda este script antes de enviar ao mod.io (tools/modio.py --descricao ... --resumo ...).
Uso: python3 tools/pagina_modio.py
"""
import html
import os
import re
import sys

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FONTE = os.path.join(RAIZ, "docs", "MODIO.md")
SAIDA = os.path.join(RAIZ, "dist", "pagina")


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"(https?://[^\s<]+[^\s<.,;:)])", r'<a href="\1">\1</a>', s)


def converte(md):
    out, lista, par = [], None, []

    def fecha():
        nonlocal lista
        if par:
            out.append("<p>" + inline(" ".join(par)) + "</p>")
            par.clear()
        if lista:
            out.append(f"</{lista}>")
            lista = None

    for linha in md.splitlines():
        t = linha.strip()
        m_tit = re.match(r"(#{1,3}) (.*)", t)
        m_ul = re.match(r"- (.*)", t)
        m_ol = re.match(r"\d+\. (.*)", t)
        if not t:
            fecha()
        elif m_tit:
            fecha()
            n = len(m_tit.group(1))
            out.append(f"<h{n}>{inline(m_tit.group(2))}</h{n}>")
        elif m_ul or m_ol:
            if par:
                out.append("<p>" + inline(" ".join(par)) + "</p>")
                par.clear()
            tipo = "ul" if m_ul else "ol"
            if lista != tipo:
                if lista:
                    out.append(f"</{lista}>")
                out.append(f"<{tipo}>")
                lista = tipo
            out.append(f"<li>{inline((m_ul or m_ol).group(1))}</li>")
        else:
            par.append(t)
    fecha()
    return "\n".join(out) + "\n"


def main():
    with open(FONTE, encoding="utf-8") as f:
        md = f.read()
    m_res = re.search(r"^\*\*Resumo[^*]*\*\*\s*\n(.+)$", md, re.M)
    m_desc = re.search(r"^\*\*Descrição:\*\*\s*\n", md, re.M)
    if not m_res or not m_desc:
        sys.exit("ERRO: docs/MODIO.md sem a linha **Resumo ...** ou **Descrição:**")
    resumo = m_res.group(1).strip()
    descricao = converte(md[m_desc.end():])
    if len(resumo) > 250:
        sys.exit(f"ERRO: o resumo tem {len(resumo)} caracteres (máximo 250)")
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, "descricao.html"), "w", encoding="utf-8") as f:
        f.write(descricao)
    with open(os.path.join(SAIDA, "resumo.txt"), "w", encoding="utf-8") as f:
        f.write(resumo + "\n")
    print(f"página: descrição com {len(descricao)} caracteres, resumo com {len(resumo)}")


if __name__ == "__main__":
    main()

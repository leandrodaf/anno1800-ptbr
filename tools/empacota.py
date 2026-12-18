#!/usr/bin/env python3
"""Confere o mod gerado pelo build_mod.py e monta os dois zips de lançamento, sempre iguais byte a byte.

  dist/release/Traducao-PTBR-Anno1800.zip        para o GitHub: pasta Traducao-PTBR-Anno1800/ com LEIA-ME.txt e logo.jpg
  dist/release/Traducao-PTBR-Anno1800-modio.zip  para o mod.io: o conteúdo do mod na raiz, com logo.jpg

Confere: o XML abre, modinfo.json tem a versão pedida e o ModioResourceId, e não há arquivo de tipo estranho.
Uso: empacota.py <pasta_do_mod> [--versao X.Y.Z]   (versão padrão: arquivo VERSION). Imprime os caminhos dos zips.
"""
import argparse
import json
import os
import sys
import xml.dom.minidom
import zipfile

PASTA = "Traducao-PTBR-Anno1800"
DATA_FIXA = (2026, 12, 13, 0, 0, 0)
TIPOS = {".xml", ".json"}


def arquivos(raiz):
    for d, _, fs in os.walk(raiz):
        for f in fs:
            p = os.path.join(d, f)
            yield os.path.relpath(p, raiz).replace(os.sep, "/"), p


def grava(destino, itens):
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for nome, caminho in sorted(itens):
            info = zipfile.ZipInfo(nome, DATA_FIXA)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(caminho, "rb") as f:
                z.writestr(info, f.read(), compresslevel=9)
    return destino


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mod")
    ap.add_argument("--versao", default=open("VERSION").read().strip())
    a = ap.parse_args()

    erros = []
    mod = list(arquivos(a.mod))
    for nome, p in mod:
        ext = os.path.splitext(nome)[1].lower()
        if ext not in TIPOS:
            erros.append(f"tipo inesperado: {nome}")
        elif ext == ".xml":
            xml.dom.minidom.parse(p)
    info = json.load(open(os.path.join(a.mod, "modinfo.json"), encoding="utf-8"))
    if info.get("Version") != a.versao:
        erros.append(f"modinfo.json tem a versão {info.get('Version')}, esperado {a.versao}")
    if not info.get("ModioResourceId"):
        erros.append("modinfo.json sem ModioResourceId")
    if "data/config/gui/texts_english.xml" not in dict(mod):
        erros.append("falta data/config/gui/texts_english.xml")
    if erros:
        sys.exit("ERRO:\n  " + "\n  ".join(erros))

    extras = [("logo.jpg", "assets/logo.jpg")]
    gh = grava(f"dist/release/{PASTA}.zip",
               [(f"{PASTA}/{n}", p) for n, p in mod + extras + [("LEIA-ME.txt", "assets/LEIA-ME.txt")]])
    mio = grava(f"dist/release/{PASTA}-modio.zip", mod + extras)
    print(f"{len(mod)} arquivos do mod, versão {a.versao}")
    print(gh)
    print(mio)


if __name__ == "__main__":
    main()

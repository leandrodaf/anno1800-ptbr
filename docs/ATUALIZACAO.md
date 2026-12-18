# Quando o Anno 1800 receber atualização

A tradução fica em `translations/ptbr.json`: para cada GUID, a impressão digital (sha1) do inglês que foi traduzido (`h`) — o texto da Ubisoft em si fica só local, em `work/snapshots/` e a tradução (`pt`). `translations/SOURCE_BUILD` guarda a build da Steam usada.

1. `python3 -I tools/update.py extract` — extrai os textos EN/ES atuais do jogo (pega a versão mais nova entre os data*.rda).
2. `python3 -I tools/update.py diff` — compara GUID a GUID:
   - **iguais**: reaproveitados;
   - **reaproveitados**: GUID novo com frase idêntica a uma já traduzida → copia a tradução;
   - **alterados**: o inglês mudou → vai para `work/update/uNNN.jsonl` com `old_en` e `old_pt` (o tradutor ajusta só o que mudou);
   - **novos**: traduzir do zero;
   - **removidos**: ficam na memória (inofensivo).
3. Traduzir/revisar os lotes `work/update/u*.jsonl` (mesmo GUIA e glossário) gerando `work/update/out/uNNN.json` = `{GUID: pt}`; validar com `tools/validate.py`.
4. `python3 -I tools/update.py apply` e depois `python3 -I tools/build_mod.py build/mod` (isso também regrava `translations/en_index.json`, o índice que o GitHub usa).
5. Lançar: mude o `VERSION`, escreva `notas/vX.Y.Z.md`, faça commit (incluindo `translations/`) e crie a tag:
   `git tag -a vX.Y.Z -m "Tradução PT-BR vX.Y.Z" && git push origin main vX.Y.Z`.
   O GitHub Actions gera o mod, cria a release com os zips e envia ao mod.io sozinho.

Garantia: o `build_mod.py` só usa uma tradução se o inglês guardado for **idêntico** ao inglês atual. O que estiver desatualizado ou ausente aparece em inglês, nunca em branco nem com sentido errado.

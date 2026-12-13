# Anno 1800 — Tradução PT-BR

Tradução de fã do **Anno 1800** para **português do Brasil**: todos os ~58 mil textos do jogo (interface, campanha, missões, diálogos, jornais, itens e DLCs).

> O jogo não tem português oficial e a Ubisoft já disse que não vai adicionar. Este projeto preenche essa lacuna.

## Status
✅ **v1.0.0** — 100% dos 58.682 textos do jogo (build Steam 16367353) traduzidos, revisados e validados. Em teste no jogo.

| Etapa | Números |
|---|---|
| Textos únicos traduzidos | 51.139 (de inglês + espanhol) |
| Glossário | ~2.250 termos |
| Correções da revisão independente | 2.031 |
| Correções da passada de consistência | 1.306 (46 decisões em [`docs/CONSISTENCIA.md`](docs/CONSISTENCIA.md)) |
| Erros de marcação (validador) | 0 |

## Como funciona
- Cada texto é traduzido comparando o **inglês original** com a **localização oficial em espanhol**, para entender o sentido real, o tom e o contexto.
- Um **glossário** garante que bens, prédios, populações e mecânicas tenham sempre o mesmo nome.
- Cada lote passa por **tradução + revisão independente**.
- Um **validador automático** garante que nenhuma marcação do jogo (variáveis, ícones, quebras de linha, negrito) seja quebrada.
- Guia de estilo: [`docs/GUIA.md`](docs/GUIA.md).

## Instalação
1. Coloque a pasta do mod em `Documentos/Anno 1800/mods/`.
2. No menu principal, abra **Mods**, ative **Tradução PT-BR completa** e reinicie o jogo.
3. Em Opções → Idioma, escolha **Português (Brasil)** (é o lugar do English; o mod traduz por cima dele).

Desative outras traduções PT-BR — elas substituem os mesmos textos.

## Atualizações do jogo
A tradução é guardada por GUID junto com a impressão digital do texto em inglês que foi traduzido. Quando o jogo muda, só os textos novos ou alterados são retraduzidos; o que estiver desatualizado aparece em inglês, nunca em branco. Ver [`docs/ATUALIZACAO.md`](docs/ATUALIZACAO.md).

## Estrutura
- `tools/` — extrator de arquivos RDA, validador, montador do mod, atualização incremental
- `docs/` — guia de estilo e procedimentos
- `translations/` — a tradução (GUID → texto em português) e o glossário

Os textos originais do jogo **não** fazem parte deste repositório; são extraídos da sua própria instalação.

## Licença
- Código (`tools/`): MIT.
- Tradução (`translations/`, `docs/`): [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt_BR) — use e adapte citando a fonte, sem fins comerciais.

Anno 1800 é marca da Ubisoft. Projeto de fã, sem vínculo com a Ubisoft.

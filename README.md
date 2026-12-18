# Anno 1800 em Português do Brasil 🇧🇷

![Anno 1800 — Tradução completa em português do Brasil](assets/logo.jpg)

Tradução **completa** do Anno 1800 para **português do Brasil**: jogo base, todas as DLCs, campanha, missões, diálogos, jornais, itens e menus. São **58.682 textos**, todos traduzidos.

## ⬇️ [Clique aqui para baixar a tradução](https://github.com/leandrodaf/anno1800-ptbr/releases/latest/download/Traducao-PTBR-Anno1800.zip)

**Jeito mais fácil:** inscreva-se no [mod.io](https://mod.io/g/anno-1800/m/traducao-ptbr-completa) (ou procure *Tradução PT-BR Completa* no menu **Mods** do jogo) — instala sozinho. Depois é só fazer os passos 4 e 5 abaixo.

---

## Como instalar (2 minutos)

### 1. Baixe o arquivo
Clique no link acima. Vai baixar um arquivo chamado **`Traducao-PTBR-Anno1800.zip`**.

### 2. Abra a pasta de mods do jogo
- Aperte as teclas **Windows + R** no teclado.
- Cole isto e aperte **Enter**:
  ```
  %USERPROFILE%\Documents\Anno 1800
  ```
- Vai abrir a pasta do Anno 1800. Se dentro dela **não tiver** uma pasta chamada **`mods`**, crie uma (botão direito → Novo → Pasta → nome `mods`).
- Entre na pasta **`mods`**.

> Não abriu? Abra o **Explorador de Arquivos** → **Documentos** → **Anno 1800**. (Se você usa OneDrive, a pasta Documentos pode estar dentro do OneDrive.)

### 3. Coloque a tradução lá dentro
Clique com o botão direito no arquivo `.zip` que você baixou → **Extrair tudo** → escolha a pasta **`mods`**.

No fim tem que ficar assim:
```
Documentos
└── Anno 1800
    └── mods
        └── Traducao-PTBR-Anno1800
            ├── data
            ├── modinfo.json
            └── LEIA-ME.txt
```
⚠️ A pasta `Traducao-PTBR-Anno1800` tem que estar **direto** dentro de `mods` — não pode ficar uma pasta dentro de outra pasta com o mesmo nome.

### 4. Ative no jogo
1. Abra o Anno 1800.
2. No menu principal, clique em **Mods**.
3. Se pedir para ativar os mods / aceitar os termos, aceite.
4. Ative **Tradução PT-BR completa**.
5. **Feche o jogo e abra de novo.**

### 5. Escolha o idioma
Em **Opções → Idioma**, escolha **Português (Brasil)**. Pronto! 🎉

### Como fica no jogo
![Interface do jogo em português](assets/galeria1_cidade_ptbr.jpg)

---

## Deu problema?

| O que aconteceu | Solução |
|---|---|
| Continua tudo em inglês | Confira se o mod está **ativado** no menu **Mods** e se você **reiniciou** o jogo. Confira o idioma em Opções → Idioma. |
| O mod não aparece no menu Mods | A pasta está no lugar errado. Veja o desenho do passo 3: `mods\Traducao-PTBR-Anno1800\modinfo.json`. |
| Aparece misturado com outra tradução | **Desative outras traduções PT-BR** no menu Mods (por exemplo a da TupiCode). Só pode ter uma ativa. |
| Não tem a opção "Português (Brasil)" | A tradução não carregou: volte ao passo 4. |
| Steam Deck / Linux | A pasta fica dentro do Proton: `~/.local/share/Steam/steamapps/compatdata/916440/pfx/drive_c/users/steamuser/Documents/Anno 1800/mods` |

Achou um texto errado, estranho ou em inglês? [Abra uma issue](https://github.com/leandrodaf/anno1800-ptbr/issues) dizendo onde aparece (de preferência com print).

> Funciona só com o jogo original (Steam, Ubisoft Connect ou Epic) atualizado.

---

## Como a tradução foi feita
O Anno 1800 não tem português oficial e a Ubisoft já disse que não vai adicionar. Por isso este projeto:

- Traduziu cada texto comparando o **inglês original** com a **localização oficial em espanhol**, para entender o sentido real, o tom e o contexto, e só então escrever o equivalente natural em português do Brasil.
- Usou um **glossário** de ~2.250 termos para que bens, prédios, populações e mecânicas tenham sempre o mesmo nome.
- Passou cada parte por **tradução + revisão independente** e depois por uma **revisão de consistência** do jogo inteiro.
- Conferiu tudo com um **validador automático**, para nenhuma variável, ícone ou formatação do jogo quebrar.
- Não presume o gênero de quem joga.

| Etapa | Números |
|---|---|
| Textos traduzidos | 58.682 (51.139 únicos) |
| Termos no glossário | ~2.250 |
| Correções da revisão | 2.031 |
| Correções de consistência | 1.306 |
| Erros de formatação | 0 |

Guia de estilo: [`docs/GUIA.md`](docs/GUIA.md) · Decisões de consistência: [`docs/CONSISTENCIA.md`](docs/CONSISTENCIA.md)

## Atualizações do jogo
Se o jogo mudar algum texto, ele simplesmente aparece em inglês até a tradução ser atualizada. **Nada fica em branco e nada quebra.** Para quem mantém o projeto: [`docs/ATUALIZACAO.md`](docs/ATUALIZACAO.md).

## Para desenvolvedores
- `tools/` — extrator de arquivos RDA, validador, montador do mod, atualização incremental
- `translations/` — a tradução (GUID → texto) e o glossário
- `docs/` — guia de estilo e procedimentos

Os textos originais do jogo **não** fazem parte deste repositório; são extraídos da sua própria instalação.

## Licença
- Código (`tools/`): MIT.
- Tradução (`translations/`, `docs/`): [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt_BR) — pode usar e adaptar citando a fonte, sem fins comerciais.

Feito por [leandrodaf](https://github.com/leandrodaf). Anno 1800 é marca da Ubisoft; projeto de fã, sem vínculo com a Ubisoft.

## Para quem mantém: como sai uma versão nova
Tudo automático pelo GitHub Actions ([build.yml](.github/workflows/build.yml)):

1. Atualize a tradução (veja [docs/ATUALIZACAO.md](docs/ATUALIZACAO.md)) e rode `python3 -I tools/build_mod.py build/mod`.
2. Mude o arquivo `VERSION` e escreva as notas em `notas/vX.Y.Z.md`.
3. Commit e tag: `git tag -a vX.Y.Z -m "Tradução PT-BR vX.Y.Z" && git push origin main vX.Y.Z`.

O Actions gera o mod só com o repositório (o texto em inglês do jogo não fica aqui: `translations/en_index.json` guarda apenas a impressão digital de cada texto), confere, cria a release com os dois zips e envia o zip ao [mod.io](https://mod.io/g/anno-1800/m/traducao-ptbr-completa) como versão ativa, junto com o resumo e a descrição da página (escritos em `docs/MODIO.md`). O token do mod.io fica no segredo `MODIO_TOKEN` do environment `mod.io` e expira; quando o envio falhar com 401, gere outro em https://mod.io/me/access e rode `gh secret set MODIO_TOKEN --env mod.io --repo leandrodaf/anno1800-ptbr`.


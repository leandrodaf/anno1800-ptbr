# Guia de estilo — Tradução PT-BR do Anno 1800

Objetivo: o jogo deve parecer ter sido localizado oficialmente para o Brasil. Português brasileiro natural, correto e consistente, como numa localização profissional de jogo de estratégia.

## Método
- Leia SEMPRE o inglês (EN) e o espanhol (ES) juntos. O EN é o original; o ES (localização oficial da Ubisoft) mostra como um tradutor profissional entendeu o sentido, o tom e o contexto (gênero, número, quem fala com quem). Quando o EN for ambíguo, o ES costuma desfazer a dúvida.
- Traduza o SENTIDO, não palavra por palavra. Nada de calque do inglês ou do espanhol (cuidado com falsos cognatos do espanhol: "exquisito", "embarazada", "largo", "oficina", "salir"="sair", "partida" ok para jogo salvo).
- Termos do glossário (`work/glossary.json`, mostrado pelo `tools/show.py`) são OBRIGATÓRIOS, inclusive flexões coerentes (plural/singular, maiúscula no início de frase).

## Tom e tratamento
- O jogo fala com o jogador por **você** (o ES usa "tú"; em PT-BR use "você", com verbos na 3ª pessoa: "Você construiu", "Construa").
- Instruções, dicas e objetivos de missão: imperativo de "você" ("Construa 5 casas", "Entregue 20 t de peixe").
- Botões, menus, rótulos e opções: infinitivo ou substantivo, curtos ("Salvar partida", "Carregar", "Opções", "Construir estrada").
- Títulos e rótulos em **caixa de frase** do português ("Carregar partida", não "Carregar Partida"), exceto nomes próprios.
- Diálogos de personagens: século XIX, mas fluentes para o leitor brasileiro de hoje. Mantenha a personalidade de cada um (nobres empolados, piratas grosseiros, operários simples, cientistas excêntricos). Formas de tratamento de época quando o original tiver: "Vossa Majestade", "Vossa Alteza", "senhor", "senhora", "milorde/milady" quando fizer sentido. Personagens tratam o jogador por "você" ou formas de respeito ("o senhor/a senhora") conforme o tom do ES ("usted" → "o senhor/a senhora" ou "você", o que soar natural).
- Humor, trocadilhos e rimas: recrie em português, não traduza literalmente. Jornais (Newspaper): manchetes no estilo de jornal antigo.

## Nomes
- Nomes de pessoas: mantenha (Hannah Goode, Edvard Goode, Willie Wibblesock, Eli Bleakworth, Sir Archibald Blake, Rainha → "a Rainha", Emperor Ketema → "Imperador Ketema").
- Títulos e cargos se traduzem ("Captain" → "Capitão", "Prince" → "Príncipe", "Madame" fica).
- Lugares: traduza os descritivos (Old World → Velho Mundo, New World → Novo Mundo, The Arctic → o Ártico, Cape Trelawney → Cabo Trelawney, Crown Falls → mantenha). Nomes de Enbesa e palavras na língua enbesana (Waha Desher, Kidusi Anitoni, Angereb, Taborime, Biniam…) ficam como estão.
- Jornaleros, Obreros, Artistas (população do Novo Mundo) mantêm a forma do original (já são palavras ibéricas no inglês): Jornaleros, Obreros, Artistas.
- Nomes de navios, itens e especialistas: traduza se forem descritivos ou piadas (o ES costuma indicar); mantenha nomes próprios.

## Marcações — NUNCA alterar
O texto está no formato XML escapado do arquivo do jogo. Copie exatamente:
- Tudo entre colchetes `[...]` (ex.: `[AssetData([RefGuid]) Text]`, `[Conditions QuestCondition Amount]`, `[NotificationContext Value(Area) Area CityName]`). Não traduza nada dentro deles. Pode mudar a posição na frase.
- Tags escapadas `&lt;b&gt;`, `&lt;/b&gt;`, `&lt;br/&gt;`, `&lt;br /&gt;`, `&lt;i&gt;`, `&lt;font ...&gt;`, `&lt;custom-entity ...&gt;`, `&lt;custom-properties .../&gt;`. Mesma quantidade; o texto DENTRO de `&lt;b&gt;...&lt;/b&gt;` é traduzido. Nunca escreva `<` ou `>` crus.
- `&amp;` continua `&amp;`. Placeholders `%s`, `%i`, `%d`, `%ls`, `{ItemGuid}`, `{PlayerName}` etc. intactos.
- `\n` e a barra invertida `\` no fim do texto: mesma quantidade e posição.
- Espaços no início/fim do texto: preserve.
- Textos que são só código, IDs, nomes de arquivo, "DEBUG", textos internos de desenvolvedor ou já iguais em EN e ES por serem nomes: deixe como no EN.

## Inserções dinâmicas e gênero
Os colchetes viram nomes de bens, prédios, ilhas ou jogadores em tempo de execução. Evite artigos/adjetivos que forcem gênero ou número antes deles. Prefira: "Entregue [Amount] de [Produto]", "Produto: [X]", "a ilha [Nome]" em vez de "o [X] foi…". Use a solução do ES como pista.

## Unidades e números
- `t` (toneladas) fica `t`. Moedas: "moedas" (Coins → Moedas). Não altere números. Porcentagem fica igual.

## Tamanho
- Textos de interface: não fique muito mais longo que o EN; o ES serve de referência de tamanho aceitável. Abreviações curtas e claras se necessário ("Prod.", "Máx.", "Mín.").

## Ortografia
- Acordo Ortográfico vigente (ideia, voo, para, pelo). Acentuação correta sempre (ã, õ, ç, é, ê, á, â, í, ó, ô, ú, à).
- Aspas: mantenha as do original.

## Decisões da 1ª leva (valem para todo o jogo)
- **Não presuma o gênero do jogador.** O jogador pode ser homem ou mulher. Ao falar com ele, prefira "você" e construções neutras ("Bem-vindo(a)" NÃO; prefira "Boas-vindas", "Que bom ver você"). Para tratamentos como Gov'nor/Guv/boss/sir/madam dirigidos ao jogador, use formas neutras ("chefia", "Excelência", ou reestruture a frase). Só use gênero quando o original fixar (ex.: "Madam" explícito).
- **Nomes de prédios, bens e mecânicas no meio da frase vão em minúscula** ("construa um teatro de variedades", "o clube privado"), exceto nomes próprios e topônimos (Velho Mundo, Cabo Trelawney). Em títulos/rótulos isolados, só a primeira letra maiúscula.
- Strings cujo EN é só `Â§--NNNNN--Â§`: se o ES tem o texto real (em espanhol, ou texto de jogo que o ES deixou em inglês), traduza a partir do ES mantendo exatamente as marcações do ES (o `validate.py` usa o ES como referência). Se o ES também é só o marcador, está vazio ou é nota interna de desenvolvedor (TODO, TBC, IDs, notas técnicas), mantenha igual ao EN.
- Objetivos de missão: imperativo ("Entregue:", "Proteja:", "Recolha:"), não infinitivo.
- Termos aprovados extras: Pyrphorians = piróforos; Bright Sands = Areias Brilhantes; Quest book = livro de missões.
- Passada de consistência entre lotes: as decisões abaixo valem para todo o jogo; os detalhes e as buscas estão em `docs/CONSISTENCIA.md`.
- **Edifício**, nunca "prédio", para building. **Taverna/taverneiro**, nunca "taberna".
- **Populações e grupos no meio da frase em minúscula**: camponeses, operários, jornaleros, anciãos, piróforos etc. Maiúscula só em nome próprio único (Exposição Universal, Torre Horizonte, Porto de Madame Kahina, Conselho dos Anciãos).
- **Títulos**: cargo antes de nome de personagem com maiúscula (Princesa Qing, Almirante Vicente Silva, Suma Sacerdotisa); cargo sozinho como vocativo em minúscula ("Sim, almirante."); parentesco em minúscula ("o tio Edvard").
- **Tratamentos ao jogador**: Gov'nor/guv/boss/master = "chefia"; dear/dearie = "meu bem"; friend/old pal = "camarada" ou sem vocativo; Steward = "senescal" sem artigo masculino; governor (Enbesa) = "Excelência"; stranger/foreigner = "visitante".
- **Objetivos**: imperativo. "Demolir" é defectivo: use "Derrube:". EITHER/OR = "OU:".
- **Diplomacia**: party = "facção" (grupo de expedição = "grupo").
- **Aspas**: aspas simples do EN continuam simples; a vírgula vai depois da aspa de fechamento.
- **Morale é "o moral"** (masculino); "a moral" é ética.
- **Nomes de DLC e pacotes em caixa de título** ("Pacote Zona de Pedestres", "Sementes da Mudança"); DLC é masculino ("o DLC").
- **Rótulos "All X"** (alvos de efeito de item) são traduzidos ("Todos os bares"), mesmo que o ES os deixe em inglês.
- **Prosperity (ilha) sem artigo**: "a ilha Prosperidade", "contrato de Prosperidade".
- **Verbetes de interface no glossário valem só no seu sentido** (Mate, Survey, Oil, Ash, Diver, Crane, Swift, Collapse, Fire, Skin, Angry...). Em prosa, traduza pelo sentido real.

# Consistência entre lotes: decisões da passada final

Base: notas dos tradutores e revisores dos 82 lotes (`work/notas_agentes.md`) e medição feita com `tools/grep_pt.py` sobre `work/out/b000..b081.json` (contagens de dezembro de 2026; servem de referência, não precisam bater exatamente depois das correções).

Como usar:
- Os comandos abaixo são argumentos de `python3 -I tools/grep_pt.py`. A busca ignora maiúsculas e minúsculas; quando o item depende da caixa, o regex vem envolto em `(?-i:...)`. Use `--max 2000` nas buscas grandes.
- "Casos" lista os ids já medidos (`lote:id`). Corrija com `tools/patch.py bNNN arquivo.json` (texto completo de cada id) e rode `tools/validate.py` no lote.
- Só troque o trecho do item. Quando a busca trouxer falso positivo (outro sentido, nome próprio, citação), deixe como está. As "Exceções" de cada item dizem o que fica.

---

### 1. Taverna, não taberna
- Canônico: **taverna** / **taverneiro** (pub, tavern, publican, innkeeper de estalagem-bar). Hoje: taverna 52, taberna 9.
- Procurar: --pt 'taberna|taberneir' --en 'tavern|innkeeper|publican'
  Casos: b012:10024, b012:10025, b031:23133, b031:23134, b057:36797
- Exceções/contexto: "tabernáculo" (b037:25364) não é taberna. "estalajadeiro" continua valendo para innkeeper de hospedaria (b070).

### 2. Stamp: carimbo (construção) x selo (correio)
- Canônico: **carimbo(s)** para o recurso de construção (Stamp Mode, pastas, salvar, renomear, excluir modelo de layout); **selo(s)** para selos postais (Grande Dérbi Postal, filatelia). Hoje: o uso já está correto em 69 de 70 textos.
- Procurar: --pt '\bselos?\b' --en '\bstamps?\b' (conferir se é o modelo de construção)
  Casos: b005:5345 ("New Stamps", pasta padrão de carimbos, ao lado de "Standard" e "Fan Tribute") → "Novos carimbos"
- Exceções/contexto: carimbo de repartição ou de envelope (hand stamp, b000:432, b065:46081, b079:50553...) continua "carimbo". O marcador `[time stamp]` não se traduz.

### 3. Demolish em objetivos e instruções: Derrube
- Canônico: "demolir" é defectivo (não tem "demulo/demola"). No imperativo, use **Derrube** ("Derrube:", "Derrube as ruínas..."). Infinitivo em botões e menus continua "Demolir" ("Demolir", "Ferramenta de demolição", "Não é possível demolir"). Hoje: Demolir: 1, Demola 4, Derrube 1 em objetivos.
- Procurar: --pt '\b(Demola|Demolam|Demula)\b'  e  --pt '^(&lt;b&gt;)?Demolir\s*:' --en '^(&lt;b&gt;)?Demolish'
  Casos: b012:10002 ("Demolir:" → "Derrube:"), b021:16368 ("Demola:" → "Derrube:"), b027:20268 ("Demola cada" → "Derrube cada"), b018:13535, b018:13588 ("Demola as ruínas/a cidade" → "Derrube...")
- Exceções/contexto: frases com "para demolir", "ao demolir", "demoli-lo" estão certas.

### 4. EITHER / OR nos objetivos: "OU:"
- Canônico: os dois rótulos viram **OU:** (com o negrito e a pontuação do EN). Hoje: OU 5, ESCOLHA 3, OU ENTÃO 2.
- Procurar: --pt 'ESCOLHA|OU ENTÃO' --en '(?-i:EITHER)'
  Casos: b026:19458, b026:19467, b026:19765 ("ESCOLHA:" → "OU:"); b036:24577, b036:24589 ("OU ENTÃO:" → "OU:")
- Exceções/contexto: "Either ... or" no meio de frase continua "Ou ... ou".

### 5. Party na diplomacia: facção
- Canônico: **facção / facções** para o outro jogador ou personagem na diplomacia, direitos comerciais, guerra, alianças e reputação (o ES usa "facción"; feminino, então "Ela também virá..." continua certo). Hoje: facção 18, parte 13 nesse sentido.
- Procurar: --pt '\bpartes?\b' --en '\bpart(y|ies)\b'
  Casos: b001:1923, b001:1924, b001:1932, b001:1935, b001:1942, b001:1970, b001:1974, b003:3386, b008:7756, b008:7757, b008:7807, b008:7863, b019:14550
- Exceções/contexto: party de expedição, busca ou resgate = **grupo** (já correto). Festa = festa. "ambas as partes" (b036:24655) e "a outra parte" em fala de negociação (b041:27355) ficam. "parte" no sentido de porção fica.

### 6. Holiday: depende do contexto
- Canônico: **Natal** só para o DLC/pacote e itens natalinos ("Pacote de Natal", "ornamentos de Natal", "Mimo de Natal"); **férias** para viagem/descanso (turistas, Rainha, Brokeman); **feriado** para bank holiday e dias de folga; **festas** para "Happy Holidays"/"the holidays". Hoje está correto em todos os 46 textos.
- Procurar: --pt 'natal' --en 'holiday' (conferir que é o pacote de fim de ano)
- Exceções/contexto: nenhuma correção pendente; o glossário passa a registrar a dependência de contexto.

### 7. Pieces of Eight
- Canônico: **peças de oito** (nunca "reales de a ocho"). Hoje: 1 ocorrência (b012:10014), correta.
- Procurar: --pt 'reales|real de a ocho' --en 'pieces? of eight'
- Exceções/contexto: nenhuma.

### 8. Craftsman / craftsmen: artífice
- Canônico: **artífice(s)**. "Artesão/Artesãos" é a classe de população (Artisans) e não deve ser usado para craftsman. Hoje: artífice 15, artesão 19.
- Procurar: --pt 'artes.o|artes.os' --en 'craftsm[ae]n\b'
  Casos: b004:4010 ("Greve dos artesãos" → "Greve dos artífices"), b006:6490, b036:24806, b037:25345, b066:46761, b068:48531, b068:48532, b069:48648, b069:48777, b070:48871, b078:50407, b079:50536 (tripulação de expedição: "seus artífices")
- Exceções/contexto: ficam "artesão" em b017:12390 (é um presente de Artisan; "artífice" já está na frase), b010:8676 e b045:29015 (artesãos de feira/aldeia, sentido comum) e nas crônicas de Enbesa (b046:29583, 29589, 29602, b047:29691). "Craftsmanship" = trabalho artesanal/ofício.

### 9. Workforce Assignment
- Canônico: **Alocação de mão de obra**. Hoje: 1 ocorrência (b000:502), correta.
- Procurar: --pt 'tarefa' --en 'workforce assignment'
- Exceções/contexto: nenhuma.

### 10. Radius Building
- Canônico: **Edifício com raio de efeito** (categoria de Prefeitura, Sindicato, Capitania do porto). Hoje: 1 ocorrência (b000:1005), correta.
- Procurar: --pt 'edif.cio de raio' --en 'radius building'
- Exceções/contexto: nenhuma.

### 11. St. Sebastian
- Canônico: **St. Sebastian**, mantido. É nome de cidade de IA, e a regra do projeto mantém esses nomes como no EN (b019). Hoje: 1 ocorrência (b000:402), correta.
- Procurar: --en 'sebastian'
- Exceções/contexto: nenhuma correção.

### 12. Building: edifício, não prédio
- Canônico: **edifício(s)** (glossário: Buildings = Edifícios). Hoje: edifício 435, prédio 44.
- Procurar: --pt '\bpr.dios?\b' --en '\bbuildings?\b'
  Casos: b005:4830, b005:5109, b005:5305, b010:8712, b010:8750, b023:17999, b033:23507, b035:23995, b035:23996, b038:26081, b042:27878, b049:31055, b049:31058, b049:31085, b050:31645, b053:32905, b053:32942, b053:33004, b053:33267, b054:33572, b054:33607, b054:33609, b054:33610, b054:33613, b054:33617, b054:33619, b054:33620, b054:33623, b054:33625, b055:34303, b055:34321, b071:49096, b072:49328, b079:50540, b079:50563, b080:51071, b080:51085, b080:51120, b081:51137
- Exceções/contexto: ajuste a concordância (prédio → edifício, ambos masculinos). Fala muito coloquial de personagem pode manter "prédio" se "edifício" soar artificial, mas tooltips, objetivos e narração usam sempre "edifício". Sem EN "building", "prédio" fica.

### 13. Nomes de edifícios, bens e mecânicas no meio da frase: minúscula
- Canônico: tipo genérico de edifício ou bem em minúscula no meio da frase ("construa um instituto de pesquisa", "o seu porto", "um entreposto comercial", "a fábrica de conservas"). Em rótulo isolado, só a primeira letra maiúscula. Hoje: cerca de 60 textos com maiúscula indevida.
- Procurar: --pt '(?-i:\b(um|uma|o|a|os|as|seu|sua|seus|suas|do|da|dos|das|no|na|nos|nas|ao|à|de|em|novo|nova)\s+(Porto(?! de [A-Z])|Portos|Armazém|Armazéns|Entreposto comercial|Estaleiro|Prefeitura|Sindicato|Instituto de pesquisa|Teatro|Clube|Igreja|Escola|Universidade|Banco(?! de [A-Z])|Taverna|Mercado(?! [A-Z])|Zoológico|Museu|Fábrica|Fábricas|Serraria|Fazenda|Fazendas|Mina|Capitania|Agência|Plataforma|Hangar|Ancoradouro|Píer|Usina|Cervejaria|Padaria|Residência|Hospital|Delegacia|Quartel|Estação)\b)' --max 500
- Exceções/contexto: ficam com maiúscula os nomes próprios de lugar e monumento únicos: **Exposição Universal** (é o evento/monumento, como "a Exposição Universal de Paris"), Torre Horizonte, Torre de Ferro, Palácio Imperial, Porto de Madame Kahina, Porto de Ketema, Porto enbesano de Blake, Entreposto comercial da Baía Apinhada, Banco de Areias Brilhantes, "Mercado Negro" quando for nome de personagem/negócio. Ficam também o início de frase, depois de dois-pontos em rótulo e os títulos de livro/exposição com nome ("Exposição Presos no Gelo"). Não mexa em "Igreja" no sentido de instituição ("a Igreja e o Estado").

### 14. Populações e grupos no meio da frase: minúscula
- Canônico: camponeses, operários, artesãos, engenheiros, investidores, jornaleros, obreros, artistas, exploradores, técnicos, pastores, anciãos, eruditos, turistas e **piróforos** em minúscula no meio da frase (como já está em ~670 + 368 textos). Hoje: 25 populações e 12 "Piróforos" com maiúscula.
- Procurar: --pt '(?-i:[a-zà-ú] (Camponeses|Operários|Artesãos|Engenheiros|Investidores|Exploradores|Técnicos|Pastores|Anciãos|Eruditos|Jornaleros|Obreros)\b)'  e  --pt '(?-i:[a-zà-ú,] (os |dos |aos |pelos )?Pir.for[oa]s?\b)'
  Casos (populações): b000:531, b004:3995, b005:5346, b005:5416, b005:5418, b006:5601, b006:5712, b007:7282, b007:7283, b011:9375, b019:14357, b035:24041, b035:24081, b035:24094, b035:24338, b037:25373, b037:25374, b037:25375, b037:25540, b037:25541, b038:25968, b039:26571, b039:26573, b039:26574, b050:31235
  Casos (piróforos): b005:5191, b005:5192, b005:5193, b005:5195, b005:5356, b007:6744, b007:6746, b007:6750, b007:6889, b007:6896, b007:6901, b007:6902
- Exceções/contexto: "Conselho dos Anciãos" (b038:25968) é nome de instituição e fica com maiúscula. Rótulos de interface que começam pelo nome ("Camponeses: 20") ficam.

### 15. Gênero do jogador: formas neutras
- Canônico: nada de masculino (ou feminino) presumido para quem joga: sem "bem-vindo", "pronto", "sozinho", "preparado", "enganado", "recompensá-lo", "meu amigo", "patrão", "o senhor" etc. dirigidos ao jogador. Use "Boas-vindas", "tudo pronto", "por conta própria", "recompensar você", "Que bom ver você" ou reestruture a frase.
- Procurar (listas de candidatos; ler cada um):
  --pt 'bem-vindo a enbesa' (caso: b036:24492 → "Boas-vindas a Enbesa")
  --pt '\bvoc. (est.|.|foi|ficou|estava|parece|ser.|seja|esteja|fique|continua|anda) (t.o |muito |bem |mesmo |realmente |sempre )?\w+(ado|ido|oso|eiro|inho|pronto|sozinho|louco|maluco|cansado|perdido|obrigado)\b'  (21 candidatos)
  --pt '\bseja (bem-)?\w+(ado|ido|oso|eiro|vindo)\b'  (38 candidatos)
  --pt '\b(sozinho|pronto|preparado|ocupado|enganado)\b' --en '\byou\b'  (104 candidatos)
  --pt '\b(recompens|ajud|lev|convid|cham|encontr|traz|ver|salv)[aáeéií]-lo\b' --en '\byou\b'  (44 candidatos)
  --pt '\b(primog.nito|filho mais velho|irm.o)\b' --en '\beldest\b|\bsibling\b|\bfirstborn\b'
- Exceções/contexto: o gênero fica quando o original fixa a personagem jogável (Madame Kahina na DLC das artistas, Isabel Sarmento na DLC de Yaosca: "Bem-vinda, Isabel" é permitido) ou quando o texto fala de outra pessoa. Falas genéricas de NPC sobre si mesmos podem ficar no masculino genérico quando o ES também usa. "Dearest sibling" = "Querida família"; "eldest" dito ao jogador: tire o vocativo.

### 16. Tratamentos dirigidos ao jogador
- Canônico: Gov'nor / guv / boss / master / chief → **chefia**; dear / dearie / darling / pet → **meu bem**; friend / my friend / old pal / old chap / mate / partner (vocativo ao jogador) → **camarada** ou tire o vocativo; governor (Enbesa) → **Excelência**; foreigner / stranger dito ao jogador → **visitante**. Hoje: chefia 62, patrão 23 (7 para Gov'nor/Guv em b009).
- Procurar: --pt 'patr.o|\bo senhor\b' --en "gov'?nor|\bguv\b|\bboss\b|\bmaster\b"  (casos certos: b009:8607, b009:8609, b009:8630, b009:8631, b009:8650 e outros "Patrão/patrão" de b009 e b066)
  e --pt '\b(meu amigo|meu caro|caro amigo|meu velho|velho amigo|meu chapa|parceiro|meu rapaz|meu jovem|querido)\b' --en '\b(friend|old (chap|pal|bean|boy|mucker|sport)|partner|my (boy|lad|dear)|dear(ie)?|mate)\b'  (77 candidatos; só os dirigidos ao jogador)
  e --pt '\b(forasteiro|estrangeiro)\b' --en '\b(stranger|foreigner|outsider)\b'
- Exceções/contexto: "patrão" e "meu amigo" ficam quando o destinatário é NPC com gênero conhecido. "Madam" explícito ao jogador pode ficar "senhora". "o senhor/a senhora" a NPC fica.

### 17. Steward (Enbesa): senescal, minúsculo e sem artigo masculino para o jogador
- Canônico: **senescal** (minúscula no meio da frase; "Senescal de Keftanya" com maiúscula só como título/vocativo de abertura de carta). Quando se refere ao jogador, sem "o/meu/nosso/caro senescal": use vocativo ("Obrigado, senescal") ou reestruture ("você, senescal, ..."). Hoje: senescal 48, intendente 4, artigo masculino 9.
- Procurar: --pt 'intendente' --en 'steward'  (casos: b047:29802, b047:29821, b047:29824, b047:29825 → "senescal")
  e --pt '\b(o|meu|nosso|caro|ao|do) senescal'  (casos: b028:20831, b036:24653, b036:24683, b046:29511, b046:29528, b046:29580, b048:30276, b048:30335)
  e --pt '(?-i:[a-zà-ú,] Senescal)'  (casos: b036:24629, b037:25363)
- Exceções/contexto: "o senescal" fica quando se refere a um NPC ou ao cargo em abstrato ("cargo de senescal"). b057:36121 ("The Steward", título de missão sobre um criado; o ES usa "camarero") fica. Quartermaster/purser não são steward.

### 18. Textos com placeholder Â§--N--Â§
- Canônico: quando o EN é só `Â§--N--Â§` e o **ES tem o texto real** (em espanhol, ou um texto de jogo que o ES deixou em inglês: fala, objetivo, rótulo, descrição), **traduza a partir do ES mantendo exatamente as marcações do ES** (o `validate.py` já usa o ES como referência nesses casos). Quando o ES também é só o marcador, está vazio ou é nota interna de desenvolvedor, **mantenha igual ao EN**. Hoje: 805 textos com o marcador ainda no PT e ES não vazio (cerca de 100 com ES em espanhol, os demais com ES em inglês ou curto); 174 já traduzidos.
- Procurar: --en '^Â§--\d+--Â§$' --pt '^Â§--\d+--Â§$' --max 2000  (ler o ES de cada um)
  e, para o caminho inverso, --en '^Â§--\d+--Â§$' --pt '^(?!Â§--)' --max 500  (confirmar que o ES traduzido era texto real)
- Exceções/contexto: é nota interna e fica como o EN: TODO, TBC, "(not needed if ...)", nomes com sublinhado ou código (RQ_Elder_..., GGJ_Buildngs, CP ..., Doctor extra, Fluff, Test, Mod Test, Map Event), descrições técnicas para a equipe ("City Lights marketing text", notas de áudio). Se a nota interna do ES tiver marcação (tags, colchetes) e o validador exigir, mantenha a tradução que já existe. Na dúvida entre rascunho e texto de jogo, traduza (é inofensivo se não for usado).

### 19. Aspas do original
- Canônico: mantenha o tipo de aspas do EN. Diálogo e citação com aspas simples ('...' ou ‘...’) continuam com aspas simples. Hoje: de 450 textos com aspas simples no EN, 251 mantêm e 77 trocaram por aspas duplas.
- Procurar: --en "^(?!.*(\"|&quot;|“))(?=.*(^|[\s>(—])['‘][A-Za-z])" --pt '"|“' --max 500
- Exceções/contexto: apóstrofo não é aspa. Se o próprio EN mistura os dois tipos, siga o EN. A vírgula que no EN fica dentro da aspa vai depois da aspa de fechamento em português.

### 20. Objetivos de missão no imperativo
- Canônico: rótulos de objetivo no imperativo de "você" ("Colete:", "Entregue:", "Atraia:", "Construa:", "Derrube:"). Hoje: 5 restantes no infinitivo.
- Procurar: --pt '^(&lt;b&gt;)?(Coletar|Entregar|Atrair|Construir|Demolir|Demola|Recolher|Encontrar|Fotografar|Resgatar|Vender|Plantar|Remover|Equipar)\s*:'
  Casos: b008:7539 ("Coletar:" → "Colete:"), b008:7626 ("Entregar:" → "Entregue:"), b008:7643 ("Atrair:" → "Atraia:"), b008:8052 ("Construir:" → "Construa:"), b012:10002 (ver item 3)
- Exceções/contexto: botões e opções de escolha ficam no infinitivo ("Desafiar: X", "Iniciar construção: X", "Interrogar: X", "Contratar: X", "Mentir: ...", opções de eventos de expedição).

### 21. Idades: Idade de Ouro, Idade da Prata, Idade do Bronze, Idade do Ferro
- Canônico: **Idade de Ouro**, **Idade da Prata** (glossário: The Silver Age = A Idade da Prata), **Idade do Bronze**, **Idade do Ferro**. Hoje: Idade de Ouro 20 x Era de Ouro 16; Idade da Prata 12 x Idade de Prata 4.
- Procurar: --pt 'era de ouro' --en 'golden age'  (casos: b009:8572, b036:24633, b041:27455, b041:27464, b041:27524, b042:27687, b043:28304, b043:28358, b043:28359, b043:28363, b043:28364, b043:28366, b043:28367, b043:28371, b043:28388, b043:28399, b053:33042)
  e --pt 'idade de prata|era de prata'  (casos: b039:26246, b039:26252, b046:29597, b046:29603)
- Exceções/contexto: "era de ouro" sem relação com o Golden Age do EN (expressão comum) pode ficar; confira o EN.

### 22. Moot (Keftanya): Conselho
- Canônico: **Conselho** / **Conselho de Keftanya** / **Conselho dos Anciãos**. Hoje: Conselho 35, Assembleia 1, Moot 2.
- Procurar: --pt '\bmoot\b|assembleia' --en '\bmoot\b'
  Casos: b040:27136, b040:27188 ("Moot" → "Conselho"), b047:29663 ("Assembleia" → "Conselho")
- Exceções/contexto: nenhuma.

### 23. Holy City: Cidade Santa
- Canônico: **Cidade Santa** (glossário). Hoje: Cidade Santa 17, Cidade Sagrada 3.
- Procurar: --pt 'cidade sagrada' --en 'holy city'
  Casos: b032:23315, b032:23316, b032:23318
- Exceções/contexto: nenhuma.

### 24. Oil Harbour: porto petrolífero
- Canônico: **porto petrolífero** (glossário: Oil Harbor). Hoje: petrolífero 20, porto de petróleo 10.
- Procurar: --pt 'porto de petr' --en 'oil harbou?r'
  Casos: b002:2469, b002:2920, b006:6006, b007:6568, b020:15016, b025:18666, b025:18669, b025:18670, b025:18777, b035:24083
- Exceções/contexto: "Oil" fora de porto/jazida/usina (óleo de baleia, de rícino, de lamparina, tintas a óleo) é **óleo**, não petróleo (ver item 46).

### 25. Jorgensen Trust: Fundação Jorgensen
- Canônico: **Fundação Jorgensen** / **a Fundação**; trustees = curadores; board = diretoria. Hoje: Fundação 17, Fundo 1 (b060 e b065 já corrigidos na revisão).
- Procurar: --pt '\bfundo\b' --en '\btrust\b'
  Casos: b008:7707 ("do Fundo Jorgensen" → "da Fundação Jorgensen"; os outros resultados da busca são "no fundo"/"confiar" e ficam)
- Exceções/contexto: The Promise Trust = **o Truste Promise** (outra entidade; não mexer). "trust" verbo = confiar.

### 26. Prosperity (a ilha): sem artigo
- Canônico: **Prosperidade** sem artigo, como nome de ilha ("a ilha Prosperidade", "contrato de Prosperidade", "em Prosperidade", "retomar Prosperidade"). Hoje: sem artigo 66, com artigo 19.
- Procurar: --pt '(?-i:(?<![A-Za-zÀ-ú])(a|da|na|à|pela|A|Da|Na|À|Pela) Prosperidade)' --en '(?-i:Prosperity)(?! (Refugee|of))'
  Casos: b003:3354, b006:6056, b006:6089, b006:6090, b006:6091, b009:8428 ("Contrato de Prosperidade"), b009:8464, b009:8466, b009:8483, b011:9462, b022:17296 ("Ilha da Prosperidade" → "ilha Prosperidade"), b025:18595, b026:19304, b071:49070, b071:49117, b071:49197, b071:49201, b076:50050, b076:50052
- Exceções/contexto: b005:4849 "À Paz e à Prosperidade!" é a palavra comum (brinde) e fica; em b024:18409 ("fui mesmo a Prosperidade") o "a" é preposição e fica. "a/da prosperidade" em minúscula (sentido comum) fica. Prosperity Refugees = Refugiados de Prosperidade.

### 27. Morale: "o moral" (masculino)
- Canônico: o ânimo da tripulação/população/ilha é **o moral** ("o moral está baixo", "aumente o moral"). "A moral" é ética ou moral da história. Hoje: o moral 10, a moral (para morale) 21.
- Procurar: --pt '\b(a|da|na|pela|à|sua|essa|nossa|esta) moral\b' --en 'morale'
  Casos: b001:1560, b001:1760, b004:4003, b007:6817, b007:6818, b007:6841, b007:7487, b009:8114, b018:13250, b018:13522, b029:21389, b029:21391, b048:29952, b048:29953, b048:29954, b048:29959, b052:32833, b059:39707, b070:48932, b073:49462, b074:49701
- Exceções/contexto: ajuste a concordância ("moral elevado", "moral baixo", "moral crítico"). EN "morals"/"moral of the story" continua "a moral".

### 28. Riot: tumulto
- Canônico: **tumulto(s)** para riot (mecânica e notícias); rioters = **revoltosos**. Hoje: tumulto 54, revolta 14.
- Procurar: --pt 'revolta' --en '\briots?\b'
  Casos: b002:1999, b004:4133, b005:4785, b006:6106, b006:6107, b006:6108, b006:6113, b006:6118, b006:6119, b006:6120, b006:6176, b006:6177, b006:6216, b006:6217
- Exceções/contexto: "revolta" fica quando traduz revolt/rebellion/uprising na mesma frase, ou "revoltado" (adjetivo de humor).

### 29. Edict: édito
- Canônico: **édito(s)** (com acento), para distinguir de Decree = **decreto** e Ordinance = decreto. Hoje: édito 16 (6 sem acento), decreto 12.
- Procurar: --pt 'decreto' --en '\bedicts?\b'  (casos: b015:11033, b015:11060, b018:13275, b018:13360, b020:15806, b020:15807, b020:15808, b020:15890, b020:15925, b020:15931, b020:16006, b021:16372)
  e --pt '\bedito' --en 'edict'  (casos: b013:10138, b013:10142, b013:10159, b013:10163, b016:11201, b016:11232 → "édito")
- Exceções/contexto: se a mesma frase do EN tem "decree", essa palavra continua "decreto". Act (palácio) = Lei.

### 30. Café (estabelecimento de turistas): cafeteria
- Canônico: o tipo de estabelecimento Café/Cafe da DLC dos turistas = **cafeteria(s)** ("restaurantes, cafeterias e bares", "Cafeteria: éclair"), como o ES ("cafetería") e para não colidir com Coffee = Café. Hoje: cafeteria 12, café 13.
- Procurar: --en '(?-i:Caf[eé]s?\b)' --pt '\bcaf[eé]s?\b'
  Casos: b003:3093, b020:15054, b020:15056, b048:29989, b048:29992, b048:30002, b050:31278, b050:31442, b050:31758, b050:31790, b050:31800, b051:31963, b051:31995, b049:31053 ("All Cafés" → "Todas as cafeterias")
- Exceções/contexto: nomes próprios de cafés ficam como no EN (Café Royal, Four Cats Café, Café des Arts...). "Café ..." como nome de ornamento com aspas (b020:16002) e "Mesas de café"/"Café da plataforma de dirigíveis" (ornamentos, b001:1623/1624) ficam.

### 31. Arctic Council: Conselho do Ártico
- Canônico: **Conselho do Ártico**. Hoje: do Ártico 12, Conselho Ártico 8.
- Procurar: --pt 'conselho .rtico'
  Casos: b060:40815, b060:40822, b060:40827, b066:46746, b066:46747, b066:46759, b066:46760, b080:50681
- Exceções/contexto: nenhuma.

### 32. High Priestess: Suma Sacerdotisa
- Canônico: **Suma Sacerdotisa**, com maiúsculas, como cargo-nome (igual a Imperador). Hoje: 91 com maiúscula, 29 em minúscula.
- Procurar: --pt '(?-i:suma sacerdotisa)'
  Casos: b040:26615, b040:26633, b045:28780, b045:28781, b045:28782, b045:28783, b045:28784, b045:28858, b045:28859, b045:28861, b045:28862, b045:28863, b045:28864, b045:28866, b045:28867, b045:28868, b045:28869, b045:28877, b045:28879, b045:28880, b045:28881, b045:28884, b045:28885, b045:28886, b045:28887, b045:28888, b045:28905, b045:28907, b045:29212
- Exceções/contexto: High Priest (homem) = sumo sacerdote, em minúscula quando genérico.

### 33. Elders (Enbesa): anciã, anciãos
- Canônico: a classe de população é **Anciãos** (plural genérico; rótulos de classe e humor no masculino genérico, como Camponês). Personagem mulher = **anciã** (Tebibi, Negasi, Kurati, oradoras genéricas "Anciã:"); personagem homem = **ancião** (Selassy'e, o ancião inuíte). No meio da frase, minúscula ("os anciãos de Enbesa"). Hoje já está consistente; ver item 14 para as maiúsculas.
- Procurar: --pt '(?-i:[a-zà-ú,] Anci)' --en '\belders?\b'
- Exceções/contexto: "Conselho dos Anciãos" fica com maiúscula. Vocativo "Elder" dito a uma personagem segue o gênero dela, em minúscula (b040:26974).

### 34. Uncle Edvard: tio Edvard
- Canônico: **tio Edvard** no meio da frase (parentesco em minúscula); "Tio Edvard" só no início de frase ou de rótulo. Hoje: tio 21, Tio no meio da frase 9.
- Procurar: --pt '(?-i:[a-zà-ú,] Tio Edvard)'
  Casos: b004:4497, b004:4584, b004:4633, b004:4637, b004:4640, b004:4646, b005:4856, b005:4870, b005:4875
- Exceções/contexto: nenhuma.

### 35. Títulos usados como vocativo: minúscula
- Canônico: cargo antes de nome de personagem com maiúscula, como no glossário (Almirante Vicente Silva, Princesa Qing, Imperador Ketema, Lady Hunt, Lorde Alfred). Cargo sozinho como vocativo vai em **minúscula** ("Sim, almirante.", "Obrigado, capitão."), como o ES. Hoje: almirante 26, Almirante 17 no vocativo.
- Procurar: --pt '(?-i:, Almirante[,.!?]|^Almirante[,!])'
  Casos: b030:22640, b060:40357, b060:40399, b060:40402, b060:40422, b060:41278, b060:41294, b060:41296, b060:41298, b062:43331, b062:43427, b062:43432, b062:43438, b062:43448, b062:43469, b064:45246, b076:50001
- Exceções/contexto: formas de tratamento cerimoniais ficam com maiúscula (Vossa Majestade, Vossa Alteza, Vossa Excelência, Excelência). "a Rainha", "o Imperador" (referência a pessoa única) ficam com maiúscula.

### 36. Nomes de DLC e de pacotes: caixa de título
- Canônico: nome de DLC/pacote é nome próprio: palavras principais em maiúscula, artigos e preposições em minúscula ("Pacote Zona de Pedestres", "Pacote "Zona Industrial"", "Sementes da Mudança", "Fim de uma Era"). Mantenha as aspas quando o EN tiver. Pedestrian Zone (pacote/DLC) = **Zona de Pedestres** (não "Calçadão"). Amusement(s) Pack = **Pacote de Diversões**.
- Procurar: --pt '^Pacote "|PACOTE|Pacote [A-Z]|Pacote de diversões|Calçadão' --en '\bpack\b|DLC'
  Casos: b002:2904 ("Zona industrial" → "Zona Industrial"), b002:2910 ("Decorações sazonais" → "Decorações Sazonais"), b002:2912 ("Cidades vibrantes" → "Cidades Vibrantes"), b002:2914 ("Zona de pedestres" → "Zona de Pedestres"), b002:2916 ("Pinturas de veículos" → "Pinturas de Veículos"), b002:2924 ("Parque de diversões" → "Parque de Diversões"), b020:15977 ("Parque nacional" → "Parque Nacional"), b020:15618 ("Zona de pedestres" → "Zona de Pedestres"), b054:33701 ("PACOTE CALÇADÃO" → "PACOTE ZONA DE PEDESTRES"), b054:33702 ("O Pacote Calçadão" → "O Pacote Zona de Pedestres"), b043:28110, b043:28111, b043:28282, b067:47961 ("Pacote de diversões" → "Pacote de Diversões")
- Exceções/contexto: o substantivo comum dentro do jogo fica em minúscula ("ornamentos da zona de pedestres", "o calçadão" em fala, b054:33646/33695/33703; "parque de diversões" como lugar). DLC é masculino ("o DLC"; ver item 44).

### 37. Rótulos "All X" (grupos de alvo de efeito): traduzir
- Canônico: **traduza** ("Todos os bares", "Todas as cafeterias"), como em 155 dos 176 textos do tipo, mesmo quando o ES deixou em inglês: são rótulos de alvo de item que o jogador vê.
- Procurar: --en '^All [A-Z]' --pt '^All [A-Z]'
  Casos: b026:19775, b049:30769, b049:30770, b049:31030, b049:31053, b050:31687, b051:32026, b051:32035, b052:32402, b052:32403, b052:32404, b052:32457, b052:32687, b052:32788, b055:34290, b055:34291, b055:34302, b055:34334, b055:34335, b068:48328, b068:48331, b068:48356
- Exceções/contexto: Kontor = entreposto comercial; Triffle Tower = Torre de pavê. Se o texto for claramente nome de gatilho/pool interno ("... Trigger", "... Pool", "TuQ ..."), fica como no EN.

### 38. Care Packages: suprimentos de socorro
- Canônico: **suprimentos de socorro** (glossário). Hoje: 10 x 5 "pacotes de suprimentos".
- Procurar: --pt 'pacotes? de suprimentos'
  Casos: b002:2275, b002:2367, b002:2368, b002:2387, b002:2396
- Exceções/contexto: nenhuma.

### 39. Drop goods (substantivo): mercadorias de lançamento
- Canônico: **mercadorias de lançamento**; o verbo/botão continua "Lançar mercadorias". Hoje: 13 x 2 "para lançamento".
- Procurar: --pt 'mercadorias para lan'
  Casos: b000:887, b024:18357
- Exceções/contexto: drop shafts = escotilhas de lançamento; drop run = lançamento aéreo.

### 40. Science Reporter: repórter de ciências
- Canônico: **repórter de ciências** (Repórter de ciências do Ártico / do Novo Mundo). Hoje: 3 x 3.
- Procurar: --pt 'rep.rter de ci.ncia\b'
  Casos: b002:2232, b002:2495, b024:18296
- Exceções/contexto: nenhuma.

### 41. Blazing Fast Mail Inc.: Correio Pegando Fogo S.A.
- Canônico: **Correio Pegando Fogo S.A.** Hoje: Pegando Fogo 22 (S.A. 20), Ultrarrápido Ltda. 6, Pegando Fogo Ltda. 1.
- Procurar: --pt 'ultrarr|ltda' --en 'blazing fast'
  Casos: b021:16401, b021:16626, b021:16654, b021:16680, b021:16762, b021:16950 ("Correio Ultrarrápido Ltda." → "Correio Pegando Fogo S.A."), b022:17544 ("Ltda." → "S.A.")
- Exceções/contexto: confira a concordância ("O Correio Pegando Fogo S.A. está...").

### 42. Charter Route: rota fretada
- Canônico: **rota(s) fretada(s)** (glossário: Charter Routes). Hoje: 9 x 2.
- Procurar: --pt 'rotas? de fretamento'
  Casos: b001:1175, b006:6008
- Exceções/contexto: "Charter" como documento (Island Charter, Trading Charter, School Discipline Charter) = alvará/carta, não fretamento.

### 43. Termos isolados fora do padrão
- Canônico (uma linha por termo; todos já majoritários ou no glossário):
  - Exchange Ratio = **taxa de troca**: b057:37385 ("câmbio" → "troca").
  - Skin = **aparência**: b004:4095 ("Este visual" → "Esta aparência"). "Renovar o visual" (visual refresh) fica.
  - Tortilla = **tortilla** (glossário): b006:6279, b021:16839 ("tortilha" → "tortilla").
  - Bombins = **chapéus-coco**: b021:16841.
  - Al Souq = **Al Souq** (glossário): b040:26985, b040:26986, b040:26987 ("Al Souk" → "Al Souq").
  - Big Bertha = **Grande Bertha**: b011:9682, b011:9683.
  - Northwest Passage = **Passagem do Noroeste**: b064:45246.
  - Prime Hunting Cabin = **cabana de caça de primeira**: b031:23004 ("superiores" → "de primeira").
  - Item Sockets = **encaixes de item**: b002:2051 ("Espaços de item" → "Encaixes de item").
  - Ditchwater = **Águas Paradas**: b063:44722 ("Água Parada" → "Águas Paradas").
  - Workhouse = **asilo de pobres**: b014:10791, b014:10829 ("asilo de trabalho" → "asilo de pobres").
  - Charcoal Kiln = **carvoaria**: b004:4195 ("Todos os fornos de carvão vegetal" → "Todas as carvoarias").
  - Tourist Mooring = **ancoradouro turístico**: b000:121 ("atracadouro de turistas" → "ancoradouro turístico").
  - Hedge = **sebe**: b056:35298 ("cerca viva" → "sebe").
  - Online = **online**: b007:6582, b056:35587 ("on-line" → "online").
- Procurar: --pt 'c.mbio' --en 'exchange rat' | --pt 'visual' --en '\bskins?\b' | --pt 'tortilha' | --pt 'bombine?s?\b' | --pt 'al souk' | --pt 'big bertha' | --pt 'passagem noroeste' | --pt 'superior' --en 'prime hunting' | --pt 'espa.o' --en 'item socket' | --pt '.gua parada\b' --en 'ditchwater' | --pt 'asilo de trabalho' | --pt 'forno' --en 'charcoal kiln' | --pt 'atracadouro' --en 'mooring' | --pt 'cercas? vivas?' --en 'hedge' | --pt 'on-line'
- Exceções/contexto: Eldritch Pack = Pacote Eldritch já está consistente (b048:29978 "sobrenatural" é adjetivo de narração e fica). b056:34853 "água parada" é standing water (não é Ditchwater) e fica. b061:42486 ("fábrica") segue o ES e fica.

### 44. DLC é masculino
- Canônico: **o DLC** / **DLCs ativos**. Hoje: o DLC 5, a DLC 3.
- Procurar: --pt '\b(a|da|na|esta|nova|uma) DLC\b|DLCs? ativas'
  Casos: b049:30676, b049:30677, b056:34925
- Exceções/contexto: ajuste a concordância do resto da frase.

### 45. Covenant: pacto x Aliança
- Canônico: **Arca da Aliança** e "a (Sagrada) Aliança" quando é a relíquia/objeto sagrado de Enbesa; **pacto** para acordo/juramento ("pacto da Pedra do Juramento", "um só pacto"). Hoje o uso já segue essa divisão.
- Procurar: --pt 'pacto' --en 'ark of (the )?covenant|holy covenant|the covenant'
- Exceções/contexto: nenhuma correção pendente.

### 46. Termos do glossário que dependem do contexto
- Canônico: os verbetes abaixo valem só no sentido de interface/mecânica. Em prosa use o sentido real (é o que os lotes já fizeram): Mate = imediato só para o oficial (parceiro amoroso = par; "mate" gíria = camarada; Mate Stall = barraca de mate); Survey = questionário só na pesquisa de mercado (vistoria, levantamento, expedição de reconhecimento nos outros); Oil = petróleo só para o mineral (óleo nos demais); Ash = freixo só para a árvore (cinza/cinzas); Diver = Mergulho só no atributo de expedição (a pessoa é mergulhador); Crane = guindaste só para a máquina (a ave é grou); Swift = Andorinhão só para a ave/navio (adjetivo = veloz/rápido); Collapse = Recolher só no botão de interface (desabar); Fire = Incêndio só no substantivo (verbo = disparar/atirar); Fountain = chafariz para o ornamento (nascente/fonte em prosa); Timber = tábuas para o bem (madeira em outros sentidos); Strict = Estrito só no rótulo; Summit = cume (montanha) ou cúpula (conferência); Skin = aparência só no cosmético (pele de animal = pele); Angry = Irritado só no humor (Angry Annie = Annie Furiosa); Eager/Spirited/Decent/Medicine/Game/Kick idem.
- Procurar: --pt 'petr.leo' --en '(castor|lamp|fish|whale|vegetable|boiling|coconut|olive|cooking|machine) oil|\boils\b' | --pt 'freixo' --en '\bashes\b|\bash\b' | --pt 'question.rio' --en 'survey' | --pt 'imediato' --en '\bmate\b' | --pt 'guindaste' --en '\bcranes?\b' | --pt 'mergulho\b' --en '\bdivers?\b'
- Exceções/contexto: a medição atual não achou desvio a corrigir; o item existe para os corretores não "consertarem" esses casos de volta para o verbete literal.

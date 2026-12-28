# Plano de testes: dice-api

Status: **aprovado em 2026-12-28**, com D1 a D4. Os casos estatísticos (S-01 a S-05) e de carga
(L-01 e L-02) estão **adiados**, sem D5 e D6.

## Escopo e oráculo

- Caixa-preta: o serviço é acessado apenas por HTTP. Do repositório dele foram lidos somente
  `README.md` e `openapi.json`.
- O resultado esperado vem dos requisitos RF1–RF6 e RNF1–RNF4, nunca das respostas da API.
- Valores exatos são calculados pelo próprio teste (aritmética sobre `rolls`, enumeração de
  dados para `/stats`). Não há valores "de ouro" copiados do serviço.
- Itens marcados com **†** vêm do README ou do OpenAPI, não dos requisitos. Só serão verificados
  se aprovados (ver [Decisões](#decisões)).
- "Formato de erro" significa: corpo `{"error": {"code", "message", "position"}}`, com `code` e
  `message` textos não vazios e `position` inteiro ≥ 0 ou `null`.
- Divergência entre API e requisito vira arquivo em [bugs/](bugs/README.md); o teste não muda.

**Prioridade:** P1 = requisito central; P2 = borda relevante; P3 = baixo risco ou fora dos
requisitos.

## Smoke

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| SMK-01 | RNF4 | Smoke | `GET /health` | 200, `status` = `ok`, `version` não vazia | P1 |

## RF1: notação NdX e constantes (functional)

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-101 | RF1 | Partição de equivalência | `3d6` | 200; 3 faces entre 1 e 6; `total` = soma | P1 |
| F-102 | RF1 | Equivalência de notação | `d20` e `1d20`, mesma seed | 1 face entre 1 e 20; mesmas `rolls` e `total` | P1 |
| F-103 | RF1 | Partição | `2d6+3` | `total` = soma das faces + 3 | P1 |
| F-104 | RF1 | Partição | `1d20-4` | `total` = face − 4 | P1 |
| F-105 | RF1 | Combinação de termos | `3d8+2d4-5+1d6` | 4 termos na ordem escrita; `total` = soma com sinais | P1 |
| F-106 | RF1 | Valor exato | `2d1+3-1` | `total` = 4 | P2 |
| F-107 | RF1 | Valor-limite | `1d4-10` | 200; `total` negativo entre −9 e −6 | P2 |
| F-108 | RF1 | Partição | `5` e `10-3` | `total` = 5 e 7 | P3 |
| F-109 | RF1, RF5 | Partição inválida (tabela) | `2d`, `d`, `2x6`, `2d6+`, `2d6++3`, `abc`, `2d6*2` | 422, formato de erro; † `SYNTAX_ERROR` | P1 |
| F-110 | RF1, RF5 | Partição inválida | `""` | 422, formato de erro; † `EMPTY_EXPRESSION` | P1 |

## RF2: kh e kl (functional)

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-201 | RF2 | Partição | `4d6kh3`, várias seeds | `kept` = 3 maiores de `rolls`; 1 em `dropped` | P1 |
| F-202 | RF2 | Partição | `4d6kl1`, várias seeds | `kept` = menor face; 3 em `dropped` | P1 |
| F-203 | RF2 | Equivalência | `4d6kh` e `4d6kh1`, mesma seed | Mesmas `rolls`, `kept`, `dropped`, `total` | P1 |
| F-204 | RF2 | Equivalência | `4d6kl` e `4d6kl1`, mesma seed | Idem | P1 |
| F-205 | RF2 | Valor-limite (K = N) | `3d6kh3`, `3d6kl3` | `kept` com 3 faces; `dropped` vazio | P1 |
| F-206 | RF2 | Valor-limite (K = N = 1) | `1d20kl1` | A face é mantida | P2 |
| F-207 | RF2, RF5 | Valor-limite (K = 0) | `4d6kh0`, `4d6kl0` | 422; † `INVALID_KEEP` | P1 |
| F-208 | RF2, RF5 | Valor-limite (K = N+1) | `4d6kh5`, `4d6kl5` | 422; † `INVALID_KEEP` | P1 |
| F-209 | RF2 | Combinação | `2d20kh1+5`, `10-4d6kh3` | `total` usa só as faces mantidas, com o sinal | P2 |
| F-210 | RF2 | Empates | `10d2kh5` | `kept` = as 5 maiores faces (como multiconjunto) | P2 |

## RF3: coerência da resposta

Os invariantes são: `len(rolls) = N`; faces entre 1 e X; `kept` + `dropped` = `rolls` (como
multiconjunto); `subtotal` = soma de `kept`; `total` = Σ `sign` × `subtotal`.

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-301 | RF3 | Invariantes | `2d6+1d8-3` | Todos os invariantes; sem kh/kl, `kept` = `rolls` e `dropped` vazio | P1 |
| F-302 | RF3 | Invariantes | `6d10kh4-3d4kl+7` | Todos os invariantes | P1 |
| F-303 | RF3 | Partição | `1d6-2` | Termo constante com `subtotal` 2 e `sign` −1 | P2 |
| P-301 | RF3, RF1, RF2 | Propriedade (Hypothesis) | Expressões válidas geradas dentro dos limites, seeds aleatórias | 200 e todos os invariantes | P1 |

## RF4: reprodutibilidade

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-401 | RF4 | Repetição | `4d6kh3+2`, seed 42, duas vezes | Corpos idênticos | P1 |
| F-402 | RF4 | Ida e volta | `10d20` sem seed; reenviar a seed devolvida | `seed` inteira na resposta; segundo corpo idêntico | P1 |
| F-403 | RF4 | Valor-limite | Seeds 0 e 2^53−1 † | 200; repetição idêntica | P2 |
| F-404 | RF4 | Partição † | `seed: null` | Como seed omitida: devolve uma seed reproduzível | P2 |
| F-405 | RF4 | Sanidade | `10d1000`, seeds 1 a 20 | Nem todos os resultados iguais | P2 |
| F-406 | RF4 | Persistência | Mesma seed antes e depois de reiniciar o container | Corpos idênticos na mesma versão | P3 |
| P-401 | RF4 | Propriedade | Expressão válida e seed quaisquer, duas vezes | Corpos idênticos | P1 |

## RF5: erros

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-501 | RF5 | Tabela | `/roll` com `{`, `{'a':1}`, `{"expression":"d6",}` | 400, formato de erro; † `INVALID_JSON` | P1 |
| F-502 | RF5 | Tabela | Os mesmos corpos em `/stats` | Idem | P1 |
| F-503 | RF5 | Valor-limite | Corpo vazio, `/roll` e `/stats` | 400, formato de erro (corpo vazio não é JSON) | P2 |
| F-504 | RF5 | Partição | Corpo `[]`, `"d6"`, `1`, `null` | 422, formato de erro; † `INVALID_REQUEST` | P1 |
| F-505 | RF5 | Partição | `{}` e `{"seed": 1}` | 422, formato de erro; † `INVALID_REQUEST` | P1 |
| F-506 | RF5 | Tipos | `expression`: 123, `null`, `["d6"]` | 422, formato de erro; † `INVALID_REQUEST` | P1 |
| F-507 | RF5 | Tipos | `seed`: `"abc"`, 42.5; † `"42"`, 42.0, `true` | 422, formato de erro; † `INVALID_REQUEST` | P2 |
| F-508 | RF5 | Valor-limite † | `seed`: −1, 2^53 | 422 `INVALID_REQUEST` | P2 |
| F-509 | RF5 | Partição † | Campo extra `{"expression":"d6","x":1}` | 422 `INVALID_REQUEST` | P3 |
| F-510 | RF5 | Valor de `position` † | `2d6+x` | `position` = 4, o índice (base 0) do caractere inválido | P2 |
| F-511 | RF5 | Partição † | JSON válido com `Content-Type: text/plain` ou sem cabeçalho | 422 `INVALID_REQUEST` | P3 |
| F-512 | RF5 | Valor-limite | `0d6` e `1d0` | 422; † `INVALID_DICE_COUNT` e `INVALID_FACES` | P1 |
| P-501 | RF5 | Fuzzing (Hypothesis) | Textos arbitrários em `expression` | Nunca 5xx; resposta 200 ou 422 no formato de erro | P1 |

## RF6: /stats

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-601 | RF6 | Valor exato | `2d6+3` | `min` 5, `max` 15, `mean` 10; distribuição igual à enumeração (tolerância 1e-9) | P1 |
| F-602 | RF6 | Valor exato | `d20` | 20 totais com probabilidade 0,05 | P1 |
| F-603 | RF6 | Sinal negativo | `1d6-1d6` | `min` −5, `max` 5, `mean` 0, P(0) = 6/36 | P1 |
| F-604 | RF6 | Combinação | `3d6+2d4-3` | `min` 2, `max` 23, `mean` 12,5; distribuição enumerada | P2 |
| F-605 | RF6 | Valor-limite | `7` | `min` = `max` = `mean` = 7; um único total com probabilidade 1 | P3 |
| F-606 | RF6 | Invariantes | Várias expressões | Totais únicos; probabilidades em (0, 1] somando 1; `min`/`max` = extremos; `mean` = Σ total × p | P1 |
| F-607 | RF6, RF5 | Tabela | `4d6kh3`, `4d6kh`, `4d6kl1`, `4d6kl` | 422, `UNSUPPORTED_IN_STATS`, formato de erro | P1 |
| F-608 | RF6, RNF1 | Precedência | `21d6kh1` | 422, `UNSUPPORTED_IN_STATS` | P2 |
| F-609 | RF6 | Consistência | `/roll` (100 seeds) e `/stats` de `3d6+2` | Todo `total` rolado está na distribuição | P2 |
| P-601 | RF6 | Propriedade + oráculo | Expressões pequenas geradas (enumeráveis) | Igual à enumeração | P1 |

## RNF1: limites (análise de valor-limite, functional)

Nas linhas inválidas: 422 e formato de erro. O código entre parênteses é †.

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-701 | RNF1 | Limite e limite+1 | Expressão de 200 (`10` + `+1`×99) e 201 (`100` + `+1`×99) caracteres, `/roll` | 200; 422 (`EXPRESSION_TOO_LONG`) | P1 |
| F-702 | RNF1 | Limite e limite+1 | As mesmas em `/stats` | Idem | P2 |
| F-703 | RNF1 | Limite e limite+1 | `100d6`, `101d6` em `/roll` | 200; 422 (`TOO_MANY_DICE`) | P1 |
| F-704 | RNF1 | Soma entre termos | `50d6+50d6`, `50d6+51d6` em `/roll` | 200; 422 (`TOO_MANY_DICE`) | P1 |
| F-705 | RNF1 | Limite e limite+1 | `1d1000`, `1d1001` em `/roll` | 200; 422 (`TOO_MANY_FACES`) | P1 |
| F-706 | RNF1 | Limite e limite+1 | `20d6`, `21d6`, `10d6+11d6` em `/stats` | 200; 422; 422 (`TOO_MANY_DICE`) | P1 |
| F-707 | RNF1 | Limite e limite+1 | `1d100`, `1d101` em `/stats` | 200; 422 (`TOO_MANY_FACES`) | P1 |
| F-708 | RNF1 | Pior caso | `100d1000` em `/roll`, `20d100` em `/stats` | 200 | P2 |
| F-709 | RNF1 | Limite e limite+1 | `1000000`, `1000001`, `1d6-1000000`, `1d6-1000001`, em ambos os endpoints | 200; 422; 200; 422 (`CONSTANT_TOO_LARGE`) | P1 |
| F-710 | RNF1, RF5 | Robustez | `999999999999999999999d6`, `1d999999999999999999999` | 422, nunca 5xx | P2 |

## RNF2: uniformidade (statistical) — adiado

Teste qui-quadrado de aderência à distribuição uniforme. Seeds fixas, portanto o resultado é
determinístico para uma mesma versão. Cada seed gera uma requisição de 100 dados.

Nível de significância: α = 0,01 para a família, com correção de Bonferroni para os 5 casos
(α = 0,002 por caso). H0: todas as faces têm a mesma probabilidade. Falha se p < 0,002.

| ID | Requisito | Técnica | Entrada | Amostra (esperado por face) | Resultado esperado | Prio. |
|---|---|---|---|---|---|---|
| S-01 | RNF2 | Qui-quadrado, 1 gl | `100d2`, seeds 1–100 | 10.000 (5.000) | p ≥ 0,002 | P2 |
| S-02 | RNF2 | Qui-quadrado, 5 gl | `100d6`, seeds 101–400 | 30.000 (5.000) | p ≥ 0,002 | P1 |
| S-03 | RNF2 | Qui-quadrado, 19 gl | `100d20`, seeds 1001–1300 | 30.000 (1.500) | p ≥ 0,002 | P1 |
| S-04 | RNF2 | Qui-quadrado, 99 gl | `100d100`, seeds 2001–2500 | 50.000 (500) | p ≥ 0,002 | P2 |
| S-05 | RNF2 | Qui-quadrado, 999 gl | `100d1000`, seeds 3001–4000 | 100.000 (100) | p ≥ 0,002 | P2 |

Todas as faces de 1 a X também devem aparecer, e nenhuma fora desse intervalo.

## RNF3: desempenho (k6, execução manual) — adiado

Perfil proposto: 10 s de aquecimento (descartado) e 60 s a 50 req/s constantes, sem falhas HTTP.

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| L-01 | RNF3 | Carga constante | `/roll` com `4d6kh3+2` | p95 < 50 ms; 0% de falhas | P2 |
| L-02 | RNF3 | Carga no pior caso | `/roll` com `100d1000` | p95 < 50 ms (se não couber, calibrar a meta e registrar) | P3 |

## RNF4: contrato

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| C-01 | RNF4 | Comparação de contrato | `GET /openapi.json` × `contract/openapi.json` | JSON semanticamente igual | P1 |
| C-02 | RNF4 | Schemathesis | Operações do contrato aprovado | Status, `Content-Type` e corpo conformes; nenhum 5xx | P1 |
| C-03 | RNF4, RF5 | Validação de schema | Uma resposta 400 e uma 422 por endpoint | Corpo válido contra `ErrorResponse` | P1 |
| C-04 | RNF4 | Partição † | Rota inexistente; `GET /roll` | 404 `NOT_FOUND`; 405 `METHOD_NOT_ALLOWED`, formato de erro | P3 |

C-01 a C-03 dependem de você entregar `contract/openapi.json`.

## Regras do README fora dos requisitos (†)

| ID | Requisito | Técnica | Entrada | Resultado esperado | Prio. |
|---|---|---|---|---|---|
| F-801 | † | Equivalência | `D20`, `4D6KH3` | Aceitas; `notation` canônica (`1d20`, `4d6kh3`) | P3 |
| F-802 | † | Partição | `2d6 + 3`; `2 d6`; tab ou quebra de linha | Aceita; 422; 422 (`SYNTAX_ERROR`) | P3 |
| F-803 | † | Partição | `+d6`, `-1d6` | 422 `SYNTAX_ERROR` | P3 |
| F-804 | † | Ordem e empate | `4d6kh2`, `6d3kl3`, várias seeds | `kept` e `dropped` na ordem de `rolls`; no empate, ficam os primeiros rolados | P3 |

## Decisões

| # | Questão | Decisão |
|---|---|---|
| D1 | Os requisitos só nomeiam o código `UNSUPPORTED_IN_STATS`. Os demais códigos da tabela do README entram como oráculo? | Aprovado: sim |
| D2 | Verificar o valor de `position` (F-510), além da presença? | Aprovado: sim |
| D3 | Incluir F-801 a F-804 e os outros itens † (tipos estritos, faixa da seed, campos extras, 404/405)? | Aprovado: sim |
| D4 | "Até 100 dados" é por expressão (soma dos termos) ou por termo? | Aprovado: por expressão |
| D5 | Adicionar `scipy` à stack para o p-valor do qui-quadrado? | Adiado |
| D6 | Perfil de carga de RNF3 (50 req/s por 60 s) | Adiado |

## Divergências entre o OpenAPI e os requisitos

Análise do `openapi.json` do commit `e174f15`, igual ao publicado em `GET /openapi.json`.

| # | Ponto | Impacto |
|---|---|---|
| O1 | `ErrorDetail` exige `position`, mas os exemplos `INVALID_JSON`, `INVALID_REQUEST` e `INTERNAL_ERROR` não o trazem | Exemplos contradizem o próprio schema e o formato de RF5 |
| O2 | O exemplo de `/stats` pede `2d6+3`, mas a resposta de exemplo é a de um `1d4` (`min` 1, `max` 4, `mean` 2,5). Para `2d6+3` seria 5, 15 e 10 | Documentação enganosa (RF6) |
| O3 | Limites de RNF1 ausentes: só `maxLength: 200`. Dados, faces e constantes não aparecem (há só mensagens de exemplo) | RNF1 não é verificável pelo contrato |
| O4 | Nada descreve a notação de RF1/RF2 (sem `pattern` nem `description` em `expression`) | Cliente não descobre kh/kl pelo contrato |
| O5 | A restrição de RF6 (kh/kl em `/stats`) aparece só como exemplo de erro | Idem |
| O6 | Respostas sem restrições: `seed`, faces e `probability` sem mínimo ou máximo; `position` aceita negativos; objetos aceitam campos extras | A validação de schema (RNF4) deixa passar respostas erradas; os testes funcionais cobrem isso |
| O7 | Nenhuma relação entre status e `code`: qualquer código valida em 400 ou 422 | RF5 precisa de asserção explícita |
| O8 | 404 e 405 estão no enum `ErrorCode`, mas nenhuma operação os declara | Sem impacto nos requisitos |
| O9 | `RollResponse` não informa a versão, parte da condição de RF4 | A versão é obtida em `GET /health` |

Lacunas dos requisitos (o OpenAPI ou o README definem, os requisitos não): faixa e tipo estrito da
`seed`, rejeição de campos desconhecidos, formato dos itens de `distribution`, campos `type`,
`sign` e `notation`, e o tratamento de `Content-Type`.

## Ambiente e critérios

- Serviço: versão 1.0.0, commit `e174f1538776d3976ee1ad9696f3a2ab68fb320e` (o repositório não
  tem tags).
- Entrada: `GET /health` responde 200 dentro do timeout.
- Saída: todos os casos aprovados executados; toda falha explicada por um bug registrado.

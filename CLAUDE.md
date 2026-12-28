# dice-api-tests

Testes de caixa-preta da dice-api (https://github.com/BrenoBaiardi/dice-api), portfólio de QA.

## Regras

- Acesse o serviço só por HTTP. Do repositório dele, leia apenas README e openapi.json, nunca o
  código-fonte (há um clone em `../dice-api`: não abrir).
- O resultado esperado vem dos requisitos abaixo, não das respostas da API.
- Se a API divergir de um requisito, não ajuste o teste: registre em `docs/bugs/`.
- Não crie testes vazios, ignorados ou que sempre passam.

## Requisitos

- RF1: interpretar NdX e constantes com + e -; d20 equivale a 1d20
- RF2: aplicar kh e kl; sem número, equivalem a kh1 e kl1; exigir 1 <= K <= N
- RF3: devolver total, rolls, kept, dropped e subtotal coerentes entre si
- RF4: mesma expressão, seed e versão geram o mesmo resultado; sem seed, a API devolve a que gerou
- RF5: erros no formato {"error": {"code", "message", "position"}}; 400 para JSON malformado,
  422 para entrada inválida
- RF6: /stats devolve min, max, mean e distribution; com kh/kl retorna 422 e UNSUPPORTED_IN_STATS
- RNF1: expressão de até 200 caracteres; /roll até 100 dados e 1000 faces; /stats até 20 dados e
  100 faces; constantes até 1000000
- RNF2: faces com distribuição uniforme; cobertura limitada a d6 e d20 (projeto de demonstração)

## Estado (2026-12-28)

- Plano aprovado com D1 a D4 (`docs/test-plan.md`).
- RNF3 (desempenho) e RNF4 (contrato) foram removidos do escopo; não reintroduzir.
- Ao incluir casos, atualizar `docs/traceability.md`.

## Comandos

```bash
docker compose up -d --build dice-api
uv run pytest
uv run ruff check && uv run ruff format --check && uv run mypy
```

# dice-api-tests

Testes de caixa-preta para a [dice-api](https://github.com/BrenoBaiardi/dice-api), uma API HTTP de
rolagem de dados de RPG. Projeto de portfólio de QA.

## Abordagem

- O serviço é acessado só por HTTP; o código dele não é lido nem copiado para cá.
- O resultado esperado vem dos requisitos, não das respostas da API.
- Divergências viram relatos em [docs/bugs/](docs/bugs/README.md), sem ajustar o teste.
- Casos, técnicas e prioridades estão no [plano de testes](docs/test-plan.md).

Estado atual: RF1 a RF6, RNF1 e RNF2 automatizados. A cobertura está na
[matriz de rastreabilidade](docs/traceability.md).

Por ser um projeto de demonstração, a uniformidade das faces (RNF2) tem cobertura limitada: o
teste qui-quadrado verifica apenas d6 e d20. Desempenho e comparação de contrato estão fora do
escopo.

O caso F-406 reinicia o container, portanto a suíte completa exige o serviço local do Compose.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `src/dice_client/` | Cliente HTTP fino |
| `tests/` | `smoke`, `functional`, `property`, `statistical` |
| `docs/` | Plano de testes, rastreabilidade e bugs |

## Execução

Requisitos: [uv](https://docs.astral.sh/uv/) (instala o Python 3.12) e Docker com Compose.

```bash
uv sync --locked
docker compose up -d --build dice-api
uv run pytest
docker compose down
```

Relatórios: `reports/junit.xml` e `reports/report.html`.

Filtros por categoria ou requisito:

```bash
uv run pytest -m smoke
uv run pytest -m "rf2 or rnf1"
```

Lint e tipos:

```bash
uv run ruff check
uv run ruff format --check
uv run mypy
```

## Configuração

| Variável | Padrão | Uso |
|---|---|---|
| `BASE_URL` | `http://localhost:8000` | Endereço do serviço testado |
| `HEALTH_TIMEOUT` | `30` | Segundos de espera por `GET /health` |
| `DICE_API_REF` | commit `e174f15` (versão 1.0.0) | Commit ou tag usado no build |
| `DICE_API_PORT` | `8000` | Porta no host; ajuste também `BASE_URL` |

Para testar um serviço já no ar, defina `BASE_URL` e não use o Compose (o F-406 vai falhar, porque
não há container para reiniciar). No PowerShell:

```powershell
$env:BASE_URL = "http://localhost:9000"; uv run pytest
```

## CI

[`ci.yml`](.github/workflows/ci.yml): lint, tipos e testes em cada PR e em push na `main`.

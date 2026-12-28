# dice-api-tests

Black-box tests for [dice-api](https://github.com/BrenoBaiardi/dice-api), an HTTP API for RPG dice
rolling. A QA portfolio project.

## Requirements

Expected results in the tests come from these requirements.

| ID | Requirement |
|---|---|
| RF1 | Parse NdX and constants with `+` and `-`; `d20` is equivalent to `1d20` |
| RF2 | Apply `kh` and `kl`; without a number they mean `kh1` and `kl1`; require 1 ≤ K ≤ N |
| RF3 | Return `total`, `rolls`, `kept`, `dropped` and `subtotal` consistent with one another |
| RF4 | The same expression, seed and version produce the same result; without a seed, the API returns the one it generated |
| RF5 | Errors in the format `{"error": {"code", "message", "position"}}`; 400 for malformed JSON, 422 for invalid input |
| RF6 | `/stats` returns `min`, `max`, `mean` and `distribution`; with `kh`/`kl` it returns 422 and `UNSUPPORTED_IN_STATS` |
| RNF1 | Expression of up to 200 characters; `/roll` up to 100 dice and 1000 faces; `/stats` up to 20 dice and 100 faces; constants up to 1000000 |
| RNF2 | Uniformly distributed faces; coverage limited to d6 and d20 |

RF are functional requirements and RNF are non-functional ones.

## Approach

- The service is accessed over HTTP only; its code is neither read nor copied here.
- Expected results come from the [requirements](#requirements), not from the API responses.
- Divergences are reported in [docs/bugs/](docs/bugs/README.md); the test is not adjusted.
- No test is empty, skipped or written to always pass.
- Cases, techniques and priorities are in the [test plan](docs/test-plan.md).

Current status: RF1 to RF6, RNF1 and RNF2 are automated. Coverage is shown in the
[traceability matrix](docs/traceability.md).

As this is a demonstration project, face uniformity (RNF2) has limited coverage: the chi-square
test checks d6 and d20 only. Performance and contract comparison are out of scope.

Case F-406 restarts the container, so the full suite requires the local Compose service.

## Layout

| Path | Contents |
|---|---|
| `src/dice_client/` | Thin HTTP client |
| `tests/` | `smoke`, `functional`, `property`, `statistical` |
| `docs/` | Test plan, traceability and bugs |

## Running

Requirements: [uv](https://docs.astral.sh/uv/) (installs Python 3.12) and Docker with Compose.

```bash
uv sync --locked
docker compose up -d --build dice-api
uv run pytest
docker compose down
```

Reports: `reports/junit.xml` and `reports/report.html`.

Filtering by category or requirement:

```bash
uv run pytest -m smoke
uv run pytest -m "rf2 or rnf1"
```

Lint and types:

```bash
uv run ruff check
uv run ruff format --check
uv run mypy
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `BASE_URL` | `http://localhost:8000` | Address of the service under test |
| `HEALTH_TIMEOUT` | `30` | Seconds to wait for `GET /health` |
| `DICE_API_REF` | commit `e174f15` (version 1.0.0) | Commit or tag used in the build |
| `DICE_API_PORT` | `8000` | Host port; adjust `BASE_URL` as well |

To test a service that is already running, set `BASE_URL` and do not use Compose (F-406 will fail,
as there is no container to restart). In PowerShell:

```powershell
$env:BASE_URL = "http://localhost:9000"; uv run pytest
```

## CI

[`ci.yml`](.github/workflows/ci.yml): lint, types and tests on every PR and on push to `main`.

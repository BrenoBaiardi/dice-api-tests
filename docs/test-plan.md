# Test plan: dice-api

Status: **approved on 2026-12-28**, with D1 to D4. The scope was reduced on the same day: RNF3
(performance) and RNF4 (contract) were removed, and RNF2 was limited to d6 and d20.

## Scope and oracle

- Black box: the service is accessed over HTTP only. From its repository, only `README.md` and
  `openapi.json` were read.
- Expected results come from [requirements](../README.md#requirements) RF1–RF6 (functional), RNF1 and RNF2 (non-functional),
  never from the API responses.
- Exact values are computed by the test itself (arithmetic over `rolls`, dice enumeration for
  `/stats`). There are no "golden" values copied from the service.
- Items marked **†** come from the dice-api README or OpenAPI, not from the requirements. They are only
  verified if approved (see [Decisions](#decisions)).
- "Error format" means: body `{"error": {"code", "message", "position"}}`, with `code` and
  `message` non-empty strings and `position` an integer ≥ 0 or `null`.
- A divergence between API and requirement becomes a file in [bugs/](bugs/README.md); the test does
  not change.

**Priority:** P1 = core requirement; P2 = relevant edge; P3 = low risk or outside the requirements.

## Smoke

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| SMK-01 | † | Smoke | `GET /health` | 200, `status` = `ok`, non-empty `version` | P1 |

## RF1: NdX notation and constants (functional)

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-101 | RF1 | Equivalence partitioning | `3d6` | 200; 3 faces between 1 and 6; `total` = sum | P1 |
| F-102 | RF1 | Notation equivalence | `d20` and `1d20`, same seed | 1 face between 1 and 20; same `rolls` and `total` | P1 |
| F-103 | RF1 | Partition | `2d6+3` | `total` = sum of faces + 3 | P1 |
| F-104 | RF1 | Partition | `1d20-4` | `total` = face − 4 | P1 |
| F-105 | RF1 | Term combination | `3d8+2d4-5+1d6` | 4 terms in the written order; `total` = signed sum | P1 |
| F-106 | RF1 | Exact value | `2d1+3-1` | `total` = 4 | P2 |
| F-107 | RF1 | Boundary value | `1d4-10` | 200; negative `total` between −9 and −6 | P2 |
| F-108 | RF1 | Partition | `5` and `10-3` | `total` = 5 and 7 | P3 |
| F-109 | RF1, RF5 | Invalid partition (table) | `2d`, `d`, `2x6`, `2d6+`, `2d6++3`, `abc`, `2d6*2` | 422, error format; † `SYNTAX_ERROR` | P1 |
| F-110 | RF1, RF5 | Invalid partition | `""` | 422, error format; † `EMPTY_EXPRESSION` | P1 |

## RF2: kh and kl (functional)

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-201 | RF2 | Partition | `4d6kh3`, several seeds | `kept` = 3 highest of `rolls`; 1 in `dropped` | P1 |
| F-202 | RF2 | Partition | `4d6kl1`, several seeds | `kept` = lowest face; 3 in `dropped` | P1 |
| F-203 | RF2 | Equivalence | `4d6kh` and `4d6kh1`, same seed | Same `rolls`, `kept`, `dropped`, `total` | P1 |
| F-204 | RF2 | Equivalence | `4d6kl` and `4d6kl1`, same seed | Same as above | P1 |
| F-205 | RF2 | Boundary value (K = N) | `3d6kh3`, `3d6kl3` | `kept` with 3 faces; empty `dropped` | P1 |
| F-206 | RF2 | Boundary value (K = N = 1) | `1d20kl1` | The face is kept | P2 |
| F-207 | RF2, RF5 | Boundary value (K = 0) | `4d6kh0`, `4d6kl0` | 422; † `INVALID_KEEP` | P1 |
| F-208 | RF2, RF5 | Boundary value (K = N+1) | `4d6kh5`, `4d6kl5` | 422; † `INVALID_KEEP` | P1 |
| F-209 | RF2 | Combination | `2d20kh1+5`, `10-4d6kh3` | `total` uses only the kept faces, with the sign | P2 |
| F-210 | RF2 | Ties | `10d2kh5` | `kept` = the 5 highest faces (as a multiset) | P2 |

## RF3: response consistency

The invariants are: `len(rolls) = N`; faces between 1 and X; `kept` + `dropped` = `rolls` (as a
multiset); `subtotal` = sum of `kept`; `total` = Σ `sign` × `subtotal`.

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-301 | RF3 | Invariants | `2d6+1d8-3` | All invariants; without kh/kl, `kept` = `rolls` and empty `dropped` | P1 |
| F-302 | RF3 | Invariants | `6d10kh4-3d4kl+7` | All invariants | P1 |
| F-303 | RF3 | Partition | `1d6-2` | Constant term with `subtotal` 2 and `sign` −1 | P2 |
| P-301 | RF3, RF1, RF2 | Property (Hypothesis) | Generated valid expressions within the limits, random seeds | 200 and all invariants | P1 |

## RF4: reproducibility

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-401 | RF4 | Repetition | `4d6kh3+2`, seed 42, twice | Identical bodies | P1 |
| F-402 | RF4 | Round trip | `10d20` without seed; send back the returned seed | Integer `seed` in the response; identical second body | P1 |
| F-403 | RF4 | Boundary value | Seeds 0 and 2^53−1 † | 200; identical repetition | P2 |
| F-404 | RF4 | Partition † | `seed: null` | Same as an omitted seed: returns a reproducible seed | P2 |
| F-405 | RF4 | Sanity | `10d1000`, seeds 1 to 20 | Not all results equal | P2 |
| F-406 | RF4 | Persistence | Same seed before and after restarting the container | Identical bodies on the same version | P3 |
| P-401 | RF4 | Property | Any valid expression and seed, twice | Identical bodies | P1 |

## RF5: errors

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-501 | RF5 | Table | `/roll` with `{`, `{'a':1}`, `{"expression":"d6",}` | 400, error format; † `INVALID_JSON` | P1 |
| F-502 | RF5 | Table | The same bodies on `/stats` | Same as above | P1 |
| F-503 | RF5 | Boundary value | Empty body, `/roll` and `/stats` | 400, error format (an empty body is not JSON) | P2 |
| F-504 | RF5 | Partition | Body `[]`, `"d6"`, `1`, `null` | 422, error format; † `INVALID_REQUEST` | P1 |
| F-505 | RF5 | Partition | `{}` and `{"seed": 1}` | 422, error format; † `INVALID_REQUEST` | P1 |
| F-506 | RF5 | Types | `expression`: 123, `null`, `["d6"]` | 422, error format; † `INVALID_REQUEST` | P1 |
| F-507 | RF5 | Types | `seed`: `"abc"`, 42.5; † `"42"`, 42.0, `true` | 422, error format; † `INVALID_REQUEST` | P2 |
| F-508 | RF5 | Boundary value † | `seed`: −1, 2^53 | 422 `INVALID_REQUEST` | P2 |
| F-509 | RF5 | Partition † | Extra field `{"expression":"d6","x":1}` | 422 `INVALID_REQUEST` | P3 |
| F-510 | RF5 | `position` value † | `2d6+x` | `position` = 4, the 0-based index of the invalid character | P2 |
| F-511 | RF5 | Partition † | Valid JSON with `Content-Type: text/plain` or no header | 422 `INVALID_REQUEST` | P3 |
| F-512 | RF5 | Boundary value | `0d6` and `1d0` | 422; † `INVALID_DICE_COUNT` and `INVALID_FACES` | P1 |
| F-513 | RF5 | Partition † | Unknown route; `GET /roll` | 404 `NOT_FOUND`; 405 `METHOD_NOT_ALLOWED`, error format | P3 |
| P-501 | RF5 | Fuzzing (Hypothesis) | Arbitrary text in `expression` | Never 5xx; 200 response or 422 in the error format | P1 |

## RF6: /stats

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-601 | RF6 | Exact value | `2d6+3` | `min` 5, `max` 15, `mean` 10; distribution equal to the enumeration (tolerance 1e-9) | P1 |
| F-602 | RF6 | Exact value | `d20` | 20 totals with probability 0.05 | P1 |
| F-603 | RF6 | Negative sign | `1d6-1d6` | `min` −5, `max` 5, `mean` 0, P(0) = 6/36 | P1 |
| F-604 | RF6 | Combination | `3d6+2d4-3` | `min` 2, `max` 23, `mean` 12.5; enumerated distribution | P2 |
| F-605 | RF6 | Boundary value | `7` | `min` = `max` = `mean` = 7; a single total with probability 1 | P3 |
| F-606 | RF6 | Invariants | Several expressions | Unique totals; probabilities in (0, 1] adding up to 1; `min`/`max` = extremes; `mean` = Σ total × p | P1 |
| F-607 | RF6, RF5 | Table | `4d6kh3`, `4d6kh`, `4d6kl1`, `4d6kl` | 422, `UNSUPPORTED_IN_STATS`, error format | P1 |
| F-608 | RF6, RNF1 | Precedence | `21d6kh1` | 422, `UNSUPPORTED_IN_STATS` | P2 |
| F-609 | RF6 | Consistency | `/roll` (100 seeds) and `/stats` of `3d6+2` | Every rolled `total` is in the distribution | P2 |
| P-601 | RF6 | Property + oracle | Generated small (enumerable) expressions | Equal to the enumeration | P1 |

## RNF1: limits (boundary value analysis, functional)

On invalid rows: 422 and error format. The code in parentheses is †.

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-701 | RNF1 | Limit and limit+1 | Expression of 200 (`10` + `+1`×99) and 201 (`100` + `+1`×99) characters, `/roll` | 200; 422 (`EXPRESSION_TOO_LONG`) | P1 |
| F-702 | RNF1 | Limit and limit+1 | The same on `/stats` | Same as above | P2 |
| F-703 | RNF1 | Limit and limit+1 | `100d6`, `101d6` on `/roll` | 200; 422 (`TOO_MANY_DICE`) | P1 |
| F-704 | RNF1 | Sum across terms | `50d6+50d6`, `50d6+51d6` on `/roll` | 200; 422 (`TOO_MANY_DICE`) | P1 |
| F-705 | RNF1 | Limit and limit+1 | `1d1000`, `1d1001` on `/roll` | 200; 422 (`TOO_MANY_FACES`) | P1 |
| F-706 | RNF1 | Limit and limit+1 | `20d6`, `21d6`, `10d6+11d6` on `/stats` | 200; 422; 422 (`TOO_MANY_DICE`) | P1 |
| F-707 | RNF1 | Limit and limit+1 | `1d100`, `1d101` on `/stats` | 200; 422 (`TOO_MANY_FACES`) | P1 |
| F-708 | RNF1 | Worst case | `100d1000` on `/roll`, `20d100` on `/stats` | 200 | P2 |
| F-709 | RNF1 | Limit and limit+1 | `1000000`, `1000001`, `1d6-1000000`, `1d6-1000001`, on both endpoints | 200; 422; 200; 422 (`CONSTANT_TOO_LARGE`) | P1 |
| F-710 | RNF1, RF5 | Robustness | `999999999999999999999d6`, `1d999999999999999999999` | 422, never 5xx | P2 |

## RNF2: uniformity (statistical)

Coverage is deliberately limited, as this is a demonstration project: only d6 and d20 are verified.
Other dice (d2, d100, d1000) are not tested.

Chi-square goodness-of-fit test against the uniform distribution. Seeds are fixed, so the result is
deterministic for a given version. Each seed produces one request of 100 dice.

Significance level: α = 0.01 for the family, with Bonferroni correction for the 2 cases (α = 0.005
per case). H0: all faces have the same probability. It fails if the statistic exceeds the critical
value. The test measures only face frequency, not independence between faces.

| ID | Requirement | Technique | Input | Sample (expected per face) | Expected result | Prio. |
|---|---|---|---|---|---|---|
| S-02 | RNF2 | Chi-square, 5 df | `100d6`, seeds 101–400 | 30,000 (5,000) | χ² ≤ 16.750 | P1 |
| S-03 | RNF2 | Chi-square, 19 df | `100d20`, seeds 1001–1300 | 30,000 (1,500) | χ² ≤ 38.582 | P1 |

Every face from 1 to X must also appear, and none outside that range.

## README rules outside the requirements (†)

| ID | Requirement | Technique | Input | Expected result | Prio. |
|---|---|---|---|---|---|
| F-801 | † | Equivalence | `D20`, `4D6KH3` | Accepted; canonical `notation` (`1d20`, `4d6kh3`) | P3 |
| F-802 | † | Partition | `2d6 + 3`; `2 d6`; tab or line break | Accepted; 422; 422 (`SYNTAX_ERROR`) | P3 |
| F-803 | † | Partition | `+d6`, `-1d6` | 422 `SYNTAX_ERROR` | P3 |
| F-804 | † | Order and ties | `4d6kh2`, `6d3kl3`, several seeds | `kept` and `dropped` in `rolls` order; on a tie, the first rolled are kept | P3 |

## Decisions

| # | Question | Decision |
|---|---|---|
| D1 | The requirements only name the code `UNSUPPORTED_IN_STATS`. Do the other codes in the README table count as oracle? | Approved: yes |
| D2 | Verify the value of `position` (F-510), besides its presence? | Approved: yes |
| D3 | Include F-801 to F-804 and the other † items (strict types, seed range, extra fields, 404/405)? | Approved: yes |
| D4 | Is "up to 100 dice" per expression (sum of terms) or per term? | Approved: per expression |
| D5 | Add `scipy` to the stack for the chi-square p-value? | No: fixed critical values in the test |

## Divergences between the OpenAPI and the requirements

Analysis of the `openapi.json` from commit `e174f15`, equal to the one published at
`GET /openapi.json`.

| # | Point | Impact |
|---|---|---|
| O1 | `ErrorDetail` requires `position`, but the `INVALID_JSON`, `INVALID_REQUEST` and `INTERNAL_ERROR` examples do not include it | Examples contradict the schema itself and the RF5 format |
| O2 | The `/stats` example requests `2d6+3`, but the example response is that of a `1d4` (`min` 1, `max` 4, `mean` 2.5). For `2d6+3` it would be 5, 15 and 10 | Misleading documentation (RF6) |
| O3 | RNF1 limits are missing: only `maxLength: 200`. Dice, faces and constants do not appear (only example messages) | RNF1 cannot be verified from the contract |
| O4 | Nothing describes the RF1/RF2 notation (no `pattern` or `description` on `expression`) | Clients cannot discover kh/kl from the contract |
| O5 | The RF6 restriction (kh/kl on `/stats`) appears only as an error example | Same as above |
| O6 | Unconstrained responses: `seed`, faces and `probability` have no minimum or maximum; `position` accepts negatives; objects accept extra fields | Schema-only validation would let wrong responses through; the functional tests cover this |
| O7 | No relation between status and `code`: any code is valid with 400 or 422 | RF5 needs an explicit assertion |
| O8 | 404 and 405 are in the `ErrorCode` enum, but no operation declares them | No impact on the requirements |
| O9 | `RollResponse` does not report the version, part of the RF4 condition | The version is obtained from `GET /health` |

Requirement gaps (defined by the OpenAPI or the README, not by the requirements): range and strict
type of `seed`, rejection of unknown fields, format of `distribution` items, the `type`, `sign` and
`notation` fields, and `Content-Type` handling.

## Environment and criteria

- Service: version 1.0.0, commit `e174f1538776d3976ee1ad9696f3a2ab68fb320e` (the repository has no
  tags).
- Entry: `GET /health` returns 200 within the timeout.
- Exit: all approved cases executed; every failure explained by a recorded bug.

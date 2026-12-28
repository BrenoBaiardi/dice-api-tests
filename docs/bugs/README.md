# Bugs

One file per divergence between the API and a requirement: `BUG-NNN-short-title.md`.
The test that found the divergence keeps failing until the API is fixed.

No bugs recorded. In the 2026-12-28 run (version 1.0.0, commit `e174f15`), no test found a
divergence between the API and the requirements.

## Template

```markdown
# BUG-NNN: title

- **Requirement:** RFx / RNFx
- **Case / test:** ID and test path
- **Service version:** value from GET /health and commit used in the build
- **Severity:** high | medium | low

## Steps
1. Complete request (method, route, headers, body)

## Expected
What the requirement determines, with the quote.

## Actual
Response status and body, unedited.
```

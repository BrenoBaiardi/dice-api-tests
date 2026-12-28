# Bugs

Um arquivo por divergência entre a API e um requisito: `BUG-NNN-titulo-curto.md`.
O teste que encontrou a divergência continua falhando até a API ser corrigida.

Nenhum bug registrado. Na execução de 2026-12-28 (versão 1.0.0, commit `e174f15`), nenhum teste
encontrou divergência entre a API e os requisitos.

## Modelo

```markdown
# BUG-NNN: título

- **Requisito:** RFx / RNFx
- **Caso / teste:** ID e caminho do teste
- **Versão do serviço:** valor de GET /health e commit usado no build
- **Severidade:** alta | média | baixa

## Passos
1. Requisição completa (método, rota, cabeçalhos, corpo)

## Esperado
O que o requisito determina, com a citação.

## Obtido
Status e corpo da resposta, sem edição.
```

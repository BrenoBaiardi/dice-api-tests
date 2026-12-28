# Rastreabilidade: requisitos, casos e testes

Os casos estão descritos no [plano de testes](test-plan.md).

## Cobertura por requisito

| Requisito | Casos | Automatizados | Sem teste |
|---|---|---|---|
| RF1 | 11 | 11 | — |
| RF2 | 11 | 11 | — |
| RF3 | 4 | 4 | — |
| RF4 | 7 | 7 | — |
| RF5 | 20 | 19 | C-03 |
| RF6 | 10 | 10 | — |
| RNF1 | 11 | 11 | — |
| RNF2 | 5 | 0 | S-01, S-02, S-03, S-04, S-05 |
| RNF3 | 2 | 0 | L-01, L-02 |
| RNF4 | 5 | 2 | C-01, C-02, C-03 |

## RF1

| Caso | Teste |
|---|---|
| F-101 | [`test_rf1_notation.py::test_expressao_valida`](../tests/functional/test_rf1_notation.py) |
| F-102 | [`test_rf1_notation.py::test_d20_equivale_a_1d20`](../tests/functional/test_rf1_notation.py) |
| F-103 | [`test_rf1_notation.py::test_expressao_valida`](../tests/functional/test_rf1_notation.py) |
| F-104 | [`test_rf1_notation.py::test_expressao_valida`](../tests/functional/test_rf1_notation.py) |
| F-105 | [`test_rf1_notation.py::test_expressao_valida`](../tests/functional/test_rf1_notation.py) |
| F-106 | [`test_rf1_notation.py::test_valor_exato`](../tests/functional/test_rf1_notation.py) |
| F-107 | [`test_rf1_notation.py::test_total_negativo`](../tests/functional/test_rf1_notation.py) |
| F-108 | [`test_rf1_notation.py::test_valor_exato`](../tests/functional/test_rf1_notation.py) |
| F-109 | [`test_rf1_notation.py::test_sintaxe_invalida`](../tests/functional/test_rf1_notation.py) |
| F-110 | [`test_rf1_notation.py::test_expressao_vazia`](../tests/functional/test_rf1_notation.py) |
| P-301 | [`test_rf3_properties.py::test_invariantes_em_expressoes_validas`](../tests/property/test_rf3_properties.py) |

## RF2

| Caso | Teste |
|---|---|
| F-201 | [`test_rf2_keep.py::test_mantem_as_faces_certas`](../tests/functional/test_rf2_keep.py) |
| F-202 | [`test_rf2_keep.py::test_mantem_as_faces_certas`](../tests/functional/test_rf2_keep.py) |
| F-203 | [`test_rf2_keep.py::test_sem_numero_equivale_a_um`](../tests/functional/test_rf2_keep.py) |
| F-204 | [`test_rf2_keep.py::test_sem_numero_equivale_a_um`](../tests/functional/test_rf2_keep.py) |
| F-205 | [`test_rf2_keep.py::test_mantem_as_faces_certas`](../tests/functional/test_rf2_keep.py) |
| F-206 | [`test_rf2_keep.py::test_mantem_as_faces_certas`](../tests/functional/test_rf2_keep.py) |
| F-207 | [`test_rf2_keep.py::test_k_fora_do_intervalo`](../tests/functional/test_rf2_keep.py) |
| F-208 | [`test_rf2_keep.py::test_k_fora_do_intervalo`](../tests/functional/test_rf2_keep.py) |
| F-209 | [`test_rf2_keep.py::test_mantem_as_faces_certas`](../tests/functional/test_rf2_keep.py) |
| F-210 | [`test_rf2_keep.py::test_mantem_as_faces_certas`](../tests/functional/test_rf2_keep.py) |
| P-301 | [`test_rf3_properties.py::test_invariantes_em_expressoes_validas`](../tests/property/test_rf3_properties.py) |

## RF3

| Caso | Teste |
|---|---|
| F-301 | [`test_rf3_coherence.py::test_resposta_coerente`](../tests/functional/test_rf3_coherence.py) |
| F-302 | [`test_rf3_coherence.py::test_resposta_coerente`](../tests/functional/test_rf3_coherence.py) |
| F-303 | [`test_rf3_coherence.py::test_resposta_coerente`](../tests/functional/test_rf3_coherence.py) |
| P-301 | [`test_rf3_properties.py::test_invariantes_em_expressoes_validas`](../tests/property/test_rf3_properties.py) |

## RF4

| Caso | Teste |
|---|---|
| F-401 | [`test_rf4_reproducibility.py::test_mesma_seed_mesmo_resultado`](../tests/functional/test_rf4_reproducibility.py) |
| F-402 | [`test_rf4_reproducibility.py::test_seed_devolvida_reproduz`](../tests/functional/test_rf4_reproducibility.py) |
| F-403 | [`test_rf4_reproducibility.py::test_seeds_nos_limites`](../tests/functional/test_rf4_reproducibility.py) |
| F-404 | [`test_rf4_reproducibility.py::test_seed_nula_equivale_a_omitida`](../tests/functional/test_rf4_reproducibility.py) |
| F-405 | [`test_rf4_reproducibility.py::test_seeds_diferentes_variam`](../tests/functional/test_rf4_reproducibility.py) |
| F-406 | [`test_rf4_reproducibility.py::test_resultado_sobrevive_a_reinicio`](../tests/functional/test_rf4_reproducibility.py) |
| P-401 | [`test_rf4_properties.py::test_duas_chamadas_iguais`](../tests/property/test_rf4_properties.py) |

## RF5

| Caso | Teste |
|---|---|
| F-109 | [`test_rf1_notation.py::test_sintaxe_invalida`](../tests/functional/test_rf1_notation.py) |
| F-110 | [`test_rf1_notation.py::test_expressao_vazia`](../tests/functional/test_rf1_notation.py) |
| F-207 | [`test_rf2_keep.py::test_k_fora_do_intervalo`](../tests/functional/test_rf2_keep.py) |
| F-208 | [`test_rf2_keep.py::test_k_fora_do_intervalo`](../tests/functional/test_rf2_keep.py) |
| F-501 | [`test_rf5_errors.py::test_json_malformado`](../tests/functional/test_rf5_errors.py) |
| F-502 | [`test_rf5_errors.py::test_json_malformado`](../tests/functional/test_rf5_errors.py) |
| F-503 | [`test_rf5_errors.py::test_corpo_vazio`](../tests/functional/test_rf5_errors.py) |
| F-504 | [`test_rf5_errors.py::test_corpo_que_nao_e_objeto`](../tests/functional/test_rf5_errors.py) |
| F-505 | [`test_rf5_errors.py::test_expressao_ausente`](../tests/functional/test_rf5_errors.py) |
| F-506 | [`test_rf5_errors.py::test_tipo_de_expressao`](../tests/functional/test_rf5_errors.py) |
| F-507 | [`test_rf5_errors.py::test_tipo_de_seed`](../tests/functional/test_rf5_errors.py) |
| F-508 | [`test_rf5_errors.py::test_seed_fora_da_faixa`](../tests/functional/test_rf5_errors.py) |
| F-509 | [`test_rf5_errors.py::test_campo_desconhecido`](../tests/functional/test_rf5_errors.py) |
| F-510 | [`test_rf5_errors.py::test_position_aponta_o_caractere_invalido`](../tests/functional/test_rf5_errors.py) |
| F-511 | [`test_rf5_errors.py::test_content_type_nao_json`](../tests/functional/test_rf5_errors.py) |
| F-512 | [`test_rf5_errors.py::test_contagem_e_faces_zero`](../tests/functional/test_rf5_errors.py) |
| P-501 | [`test_rf5_properties.py::test_texto_arbitrario_nunca_quebra`](../tests/property/test_rf5_properties.py) |
| F-607 | [`test_rf6_stats.py::test_keep_nao_suportado`](../tests/functional/test_rf6_stats.py) |
| F-710 | [`test_rnf1_limits.py::test_numero_enorme`](../tests/functional/test_rnf1_limits.py) |
| C-03 | Pendente: aguarda `contract/openapi.json` |

## RF6

| Caso | Teste |
|---|---|
| F-601 | [`test_rf6_stats.py::test_valores_exatos`](../tests/functional/test_rf6_stats.py) |
| F-602 | [`test_rf6_stats.py::test_valores_exatos`](../tests/functional/test_rf6_stats.py) |
| F-603 | [`test_rf6_stats.py::test_valores_exatos`](../tests/functional/test_rf6_stats.py) |
| F-604 | [`test_rf6_stats.py::test_valores_exatos`](../tests/functional/test_rf6_stats.py) |
| F-605 | [`test_rf6_stats.py::test_valores_exatos`](../tests/functional/test_rf6_stats.py) |
| F-606 | [`test_rf6_stats.py::test_invariantes_da_distribuicao`](../tests/functional/test_rf6_stats.py) |
| F-607 | [`test_rf6_stats.py::test_keep_nao_suportado`](../tests/functional/test_rf6_stats.py) |
| F-608 | [`test_rf6_stats.py::test_keep_tem_precedencia_sobre_limite`](../tests/functional/test_rf6_stats.py) |
| F-609 | [`test_rf6_stats.py::test_totais_rolados_estao_na_distribuicao`](../tests/functional/test_rf6_stats.py) |
| P-601 | [`test_rf6_properties.py::test_stats_igual_a_enumeracao`](../tests/property/test_rf6_properties.py) |

## RNF1

| Caso | Teste |
|---|---|
| F-608 | [`test_rf6_stats.py::test_keep_tem_precedencia_sobre_limite`](../tests/functional/test_rf6_stats.py) |
| F-701 | [`test_rnf1_limits.py::test_200_caracteres_em_roll`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_201_caracteres`](../tests/functional/test_rnf1_limits.py) |
| F-702 | [`test_rnf1_limits.py::test_200_caracteres_em_stats`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_201_caracteres`](../tests/functional/test_rnf1_limits.py) |
| F-703 | [`test_rnf1_limits.py::test_no_limite_em_roll`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_acima_do_limite_em_roll`](../tests/functional/test_rnf1_limits.py) |
| F-704 | [`test_rnf1_limits.py::test_no_limite_em_roll`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_acima_do_limite_em_roll`](../tests/functional/test_rnf1_limits.py) |
| F-705 | [`test_rnf1_limits.py::test_no_limite_em_roll`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_acima_do_limite_em_roll`](../tests/functional/test_rnf1_limits.py) |
| F-706 | [`test_rnf1_limits.py::test_no_limite_em_stats`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_acima_do_limite_em_stats`](../tests/functional/test_rnf1_limits.py) |
| F-707 | [`test_rnf1_limits.py::test_no_limite_em_stats`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_acima_do_limite_em_stats`](../tests/functional/test_rnf1_limits.py) |
| F-708 | [`test_rnf1_limits.py::test_no_limite_em_roll`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_no_limite_em_stats`](../tests/functional/test_rnf1_limits.py) |
| F-709 | [`test_rnf1_limits.py::test_constante_no_limite`](../tests/functional/test_rnf1_limits.py)<br>[`test_rnf1_limits.py::test_constante_acima_do_limite`](../tests/functional/test_rnf1_limits.py) |
| F-710 | [`test_rnf1_limits.py::test_numero_enorme`](../tests/functional/test_rnf1_limits.py) |

## RNF2

| Caso | Teste |
|---|---|
| S-01 | Adiado |
| S-02 | Adiado |
| S-03 | Adiado |
| S-04 | Adiado |
| S-05 | Adiado |

## RNF3

| Caso | Teste |
|---|---|
| L-01 | Adiado |
| L-02 | Adiado |

## RNF4

| Caso | Teste |
|---|---|
| SMK-01 | [`test_health.py::test_health_responde_ok`](../tests/smoke/test_health.py) |
| C-01 | Pendente: aguarda `contract/openapi.json` |
| C-02 | Pendente: aguarda `contract/openapi.json` |
| C-03 | Pendente: aguarda `contract/openapi.json` |
| C-04 | [`test_rnf4_errors.py::test_rota_ou_metodo_invalido`](../tests/contract/test_rnf4_errors.py) |

## Fora dos requisitos (README, †)

| Caso | Teste |
|---|---|
| F-801 | [`test_readme_rules.py::test_maiusculas_e_notacao_canonica`](../tests/functional/test_readme_rules.py) |
| F-802 | [`test_readme_rules.py::test_espacos_ao_redor_do_operador`](../tests/functional/test_readme_rules.py)<br>[`test_readme_rules.py::test_outros_espacos_sao_rejeitados`](../tests/functional/test_readme_rules.py) |
| F-803 | [`test_readme_rules.py::test_sinal_inicial`](../tests/functional/test_readme_rules.py) |
| F-804 | [`test_readme_rules.py::test_ordem_e_empate`](../tests/functional/test_readme_rules.py) |

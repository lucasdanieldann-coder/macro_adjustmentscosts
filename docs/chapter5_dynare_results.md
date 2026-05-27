# Capítulo 5 — Custos de ajustamento do investimento

## O que foi reproduzido

O apêndice do capítulo 5 apresenta o arquivo `model5.mod`, um modelo RBC/DSGE com custos de ajustamento do investimento e choque de produtividade total dos fatores.

Há uma inconsistência no livro:

- A Tabela 5.1 calibra `psi = 6.000`.
- O código Dynare do apêndice usa `psi = 2.00`.

Por isso foram geradas quatro versões:

- `psi = 0`: benchmark sem custo de ajustamento.
- `psi = 2`: reprodução literal do apêndice.
- `psi = 6`: calibração da Tabela 5.1.
- `psi = 10`: cenário com custo alto.

## Resultados

Os quatro modelos resolvem o steady state e satisfazem as condições de Blanchard-Kahn.

Steady state comum às calibrações:

| Variável | Valor |
|---|---:|
| Y | 0.744697 |
| C | 0.572708 |
| I | 0.171990 |
| K | 2.866494 |
| L | 0.360396 |
| W | 1.343115 |
| R | 0.090928 |
| q | 1.000000 |
| A | 1.000000 |

Tabela curta de sensibilidade:

| psi | I resposta t=1 x100 | Pico de I x100 | Período do pico de I | q resposta t=1 x100 |
|---:|---:|---:|---:|---:|
| 0 | 0.645 | 0.645 | 1 | 0.000 |
| 2 | 0.145 | 0.346 | 6 | 0.615 |
| 6 | 0.081 | 0.264 | 8 | 0.729 |
| 10 | 0.060 | 0.227 | 9 | 0.774 |

Interpretação: maior custo de ajustamento suaviza a resposta inicial do investimento e desloca seu pico para mais tarde. O `q` reage mais fortemente porque o capital instalado se torna relativamente mais valioso quando ajustar investimento é mais custoso.

## Saídas salvas

- `data/all_scenarios_irfs.csv`
- `data/sensitivity_table.csv`
- `data/sensitivity_table_for_slides.csv`
- `data/figures/comparison_irf_investment.png`
- `data/figures/comparison_irf_core_variables.png`
- `data/figures/comparison_irf_all_variables.png`
- `docs/presentation_outline.md`

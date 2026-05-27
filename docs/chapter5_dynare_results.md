# Capítulo 5 — Custos de ajustamento do investimento

## O que foi reproduzido

O apêndice do capítulo 5 apresenta o arquivo `model5.mod`, um modelo RBC/DSGE com custos de ajustamento do investimento e choque de produtividade total dos fatores.

Há uma inconsistência no livro:

- A Tabela 5.1 calibra `psi = 6.000`.
- O código Dynare do apêndice usa `psi = 2.00`.

Por isso foram geradas duas versões:

- `models/model5_psi2_book_appendix.mod`: reprodução literal do apêndice.
- `models/model5_psi6_table_calibration.mod`: mesma estrutura, mas usando `psi = 6.00` da Tabela 5.1.

## Comandos de reprodução

```bash
cd /Users/lucasdaniel/dynare_investment_adjustment/models
octave --eval "addpath('/opt/homebrew/opt/dynare/lib/dynare/matlab'); dynare model5_psi2_book_appendix.mod"
octave --eval "addpath('/opt/homebrew/opt/dynare/lib/dynare/matlab'); dynare model5_psi6_table_calibration.mod"
octave export_dynare_results.m
```

## Resultados

Os dois modelos resolvem o steady state e satisfazem as condições de Blanchard-Kahn.

Steady state comum às duas calibrações:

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

Comparação das respostas ao choque de TFP:

| Calibração | Resposta inicial de I | Pico de I | Período do pico de I | Resposta inicial de q | Pico de q |
|---|---:|---:|---:|---:|---:|
| psi = 2 | 0.001453 | 0.003456 | 6 | 0.006150 | 0.006150 |
| psi = 6 | 0.000806 | 0.002641 | 8 | 0.007285 | 0.007285 |

Interpretação: maior custo de ajustamento (`psi = 6`) suaviza mais a resposta do investimento e desloca o pico para mais tarde. O `q` reage mais fortemente porque o capital instalado se torna relativamente mais valioso quando ajustar investimento é mais custoso.

## Saídas salvas

- `data/model5_psi2_book_appendix/steady_state.csv`
- `data/model5_psi2_book_appendix/irfs.csv`
- `data/model5_psi2_book_appendix/irfs_all_variables.png`
- `data/model5_psi6_table_calibration/steady_state.csv`
- `data/model5_psi6_table_calibration/irfs.csv`
- `data/model5_psi6_table_calibration/irfs_all_variables.png`
- `data/comparison_summary.csv`

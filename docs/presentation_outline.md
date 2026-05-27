# Roteiro de apresentação — Investment adjustment costs

## Slide 1 — Pergunta

No modelo RBC básico, o investimento ajusta rapidamente o estoque de capital após um choque. O capítulo 5 pergunta: o que muda quando investir é custoso?

## Slide 2 — Mecanismo econômico

Custos de ajustamento fazem parte do investimento se perder no processo de instalação/organização do capital. Assim, o agente suaviza a trajetória de investimento, em vez de ajustar tudo instantaneamente.

## Slide 3 — Modelo

O modelo mantém a estrutura RBC com famílias, firmas competitivas, capital, trabalho e choque de TFP. A diferença central está na acumulação de capital:

```text
K_t = (1-delta) K_{t-1} + [1 - psi/2 (I_t/I_{t-1} - 1)^2] I_t
```

O parâmetro `psi` mede a intensidade do custo de ajustamento.

## Slide 4 — Calibração

Foram usados os parâmetros do capítulo:

| Parâmetro | Valor |
|---|---:|
| alpha | 0.35 |
| beta | 0.97 |
| delta | 0.06 |
| gamma | 0.40 |
| rho | 0.95 |
| sigma_e | 0.01 |

O livro tem uma inconsistência: a Tabela 5.1 usa `psi=6`, mas o código final usa `psi=2`. Por isso, foram simulados `psi=0`, `psi=2`, `psi=6` e `psi=10`.

## Slide 5 — Resultado principal

Use o gráfico:

`data/figures/comparison_irf_investment.png`

Mensagem: quanto maior `psi`, menor a resposta inicial do investimento e mais tardio o pico.

## Slide 6 — Variáveis centrais

Use o gráfico:

`data/figures/comparison_irf_core_variables.png`

Mensagem: maior custo de ajustamento reduz a volatilidade do investimento, aumenta a importância do `q` e torna a acumulação de capital mais gradual.

## Slide 7 — Tabela de sensibilidade

Use a tabela:

`data/sensitivity_table_for_slides.csv`

Resumo:

- `psi=0`: investimento reage mais forte no primeiro período.
- `psi=2`: resposta fica hump-shaped, com pico no período 6.
- `psi=6`: resposta inicial menor e pico no período 8.
- `psi=10`: resposta ainda mais suave e pico no período 9.

## Slide 8 — Conclusão

Custos de ajustamento ajudam a gerar uma resposta hump-shaped do investimento a choques de produtividade. O parâmetro `psi` controla a velocidade de ajuste: quanto maior `psi`, mais lenta e suave é a resposta do investimento e mais persistente é a dinâmica do capital.

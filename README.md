# Macro Adjustment Costs — Dynare Replication

Replication of Chapter 5, investment adjustment costs, from José Luis Torres Chacón's dynamic macroeconomics book.

## Contents

- `models/model5_psi2_book_appendix.mod`: Dynare model reproducing the chapter appendix calibration, `psi = 2.00`.
- `models/model5_psi6_table_calibration.mod`: Dynare model using the Table 5.1 calibration, `psi = 6.00`.
- `models/export_dynare_results.m`: Octave script to export Dynare steady states and IRFs to CSV.
- `data/`: exported steady states, impulse-response functions and PNG figures.
- `docs/chapter5_dynare_results.md`: short methodological note and comparison of the two calibrations.

## Important note

The PDF and the full extracted text of the book are **not included** in this repository. Only the replication code, derived numerical outputs and summary documentation are included.

## Requirements

- Octave
- Dynare
- Octave packages: `io`, `statistics`, `datatypes`

On macOS with Homebrew:

```bash
brew install dynare
octave --eval "pkg install -forge datatypes; pkg install -forge io; pkg install -forge statistics"
```

## Run

```bash
cd models
octave --eval "addpath('/opt/homebrew/opt/dynare/lib/dynare/matlab'); dynare model5_psi2_book_appendix.mod"
octave --eval "addpath('/opt/homebrew/opt/dynare/lib/dynare/matlab'); dynare model5_psi6_table_calibration.mod"
octave export_dynare_results.m
```

## Main finding

The book has a calibration inconsistency: Table 5.1 reports `psi = 6.000`, while the appendix Dynare code uses `psi = 2.00`. Both versions solve the steady state and satisfy the Blanchard-Kahn conditions. A larger adjustment cost smooths and delays the investment response to a TFP shock.

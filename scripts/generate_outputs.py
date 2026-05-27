from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

base = Path('/Users/lucasdaniel/dynare_investment_adjustment')
scenarios = [
    ('model5_psi0_no_adjustment_cost', 0, 'psi=0'),
    ('model5_psi2_book_appendix', 2, 'psi=2 appendix'),
    ('model5_psi6_table_calibration', 6, 'psi=6 table'),
    ('model5_psi10_high_adjustment_cost', 10, 'psi=10'),
]

summary_rows = []
all_irfs = []
for label, psi, pretty in scenarios:
    ss = pd.read_csv(base / 'data' / label / 'steady_state.csv')
    irf = pd.read_csv(base / 'data' / label / 'irfs.csv')
    irf['scenario'] = label
    irf['psi'] = psi
    irf['label'] = pretty
    all_irfs.append(irf)
    investment = irf[irf['variable'].eq('I')].copy()
    output = irf[irf['variable'].eq('Y')].copy()
    capital = irf[irf['variable'].eq('K')].copy()
    qratio = irf[irf['variable'].eq('q')].copy()
    summary_rows.append({
        'scenario': label,
        'psi': psi,
        'Y_ss': ss.loc[ss.variable.eq('Y'), 'steady_state'].iloc[0],
        'C_ss': ss.loc[ss.variable.eq('C'), 'steady_state'].iloc[0],
        'I_ss': ss.loc[ss.variable.eq('I'), 'steady_state'].iloc[0],
        'K_ss': ss.loc[ss.variable.eq('K'), 'steady_state'].iloc[0],
        'L_ss': ss.loc[ss.variable.eq('L'), 'steady_state'].iloc[0],
        'I_initial_response': investment.loc[investment.period.eq(1), 'response'].iloc[0],
        'I_peak_response': investment['response'].max(),
        'I_peak_period': int(investment.loc[investment['response'].idxmax(), 'period']),
        'I_cumulative_10_periods': investment.loc[investment.period.le(10), 'response'].sum(),
        'Y_initial_response': output.loc[output.period.eq(1), 'response'].iloc[0],
        'Y_peak_response': output['response'].max(),
        'Y_peak_period': int(output.loc[output['response'].idxmax(), 'period']),
        'K_peak_response': capital['response'].max(),
        'K_peak_period': int(capital.loc[capital['response'].idxmax(), 'period']),
        'q_initial_response': qratio.loc[qratio.period.eq(1), 'response'].iloc[0],
        'q_peak_response': qratio['response'].max(),
        'q_peak_period': int(qratio.loc[qratio['response'].idxmax(), 'period']),
    })

all_irfs_df = pd.concat(all_irfs, ignore_index=True)
all_irfs_df.to_csv(base / 'data' / 'all_scenarios_irfs.csv', index=False)
summary = pd.DataFrame(summary_rows).sort_values('psi')
summary.to_csv(base / 'data' / 'sensitivity_table.csv', index=False)
summary.to_excel(base / 'data' / 'sensitivity_table.xlsx', index=False)

plot_dir = base / 'data' / 'figures'
plot_dir.mkdir(exist_ok=True)

for variables, filename, title in [
    (['I'], 'comparison_irf_investment.png', 'Investment response to TFP shock'),
    (['I', 'K', 'Y', 'q'], 'comparison_irf_core_variables.png', 'Core IRFs by investment adjustment cost'),
    (['Y', 'C', 'I', 'K', 'L', 'W', 'R', 'q', 'A'], 'comparison_irf_all_variables.png', 'All IRFs by investment adjustment cost'),
]:
    rows = 1 if len(variables) == 1 else (2 if len(variables) == 4 else 3)
    cols = 1 if len(variables) == 1 else (2 if len(variables) == 4 else 3)
    fig, axes = plt.subplots(rows, cols, figsize=(8 if len(variables)==1 else 12, 5 if len(variables)==1 else 8), sharex=True)
    axes = [axes] if len(variables) == 1 else axes.ravel()
    for ax, variable in zip(axes, variables):
        for label, psi, pretty in scenarios:
            sub = all_irfs_df[(all_irfs_df['scenario'].eq(label)) & (all_irfs_df['variable'].eq(variable))]
            ax.plot(sub['period'], sub['response'] * 100, linewidth=1.8, label=pretty)
        ax.axhline(0, color='black', linewidth=0.6)
        ax.set_title(variable)
        ax.grid(True, alpha=0.25)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='lower center', ncol=4)
    fig.suptitle(title)
    fig.supxlabel('Period')
    fig.supylabel('Response x 100')
    fig.tight_layout(rect=(0, 0.07, 1, 0.95))
    fig.savefig(plot_dir / filename, dpi=220)
    plt.close(fig)

markdown = summary.copy()
for col in markdown.columns:
    if markdown[col].dtype.kind in 'fc':
        markdown[col] = markdown[col].map(lambda x: f'{x:.6f}')
headers = list(markdown.columns)
with open(base / 'data' / 'sensitivity_table.md', 'w') as handle:
    handle.write('| ' + ' | '.join(headers) + ' |\n')
    handle.write('| ' + ' | '.join(['---'] * len(headers)) + ' |\n')
    for _, row in markdown.iterrows():
        handle.write('| ' + ' | '.join(str(row[col]) for col in headers) + ' |\n')
print(summary.to_string(index=False))

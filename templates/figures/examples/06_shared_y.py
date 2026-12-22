import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/electrolytes.csv')
name = {'C1': r'C$_\mathbf{1}$', 'C2': r'C$_\mathbf{2}$'}
colors = rl.color_dict(name)

fig, axes = rl.figure(1, 3, panel=(3.6, 3.8), sharey=True)
cases = data.groupby('electrolyte')
for ax, (case, d), letter in zip(axes, cases, 'abc'):
    for p in name:
        s = d[d['product'] == p]
        ax.plot(s['U'], s['j'], 'o-', color=colors[p],
                label=name[p])
    ax.set(title=case, xlim=(-1.17, -0.63),
           xticks=[-1, -0.8], xlabel=r'$U$ (V vs. RHE)')
    rl.panel_label(ax, letter, offset=(0, 8))
axes[0].set(ylim=(-0.4, 7.4), yticks=[0, 3, 6],
            ylabel=r'$j$ (mA/cm$^2$)')
rl.label_lines(axes[2])      # same colors: name them once
rl.save(fig, 'shared_y')

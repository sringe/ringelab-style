import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/sites.csv')
colors = rl.color_dict(data.columns, [rl.COPPER, rl.TEAL])
bins = np.arange(-1.1, -0.09, 0.05)     # the same for both

fig, ax = rl.figure()
for alloy, color in colors.items():
    ax.hist(data[alloy], bins, color=color, alpha=0.3)
    ax.hist(data[alloy], bins, color=color, lw=2.6,
            histtype='step')
for alloy, x in [('alloy A', -0.84), ('alloy B', -0.3)]:
    ax.text(x, 64, alloy, color=colors[alloy], ha='center',
            fontweight='bold')
ax.set(xlim=(-1.12, -0.08), xticks=[-1, -0.6, -0.2],
       ylim=(0, 78), yticks=[0, 30, 60],
       xlabel=r'$E_\mathrm{ads}$ (eV)',
       ylabel='number of sites')
rl.save(fig, 'histogram')

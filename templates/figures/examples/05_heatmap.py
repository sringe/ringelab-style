import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/selectivity.csv')
change = data.pivot(index='pH', columns='U', values='dFE')
U = change.columns.to_numpy()
edges = np.append(U - 0.05, U[-1] + 0.05)  # cell borders
rows = np.arange(len(change) + 1)

fig, ax = rl.figure(panel=(5.6, 3.8))
# zero at the grey middle: the same limit on both sides
mesh = ax.pcolormesh(edges, rows, change, vmin=-24, vmax=24,
                     cmap=rl.cmap('copper_teal'),
                     edgecolors='white', linewidth=2.2)
label = r'$\Delta$FE$_{\mathrm{C}_2}$ (% points)'
rl.colorbar(mesh, ax, label, ticks=[-20, 0, 20])
ax.set_yticks(rows[:-1] + 0.5, change.index)
ax.set(xticks=[-1.1, -0.9, -0.7], xlabel=r'$U$ (V vs. RHE)',
       ylabel='pH')
ax.tick_params(length=0)
ax.spines[:].set_visible(False)
rl.save(fig, 'heatmap')

import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
grid = pd.read_csv('data/activity.csv')
rate = grid.pivot(index='E_H', columns='E_CO',
                  values='log_rate')
cats = pd.read_csv('data/catalysts.csv')
fig, ax = rl.figure(panel=(5.6, 3.8))     # room for the bar
levels = np.arange(-4.5, -0.9, 0.5)
filled = ax.contourf(rate.columns, rate.index, rate, levels,
                     cmap=rl.cmap('teal'), extend='min')
ax.contour(rate.columns, rate.index, rate, levels,
           colors='white', linewidths=1.3)
rl.colorbar(filled, ax, r'log$_{10}$ rate', ticks=[-4, -2])
ax.plot(cats['E_CO'], cats['E_H'], 'o', color=rl.INK, ms=11)
for c in cats.itertuples():
    rl.halo(ax.annotate(c.name, (c.E_CO, c.E_H), (8, 6),
                        textcoords='offset points',
                        weight='bold'))
ax.set(xticks=[-1.5, -1, -0.5, 0], yticks=[-0.5, 0, 0.5],
       xlabel=r'$E_\mathrm{CO}$ (eV)',
       ylabel=r'$E_\mathrm{H}$ (eV)')
rl.save(fig, 'contour')

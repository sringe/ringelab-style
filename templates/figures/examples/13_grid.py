import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/density.csv')
models = {'model A': rl.COPPER, 'model B': rl.TEAL,
          'model C': rl.PLUM}
rows = ['density', 'orientation']
fig, axes = rl.figure(2, 3, panel=(3.4, 2.8), sharex=True,
                      sharey='row')
for col, (model, color) in enumerate(models.items()):
    d = data[data['model'] == model]
    for training, s in d.groupby('training', sort=False):
        look = '-' if training == 'specific' else '--'
        for ax, y in zip(axes[:, col], rows):
            ax.plot(s['z'], s[y], look, color=color,
                    label=training)
    axes[0, col].set_title(model, color=color)
    axes[1, col].set_xlabel(r'$z$ (Å)')
axes[0, 0].set(xticks=[2, 4, 6], yticks=[0, 2, 4],
               ylabel=r'$\rho$ (g/cm$^3$)')
axes[1, 0].set(yticks=[-3, -2, -1, 0], ylabel=r'$\rho\langle'
               r'\cos\theta\rangle$ (g/cm$^3$)')
axes[0, 2].legend(loc='upper right', handlelength=1.4)
rl.save(fig, 'grid')

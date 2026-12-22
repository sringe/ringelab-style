import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
runs = pd.read_csv('data/currents.csv')
j = runs.groupby(['product', 'U'])['j']    # three runs each
mean, std = j.mean(), j.std()
name = {'H2': r'H$_\mathbf{2}$', 'C1': r'C$_\mathbf{1}$',
        'C2': r'C$_\mathbf{2}$'}
colors = rl.color_dict(name, [rl.GREY, rl.COPPER, rl.TEAL])

fig, ax = rl.figure()
for p in name:
    ax.errorbar(mean[p].index, mean[p], std[p], fmt='o-',
                elinewidth=2.2, capthick=2.2,
                color=colors[p], label=name[p])
ax.set(xlim=(-1.17, -0.53), ylim=(-0.4, 7),
       xticks=[-1.0, -0.8, -0.6], yticks=[0, 3, 6],
       xlabel=r'$U$ (V vs. RHE)', ylabel=r'$j$ (mA/cm$^2$)')
rl.label_lines(ax)
rl.save(fig, 'errorbars')

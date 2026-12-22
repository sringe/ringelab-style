import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
fe = pd.read_csv('data/fe.csv')
name = {'H2': r'H$_\mathbf{2}$', 'CO': 'CO', 'EtOH': 'EtOH',
        'C2H4': r'C$_\mathbf{2}$H$_\mathbf{4}$'}
colors = rl.color_dict(name, [rl.GREY, rl.COPPER, rl.PLUM,
                              rl.TEAL])
fig, ax = rl.figure()
bottom = np.zeros(len(fe))
for p in ['H2', 'CO', 'C2H4', 'EtOH']:
    ax.bar(fe['U'], fe[p], 0.072, bottom=bottom, lw=2.2,
           color=colors[p], edgecolor='white')
    # name it next to the last bar, at the middle of its part
    middle = bottom[-1] + fe[p].iloc[-1] / 2
    ax.text(-1.16, middle, name[p], color=colors[p],
            fontweight='bold', va='center')
    bottom += fe[p].to_numpy()
ax.set(xlim=(-0.64, -1.38), xticks=[-0.7, -0.9, -1.1],
       ylim=(0, 100), yticks=[0, 50, 100],
       xlabel=r'$U$ (V vs. RHE)', ylabel='FE (%)')
ax.tick_params(axis='x', length=0)
rl.save(fig, 'stacked_bars')

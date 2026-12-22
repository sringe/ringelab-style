import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/profiles.csv')
colors = rl.color_dict(['no field', 'with field'],
                       [rl.GREY, rl.COPPER])

fig, ax = rl.figure()
for case, color in colors.items():
    F, err = data[case], data[case + ' error']
    ax.fill_between(data['xi'], F - err, F + err, lw=0,
                    color=color, alpha=0.25)
    ax.plot(data['xi'], F, color=color, label=case)

ax.set(xlim=(0, 1), xticks=[0, 0.5, 1], ylim=(-0.35, 1.05),
       yticks=[0, 0.5, 1], ylabel=r'$\Delta F$ (eV)',
       xlabel=r'reaction coordinate $\xi$')
rl.label_lines(ax)
rl.save(fig, 'band')

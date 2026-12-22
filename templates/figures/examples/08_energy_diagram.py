import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/fed.csv')

fig, ax = rl.figure(panel=(5.6, 3.8))
rl.energy_levels(ax, data['0 V'], color=rl.GREY,
                 label='0 V')
rl.energy_levels(ax, data['-0.6 V'], color=rl.TEAL,
                 label=r'$-$0.6 V')

ax.set(xlim=(-0.45, 4.35), ylim=(-1.25, 0.95),
       yticks=[-1, 0], ylabel=r'$\Delta G$ (eV)')
ax.set_xticks(range(len(data)), data['state'])
ax.tick_params(axis='x', length=0)
ax.spines['bottom'].set_visible(False)
rl.save(fig, 'energy_diagram')

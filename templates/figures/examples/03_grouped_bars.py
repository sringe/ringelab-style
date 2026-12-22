import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/adsorption.csv')
# more and more solvent: one color, from light to dark
step = {'vacuum': 'light', 'implicit': 'base',
        'explicit': 'dark'}
bars = dict(elinewidth=2.2, capthick=2.2, ecolor=rl.INK)

fig, ax = rl.figure()
x = np.arange(3)
for k, model in enumerate(step):
    d = data[data['model'] == model]
    ax.bar(x + (k - 1) * 0.27, d['E_ads'], 0.27, lw=2.2,
           color=rl.shade('teal', step[model]), label=model,
           edgecolor='white', yerr=d['std'], error_kw=bars)
ax.axhline(0, color=rl.GREY, lw=2.2)
ax.set(ylim=(-1.5, 0.05), yticks=[-1, -0.5, 0],
       ylabel=r'$E_\mathrm{ads}$ (eV)')
ax.set_xticks(x, 'Cu' + d['facet'])
ax.tick_params(axis='x', length=0)
ax.legend(loc='lower left', handlelength=1)
rl.save(fig, 'grouped_bars')

import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/parity.csv')
mae = (data['E_model'] - data['E_dft']).abs().mean()

fig, ax = rl.figure(panel=(4.3, 3.8))
lim = (-2.7, 0.7)
ax.plot(lim, lim, color=rl.GREY, lw=2.2)    # y = x
ax.plot(data['E_dft'], data['E_model'], 'o', color=rl.TEAL,
        ms=9, mew=1.2, alpha=0.8)
ax.text(0.05, 0.95, f'MAE = {mae:.2f} eV', va='top',
        transform=ax.transAxes)

ax.set(xlim=lim, ylim=lim, xticks=[-2, -1, 0],
       yticks=[-2, -1, 0], aspect='equal',
       xlabel=r'$E_\mathrm{DFT}$ (eV)',
       ylabel=r'$E_\mathrm{model}$ (eV)')
rl.save(fig, 'parity')

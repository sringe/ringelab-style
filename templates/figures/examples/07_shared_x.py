import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
current = pd.read_csv('data/stability.csv')
gas = pd.read_csv('data/stability_fe.csv')
colors = rl.color_dict(['pristine', 'modified'])

fig, (top, low) = rl.figure(2, 1, panel=(4.8, 2.6),
                            sharex=True)
for electrode, color in colors.items():
    top.plot(current['t'], current[electrode], lw=2,
             color=color, label=electrode)
    low.plot(gas['t'], gas[electrode], 'o-', color=color)

top.set(ylim=(4, 13), yticks=[5, 10],
        ylabel=r'$j$ (mA/cm$^2$)')
low.set(xlim=(0, 60), xticks=[0, 20, 40, 60], ylim=(12, 56),
        yticks=[20, 40], xlabel=r'$t$ (min)',
        ylabel=r'FE$_{\mathrm{C}_2}$ (%)')
rl.panel_label(top, 'a')
rl.panel_label(low, 'b')
rl.label_lines(top)
rl.save(fig, 'shared_x')

import numpy as np
import pandas as pd
import ringelab_style as rl

rl.use()
data = pd.read_csv('data/tafel.csv')
colors = rl.color_dict(['pristine', 'modified'])

fig, ax = rl.figure()
for electrode, color in colors.items():
    d = data[data['electrode'] == electrode]
    logj = np.log10(d['j'])
    slope, offset = np.polyfit(logj, d['eta'], 1)
    ax.plot(d['j'], offset + slope * logj, color=color,
            label=f'{slope:.0f} mV/dec')         # the fit
    ax.plot(d['j'], d['eta'], 'o', color=color)   # the data

ax.set(xscale='log', xlim=(0.06, 25), ylim=(130, 490),
       yticks=[200, 300, 400], xlabel=r'$j$ (mA/cm$^2$)',
       ylabel=r'$\eta$ (mV)')
rl.label_lines(ax, 'along')
rl.save(fig, 'tafel')

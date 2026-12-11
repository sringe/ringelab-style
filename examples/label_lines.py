"""Three curves labelled in the five ways of rl.label_lines."""
import numpy as np

import ringelab_style as rl

rl.use()
U = np.linspace(-1.6, -0.4, 80)
j = {'hydrogen': 0.02 + 0.2 / (1 + np.exp(9 * (U + 1.25))),
     r'C$_\mathbf{2}$ products': 0.19 * np.exp(-((U + 0.95) / 0.33) ** 2),
     'CO': 0.12 / (1 + np.exp(-8 * (U + 0.75)))}
colors = rl.color_dict(j, [rl.PLUM, rl.TEAL, rl.COPPER])

places = ['curve', 'along', 'beside', 'end', 'legend']
fig, axes = rl.figure(1, len(places), sharey=True)
for ax, where in zip(axes, places):
    for p in j:
        ax.plot(U, j[p], color=colors[p], label=p)
    ax.set(xlim=(-1.6, -0.4), ylim=(0, 0.26), xticks=[-1.5, -1.0, -0.5],
           yticks=[0, 0.1, 0.2], xlabel=r'$U$ (V vs. SHE)',
           title=f"where='{where}'")
    rl.label_lines(ax, where)
axes[0].set_ylabel(r'$j$ (mA/cm$^2$)')
rl.save(fig, 'label_lines', formats=('png',), dpi=100)

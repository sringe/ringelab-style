import ringelab_style as rl

rl.use()                      # lab palette, fonts, bold lines
fig, ax = rl.figure()         # compact size, nothing cut off

U = [-1.5, -1.0, -0.5]
j = {'C1': [1e-1, 1.2e-2, 1e-3], 'C2': [2e-1, 1.8e-1, 1.1e-1]}
name = {'C1': r'C$_\mathbf{1}$', 'C2': r'C$_\mathbf{2}$'}
colors = rl.color_dict(j)     # one fixed color per product

for p in j:
    ax.plot(U, j[p], 'o-', color=colors[p], label=name[p])

ax.set(xlim=(-1.7, -0.3), ylim=(-0.015, 0.23),
       xticks=U, yticks=[0, 0.1, 0.2],
       xlabel=r'$U$ (V vs. SHE)', ylabel=r'$j$ (mA/cm$^2$)')
rl.label_lines(ax)            # names next to the lines, no legend
rl.save(fig, 'quickstart')    # quickstart.pdf and quickstart.png

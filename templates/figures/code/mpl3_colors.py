from itertools import cycle

# walk through the colors of the lab palette
prop_cycle = plt.rcParams['axes.prop_cycle']
colors = cycle(prop_cycle.by_key()['color'])
# one fixed color and one name per product
color_dict = {}
name = {'C1': r'C$_\mathbf{1}$', 'C2': r'C$_\mathbf{2}$'}

for p in ['C1', 'C2']:
    if p not in color_dict:
        color_dict[p] = next(colors)
    c = color_dict[p]
    ax.plot(j[p][0], j[p][1], lw=4, c=c, label=name[p])
    ax.plot(j[p][0], j[p][1], 'o', ms=15, c=c)

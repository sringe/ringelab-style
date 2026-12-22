# first try: write the names at the points by hand
for p in ['C1', 'C2']:
    ax.annotate(p, xy=(j[p][0][1], j[p][1][1]),
                color=color_dict[p], fontsize=fontsize)

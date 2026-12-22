# show the range of the data, with only a few ticks
ax.set_xlim(-1.7, -0.3)
ax.set_ylim(-0.015, 0.23)
ax.set_xticks([-1.5, -1.0, -0.5])
ax.set_yticks([0, 0.1, 0.2])
# LaTeX in the labels: physical quantities italic,
# units and abbreviations upright!
ax.set_xlabel(r'$U$ (V vs. SHE)', fontsize=fontsize)
ax.set_ylabel(r'$j$ (mA/cm$^2$)', fontsize=fontsize)

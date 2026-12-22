import matplotlib.pyplot as plt

# lab style: palette, fonts, bold lines and points
plt.style.use('ringelab.mplstyle')

# one font size for the whole figure
fontsize = 20
# figure size in inches: compact, not a wide strip
fig = plt.figure(figsize=(4.8, 3.8))
# one subplot; add more if you need them
ax = fig.add_subplot()

# readable tick labels; only the left and the bottom axis
ax.tick_params(labelsize=fontsize, width=2.2)
ax.spines[['top', 'right']].set_visible(False)
for side in ['left', 'bottom']:
    ax.spines[side].set_linewidth(2.2)

import ringelab_style as rl

# label the lines directly, no legend: every line
# that has a label=... gets its name next to it,
# in the color of the line and clear of the others
rl.label_lines(ax)

# fit the margins to the axis labels
plt.tight_layout()

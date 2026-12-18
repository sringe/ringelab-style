# Figures in the RingeLab style

## Set up

The lab module `ringelab_style` does the styling. Install it once:

```bash
pip install git+https://github.com/sringe/ringelab-style
```

If it cannot be installed, use the style file of this skill and set the
panel size and spines by hand (4.8 x 3.8 in, only left and bottom axes):

```python
plt.style.use('<this skill>/assets/ringelab.mplstyle')
```

## Write a script, not a picture

Always deliver a Python script that reads the data file and writes the
figure. The user reruns it when the data change and can read every line.
Start from this pattern:

```python
import pandas as pd
import ringelab_style as rl

rl.use()                                   # palette, fonts, bold lines
data = pd.read_csv('data/j.csv')           # the user's data, nothing else

fig, ax = rl.figure()                      # one 4.8 x 3.8 in panel
colors = rl.color_dict(['C1', 'C2'])       # one fixed color per product
name = {'C1': r'C$_\mathbf{1}$', 'C2': r'C$_\mathbf{2}$'}
for p, color in colors.items():
    d = data[data['product'] == p]
    ax.plot(d['U'], d['j'], 'o-', color=color, label=name[p])

ax.set(xlim=(-1.7, -0.3), xticks=[-1.5, -1.0, -0.5],
       ylim=(-0.015, 0.23), yticks=[0, 0.1, 0.2],
       xlabel=r'$U$ (V vs. SHE)', ylabel=r'$j$ (mA/cm$^2$)')
rl.label_lines(ax)                         # names next to the lines
rl.save(fig, 'fig2')                       # fig2.pdf and fig2.png (300 dpi)
```

## The module

| Call | What it does |
|---|---|
| `rl.use()` | switches the style on |
| `rl.figure(nrows, ncols, panel=(4.8, 3.8), sharex=..., sharey=...)` | figure with panels of the given size in inches; `sharey=True` or `'row'` draws the y axis once per row |
| `rl.color_dict(names, colors=None)` | one fixed color per name, in palette order or from `colors` |
| `rl.label_lines(ax, where='curve', side='auto')` | names of all lines next to them; `where=` `'curve'`, `'along'`, `'beside'`, `'end'`, `'legend'` |
| `rl.label(ax, text, xy, color)` | one label placed by hand |
| `rl.panel_label(ax, 'a')` | bold panel letter above the top left corner |
| `rl.save(fig, name)` | writes `name.pdf` and `name.png` |
| `rl.shade(family, step)` | a step of a color: `'base'`, `'text'`, `'dark'`, `'light'`, `'pale'` |
| `rl.cmap('teal')` | sequential map in one hue (also copper, plum, blue, amber, grey) |
| `rl.cmap('copper_teal')` | diverging map, light grey at the reference; use symmetric limits |
| `rl.colorbar(mappable, ax, label)` | slim color bar next to a panel |
| `rl.energy_levels(ax, energies, color, label)` | free energy diagram, levels joined by dots |
| `rl.halo(text)` | white outline that keeps text readable on a colored map |
| `rl.COPPER`, `rl.TEAL`, `rl.PLUM`, `rl.BLUE`, `rl.AMBER`, `rl.GREY`, `rl.INK` | the palette |

## Rules

**Layout**
- Compact panels, about 5:4 (4.8 x 3.8 in), not wide strips.
- One font size: 20 pt for a 4.8 x 3.8 in panel, tick labels included.
- Only the left and the bottom axis. Panels that share an axis draw it once
  (`sharey='row'`, `sharex=True`).
- Three or four ticks per axis.
- Three or four panels per figure are enough; one or two are fine.
- Never two y axes in one panel. Two quantities with different units get
  two panels.

**Color**
- One color, one meaning, in every figure of a project. Make one
  `color_dict` per project (for example in `colors.py`) and import it.
- Keep the standards of the field: Cu orange or brown, Pt silver, and so on.
- How much of something: one hue, light to dark (`rl.cmap('teal')`).
  Above and below a reference: `rl.cmap('copper_teal')` with the same
  limit on both sides. Never a rainbow map.

**Labels**
- Names next to the curves with `rl.label_lines(ax)`, in the line colors.
  Avoid legends; if a grid of panels needs one, one legend serves all.
- Quantities italic, units upright: `r'$U$ (V vs. SHE)'`, `r'$j$ (mA/cm$^2$)'`.
  Labels on symbols upright: `r'$E_\mathrm{ads}$'`, `r'$G_\mathrm{a}$'`.
- Products and species with proper subscripts: `r'C$_\mathbf{2}$'`.

**Plot types**
- Data as points, fits as lines; the fit's label gives its result
  (`'117 mV/dec'`, placed with `where='along'`).
- Parity plots: equal axes, the line y = x, the error as a number inside
  the plot (`MAE = 0.10 eV`).
- Histograms of two sets: the same bins, a light fill plus a step outline.
- Error bars: `ax.errorbar(x, y, yerr, fmt='o-', label=...)` works with
  `rl.label_lines`.

## Check before you show it

1. Run the script. Open the PNG and look at it.
2. Look for labels that overlap lines, points or each other, text cut off
   at the edges, a legend that could be direct labels, colors that differ
   from the project's `color_dict`, and units in italics.
3. Fix one thing at a time and look again.

## Export and fine-tuning

- Save PDF (vector, text stays text) and PNG with 300 dpi: `rl.save`.
- Fine-tune by hand in Inkscape. Do not spend a day on one detail in
  Python.
- Assembling a figure: import the PDFs into Inkscape, label the panels a,
  b, c, align them on guide lines, use the same font size in every panel,
  and never rescale without keeping the aspect ratio.
- Caption: a short description in bold, then one explanation per panel.

## Editing SVG files

An SVG is text: every object is a tag with its position, color and font
size. If the user named the objects in Inkscape (Object Properties, ID),
edit them by ID, change only what was asked, and export to check:

```bash
inkscape fig1.svg --export-type=pdf
```

## Restyling old figures

Adapt the user's existing script to the module: `rl.use()`, `rl.figure()`,
the project's `color_dict`, `rl.label_lines`, `rl.save`. Keep the data and
the computation exactly as they are.

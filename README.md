# ringelab-style

The matplotlib style of the RingeLab. One import gives every figure the same
look: the lab palette, one font size, bold lines, large points with a white
ring and a grey frame.

<img src="examples/quickstart.png" width="420" alt="Example figure in the lab style">

## Install

```bash
pip install git+https://github.com/sringe/ringelab-style
```

Needs Python 3.9 or newer and matplotlib 3.7 or newer.

## Use

```python
import ringelab_style as rl

rl.use()                      # lab palette, fonts, bold lines
fig, ax = rl.figure()         # compact size, nothing cut off

U = [-1.5, -1.0, -0.5]
j = {'C1': [1e-1, 1.2e-2, 1e-3], 'C2': [2e-1, 1.8e-1, 1.1e-1]}
name = {'C1': r'C$_\mathbf{1}$', 'C2': r'C$_\mathbf{2}$'}
colors = rl.color_dict(j)     # one fixed color per product

for p in j:
    ax.plot(U, j[p], 'o-', color=colors[p])
    rl.label(ax, name[p], (U[1], j[p][1]), color=colors[p])

ax.set(xlim=(-1.7, -0.3), ylim=(-0.015, 0.23),
       xticks=U, yticks=[0, 0.1, 0.2],
       xlabel=r'$U$ (V vs. SHE)', ylabel=r'$j$ (mA/cm$^2$)')
rl.save(fig, 'quickstart')    # quickstart.pdf and quickstart.png
```

This is [examples/quickstart.py](examples/quickstart.py) and it draws the
figure above.

If you only want the style and none of the helpers:

```python
import matplotlib.pyplot as plt
plt.style.use('ringelab_style.ringelab')
```

## What is in it

| | |
|---|---|
| `rl.use()` | switches the style on |
| `rl.figure(nrows, ncols)` | a figure with panels of 5.6 x 4.5 in; the layout is fitted to the labels |
| `rl.color_dict(names)` | one fixed color per name, in the order of the palette |
| `rl.label(ax, text, xy, color)` | a bold label next to a curve, instead of a legend |
| `rl.panel_label(ax, 'a')` | the bold panel letter above the top left corner |
| `rl.save(fig, name)` | writes `name.pdf` and `name.png` (300 dpi) |
| `rl.shade(family, step)` | a darker or lighter step of a color, e.g. `rl.shade('teal', 'pale')` |

## Palette

| Name | Constant | Hex |
|---|---|---|
| copper | `rl.COPPER` | `#b97e62` |
| teal | `rl.TEAL` | `#5fa99d` |
| plum | `rl.PLUM` | `#7d5f7e` |
| blue | `rl.BLUE` | `#3d5fa8` |
| amber | `rl.AMBER` | `#c58a00` |
| grey | `rl.GREY` | `#5e5e5e` |
| ink (text) | `rl.INK` | `#393939` |

`rl.PALETTE` is the color cycle in this order. Every color has five steps
(`base`, `text`, `dark`, `light`, `pale`) in `rl.SHADES`.

## The rules behind the style

- **One color, one meaning.** A product, system or setting keeps its color in
  every figure of a manuscript. Make one `color_dict` per project.
- **One font size.** 20 pt for a panel of 5.6 x 4.5 in, also for tick labels.
- **Labels at the curves.** Use `rl.label` and avoid legends where you can.
- **Quantities italic, units upright.** `r'$U$ (V vs. SHE)'`, not `'U (V)'`
  in one face.
- **Few ticks.** Three or four per axis are enough.
- **Save a PDF.** Text stays text, so the figure can be fine-tuned in
  Inkscape.

## Tests

```bash
pip install "ringelab-style[test] @ git+https://github.com/sringe/ringelab-style"
pytest
```

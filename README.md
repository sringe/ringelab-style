# ringelab-style

The matplotlib style of the RingeLab. One import gives every figure the same
look: the lab palette, one font size, bold lines, large points with a white
ring and only the left and the bottom axis, in grey. The repository also has
the lab's [slide and poster templates](#templates-for-slides-and-posters),
the [presentation guide](templates/ringelab_presentation_guide.pdf) and a
[skill for AI tools](#a-skill-for-claude-and-other-ai-tools).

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
    ax.plot(U, j[p], 'o-', color=colors[p], label=name[p])

ax.set(xlim=(-1.7, -0.3), ylim=(-0.015, 0.23),
       xticks=U, yticks=[0, 0.1, 0.2],
       xlabel=r'$U$ (V vs. SHE)', ylabel=r'$j$ (mA/cm$^2$)')
rl.label_lines(ax)            # names next to the lines, no legend
rl.save(fig, 'quickstart')    # quickstart.pdf and quickstart.png
```

This is [examples/quickstart.py](examples/quickstart.py) and it draws the
figure above.

If you only want the style and none of the helpers:

```python
import matplotlib.pyplot as plt
plt.style.use('ringelab_style.ringelab')
```

## Templates for slides and posters

| | Download | Look at it |
|---|---|---|
| Slides, 16:9 | [ringelab-slides.zip](https://github.com/sringe/ringelab-style/raw/main/ringelab-slides.zip) | [PDF](templates/ringelab_template.pdf) |
| Poster, A0 portrait | [ringelab-poster.zip](https://github.com/sringe/ringelab-style/raw/main/ringelab-poster.zip) | [PDF](templates/ringelab_poster.pdf), [PDF without IBS and CMSD](templates/ringelab_poster_without_ibs_cmsd.pdf) |

- **On your computer:** unzip, then `latexmk -pdf ringelab_template.tex` or
  `latexmk -pdf ringelab_poster.tex` (pdfLaTeX, a full TeX Live or MacTeX).
- **On Overleaf:** New Project, Upload Project, choose the zip.
- Keep the `.sty` files and the folder `logo/` next to your `.tex` file.
- The text, numbers and figures in the templates are examples with synthetic
  data. Replace all of them.
- The logos belong to their owners. On a poster, keep only the logos of the
  partners and funders of the work shown. Korea University does not allow
  changes to its emblem; for its official events use the original version
  (the line is in the preamble of the poster).

The folder [templates](templates) has the same files, and the
[presentation guide](templates/ringelab_presentation_guide.pdf) with its
LaTeX source.

## A skill for Claude and other AI tools

[skills/ringelab](skills/ringelab) is an Agent Skill: the lab's rules for
writing, figures, talks and posters, this module, the beamer themes, the
slide and poster templates and the university emblem in one folder. With it
installed, an AI assistant makes figures, slides and posters in the lab style
without long prompts.

| Tool | Install |
|---|---|
| Claude Code | `/plugin marketplace add sringe/ringelab-style`, then `/plugin install ringelab@ringelab`; or copy `skills/ringelab` to `~/.claude/skills/` |
| Claude app | upload [ringelab-skill.zip](ringelab-skill.zip) as a skill (code execution must be on) |
| Codex, GitHub Copilot and other agents that read `SKILL.md` | copy `skills/ringelab` to `~/.agents/skills/` |

The assistant uses the skill by itself when a task is about figures, slides,
a poster or a manuscript. In Claude Code you can also call it by name: `/ringelab`,
or `/ringelab:ringelab` when it came as a plugin.

## Labels next to the lines

Give every line its name with `label=`, as for a legend, and call
`rl.label_lines(ax)`. The names are written next to the lines in the line
colors. They keep clear of the other lines, of the points, of the frame and
of each other, and they are placed again when the limits, the size or the
layout of the figure change.

<img src="examples/label_lines.png" width="900" alt="The five ways to place the labels">

| `where=` | |
|---|---|
| `'curve'` | next to the line; the text follows its bends (the default) |
| `'along'` | next to the line and parallel to it, as one straight text |
| `'beside'` | next to the line, horizontal |
| `'end'` | at the right end of the line; colliding labels are moved apart |
| `'legend'` | a legend without a box, text in the line colors |

Good to know:

- Where a line is too steep for readable text the label is set horizontally.
  A line with no room next to it gets its label at the end.
- `side='above'` or `side='below'` fixes the side of the line.
- A curved label is one text object per letter in the PDF. If you want to
  edit the labels in Inkscape, `'along'`, `'beside'` and `'end'` give one
  text object per label.
- `rl.label(ax, text, xy, color)` still places a single label by hand.

The figure above is made by [examples/label_lines.py](examples/label_lines.py).

## What is in it

| | |
|---|---|
| `rl.use()` | switches the style on |
| `rl.figure(nrows, ncols)` | a figure with panels of 4.8 x 3.8 in; the layout is fitted to the labels; with `sharey=True` the y axis is drawn once per row |
| `rl.color_dict(names)` | one fixed color per name, in the order of the palette |
| `rl.label_lines(ax)` | the names of all lines next to the lines, placed automatically |
| `rl.label(ax, text, xy, color)` | one bold label next to a curve, placed by hand |
| `rl.panel_label(ax, 'a')` | the bold panel letter above the top left corner |
| `rl.save(fig, name)` | writes `name.pdf` and `name.png` (300 dpi) |
| `rl.shade(family, step)` | a darker or lighter step of a color, e.g. `rl.shade('teal', 'pale')` |
| `rl.cmap(name)` | a colormap in the lab colors (see below) |
| `rl.colorbar(mappable, ax, label)` | a slim color bar next to a panel |
| `rl.energy_levels(ax, energies)` | a free energy diagram: levels joined by dotted lines |
| `rl.halo(text)` | a white outline that keeps a text readable on a colored map |

## Maps, bars and error bars

- `rl.cmap('teal')` (or `'copper'`, `'plum'`, `'blue'`, `'amber'`, `'grey'`)
  goes from pale to dark in one color, for how much there is of something.
  It is the default for `imshow`, `contourf` and `pcolormesh`.
- `rl.cmap('copper_teal')` is for a change: copper below the reference,
  light grey at it, teal above. Use the same limit on both sides.
- The lightness changes evenly along every map. `'_r'` reverses a map; the
  maps are also registered as `'ringelab_teal'` and so on.
- `ax.errorbar(x, y, yerr, fmt='o-', label=...)` works with
  `rl.label_lines`: the name goes next to the line.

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
- **One font size.** 20 pt for a panel of 4.8 x 3.8 in, also for tick labels.
- **Two axes.** Only the left and the bottom axis; panels that share an axis
  draw it once.
- **Labels at the curves.** Use `rl.label_lines` and avoid legends where you
  can.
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

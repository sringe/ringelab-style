---
name: ringelab
description: House style of the RingeLab (Korea University) for scientific figures, slides, posters and manuscripts. Use it whenever you make, restyle or review a matplotlib figure, build or review a talk, beamer slides or a conference poster, or draft or polish a title, abstract or figure caption for a RingeLab member. It brings the lab's plotting module, color palette, beamer themes, slide and poster templates and university logo, and the lab's rules for writing, figures, talks and posters.
---

# RingeLab style

The RingeLab presentation guide in one folder: how the lab writes papers,
draws figures and builds talks and posters, and the files that make it easy.

## Four rules that hold for everything

1. **The message and the data come from the user.** Plot only the values
   you were given. Never invent numbers, curves, results or references. If
   you must make up data for an example, write "synthetic data" in the
   figure itself. Ask for the one message of a figure, slide or abstract
   when it is not clear.
2. **One color, one meaning.** A product, system or setting keeps its
   color in every figure and on every slide of a project. Color that
   carries no meaning is left out: the slide frame is grey.
3. **Less is more.** Three or four panels per figure, one message per
   slide, a few words instead of sentences, one font size.
4. **Look at what you made.** Run the script, compile the slides, render
   the result and look at it. Fix overlaps, overflow and clipped labels
   before you show it.

## Read the part you need

| Task | Read |
|---|---|
| a figure or plot in Python, restyling old figures, editing an SVG | [references/figures.md](references/figures.md) |
| slides, a talk, reviewing a deck | [references/slides.md](references/slides.md) |
| a conference poster | [references/posters.md](references/posters.md) |
| a title, an abstract, equations, references, a figure caption | [references/writing.md](references/writing.md) |

## Files in this skill

| File | Use |
|---|---|
| `assets/beamerthemeringelab.sty` | the beamer theme (`\usetheme{ringelab}`) |
| `assets/ringelab_template.tex` | a deck that shows every slide element; start a talk from it |
| `assets/beamerthemeringelabposter.sty` | the poster theme (`\usetheme{ringelabposter}`); needs the beamer theme next to it |
| `assets/ringelab_poster.tex` | an A0 poster; start a poster from it |
| `assets/logo/` | the university emblem as vector PDFs, read by the themes, and partner logos |
| `assets/figures/` | the example figures of the two templates (synthetic data) |
| `assets/ringelab.mplstyle` | the matplotlib style alone, if the module cannot be installed |
| `scripts/check_deck.py` | compiles a deck or poster, lists overfull boxes and renders every page as PNG |

## Palette

| Name | Base | Text on white | Use |
|---|---|---|---|
| copper | `#B97E62` | `#A0694F` | first data color |
| teal | `#5FA99D` | `#3F8275` | second data color |
| plum | `#7D5F7E` | `#7D5F7E` | third data color |
| blue | `#3D5FA8` | `#3D5FA8` | fourth data color, links |
| amber | `#C58A00` | `#9A6C00` | fifth data color, warnings |
| grey | `#5E5E5E` | `#393939` | frame, axes, secondary text |
| ink | `#393939` | | body text |

The order above is the color cycle. In LaTeX the colors are `rlcopper`,
`rlcoppertext`, `rlcopperdark`, `rlcopperlight`, `rlcopperpale` and so on;
in Python `rl.COPPER`, `rl.shade('copper', 'pale')`.

## When you are done

Say what you checked (compiled, rendered, looked at every page or panel)
and what the user still has to check: every number, label, unit and
reference. The user must be able to explain every line of a script and
every slide.

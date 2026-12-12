"""RingeLab figure style for matplotlib.

One import gives every figure of the lab the same look: the lab palette,
one font size, bold lines, large points with a white ring and only the left
and the bottom axis, in grey.

    import ringelab_style as rl

    rl.use()                                  # switch the style on
    fig, ax = rl.figure()                     # compact figure, nothing cut off
    colors = rl.color_dict(['C1', 'C2'])      # one fixed color per product
    ax.plot(U, j1, 'o-', color=colors['C1'], label='C$_1$')
    rl.label_lines(ax)                        # names next to the lines
    rl.save(fig, 'fig1')                      # fig1.pdf and fig1.png

The style alone also works without the helpers:

    plt.style.use('ringelab_style.ringelab')
"""
from importlib import resources as _resources
from pathlib import Path as _Path

import matplotlib.pyplot as _plt
import numpy as _np

from . import _maps
from ._labels import LineLabels, label_lines
from ._plots import colorbar, energy_levels, halo

__version__ = '0.3.0'

__all__ = [
    'use', 'figure', 'color_dict', 'label', 'label_lines', 'LineLabels',
    'panel_label', 'save', 'shade', 'cmap', 'colorbar', 'energy_levels',
    'halo',
    'STYLE', 'PALETTE', 'SHADES', 'PANEL_SIZE',
    'COPPER', 'TEAL', 'PLUM', 'BLUE', 'AMBER', 'GREY', 'INK', 'LINE', 'PANEL',
]

#: path of the style file, for plt.style.use(rl.STYLE)
STYLE = str(_resources.files(__name__) / 'ringelab.mplstyle')

# --- palette -----------------------------------------------------------------
COPPER = '#b97e62'
TEAL = '#5fa99d'
PLUM = '#7d5f7e'
BLUE = '#3d5fa8'
AMBER = '#c58a00'
GREY = '#5e5e5e'
INK = '#393939'      # text
LINE = '#e4e4e4'     # hairlines, inactive elements
PANEL = '#f3f3f3'    # grey backgrounds

#: the color cycle of the style, in this order
PALETTE = [COPPER, TEAL, PLUM, BLUE, AMBER, GREY]

#: five steps per color family: base (lines, fills), text (readable on white),
#: dark, light (tints) and pale (backgrounds)
SHADES = {
    'copper': dict(base=COPPER, text='#a0694f', dark='#8f5a41',
                   light='#d7b5a4', pale='#f8f1ec'),
    'teal':   dict(base=TEAL, text='#3f8275', dark='#2c5f56',
                   light='#a9d3cb', pale='#edf6f4'),
    'plum':   dict(base=PLUM, text='#7d5f7e', dark='#4b3350',
                   light='#cebdd0', pale='#f5eef5'),
    'blue':   dict(base=BLUE, text='#3d5fa8', dark='#2b4379',
                   light='#b5c2df', pale='#eef1f8'),
    'amber':  dict(base=AMBER, text='#9a6c00', dark='#7a5600',
                   light='#e9d29a', pale='#faf4e3'),
    'grey':   dict(base=GREY, text=INK, dark=INK,
                   light='#bdbdbd', pale=PANEL),
}

#: size of one panel in inches
PANEL_SIZE = (4.8, 3.8)

_maps.register(SHADES, PANEL)


def use():
    """Switch the lab style on for all figures that follow."""
    _plt.style.use(STYLE)
    _plt.rcParams['image.cmap'] = 'ringelab_teal'


def cmap(name='teal'):
    """A colormap in the lab colors.

    A color family ('teal', 'copper', 'plum', 'blue', 'amber', 'grey') gives
    a sequential map from pale to dark, for how much there is of something.
    'copper_teal' is the diverging map for values below and above a
    reference: copper below, light grey at the reference, teal above. The
    lightness changes evenly along every map. Add '_r' to reverse a map.
    The maps are also registered by name, e.g. ``cmap='ringelab_teal'``.
    """
    try:
        return _plt.colormaps[f'ringelab_{name}']
    except KeyError:
        raise ValueError(
            f'unknown colormap {name!r}: use one of {", ".join(SHADES)} or '
            'copper_teal, with _r to reverse it') from None


def shade(family, step='base'):
    """Return one step of a color family, e.g. ``shade('teal', 'pale')``.

    Families: copper, teal, plum, blue, amber, grey.
    Steps: base, text, dark, light, pale.
    """
    try:
        return SHADES[family][step]
    except KeyError:
        raise ValueError(
            f'unknown color {family!r}/{step!r}: families are '
            f'{", ".join(SHADES)}; steps are base, text, dark, light, pale'
        ) from None


def color_dict(names, colors=None):
    """Give every name its own fixed color: one color, one meaning.

    Make the dictionary once per project and use it in every figure, so that
    a product, system or setting keeps its color throughout the manuscript.

    >>> color_dict(['C1', 'C2'])
    {'C1': '#b97e62', 'C2': '#5fa99d'}
    """
    names = list(names)
    colors = list(PALETTE if colors is None else colors)
    if len(set(names)) != len(names):
        raise ValueError('every name can appear only once')
    if len(names) > len(colors):
        raise ValueError(
            f'{len(names)} names but only {len(colors)} colors. A figure '
            'with that many curves is hard to read: show fewer of them, or '
            'pass your own list of colors.')
    return dict(zip(names, colors))


def figure(nrows=1, ncols=1, panel=PANEL_SIZE, **kwargs):
    """Make a figure with ``nrows`` x ``ncols`` panels of the lab size.

    Returns ``fig, ax`` like ``plt.subplots``. The layout is fitted to the
    labels automatically, so nothing is cut off. Extra keyword arguments go
    to ``plt.subplots``. With ``sharey=True`` or ``sharey='row'`` the shared
    y axis is drawn once per row, at the left.
    """
    kwargs.setdefault('figsize', (ncols * panel[0], nrows * panel[1]))
    kwargs.setdefault('layout', 'constrained')
    fig, axes = _plt.subplots(nrows, ncols, **kwargs)
    if kwargs.get('sharey') in (True, 'all', 'row'):
        for ax in _np.ravel(axes):
            if ax.get_subplotspec().colspan.start > 0:
                ax.spines['left'].set_visible(False)
                ax.tick_params(axis='y', which='both', left=False)
    return fig, axes


def label(ax, text, xy, color=None, offset=(8, 14), ha='left', va='bottom',
          **kwargs):
    """Write one bold label next to a curve, at a place you choose.

    ``label_lines`` does this for all lines at once and finds the places.
    ``xy`` is a point of the curve in data coordinates; ``offset`` moves the
    label away from it, in points. Use the color of the curve.
    """
    kwargs.setdefault('fontweight', 'bold')
    return ax.annotate(text, xy=xy, xytext=offset, textcoords='offset points',
                       ha=ha, va=va, color=color, **kwargs)


def panel_label(ax, letter, offset=(-62, 6), **kwargs):
    """Write the bold panel letter (a, b, c, ...) above the top left corner.

    ``offset`` is measured in points from the top left corner of the axes.
    """
    kwargs.setdefault('fontweight', 'bold')
    return ax.annotate(letter, xy=(0, 1), xycoords='axes fraction',
                       xytext=offset, textcoords='offset points',
                       ha='left', va='bottom', **kwargs)


def save(fig, name, formats=('pdf', 'png'), dpi=300):
    """Save ``name.pdf`` (editable in Inkscape) and ``name.png`` (300 dpi).

    Returns the list of files written.
    """
    base = _Path(name)
    if base.suffix.lstrip('.') in ('pdf', 'png', 'svg'):
        base = base.with_suffix('')
    files = []
    for fmt in formats:
        path = base.parent / f'{base.name}.{fmt}'
        fig.savefig(path, dpi=dpi)
        files.append(path)
    return files

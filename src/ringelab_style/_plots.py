"""Helpers for plot types beyond lines and points."""
import numpy as np
from matplotlib import patheffects


def colorbar(mappable, ax, label=None, **kwargs):
    """A slim color bar next to ``ax``.

    ``mappable`` is what ``contourf``, ``pcolormesh`` or ``imshow`` returned.
    Further keyword arguments (``ticks``, ``extend``, ...) go to
    ``fig.colorbar``.
    """
    kwargs.setdefault('pad', 0.03)
    kwargs.setdefault('aspect', 16)
    bar = ax.figure.colorbar(mappable, ax=ax, label=label, **kwargs)
    bar.ax.tick_params(length=5)
    return bar


def energy_levels(ax, energies, color=None, label=None, width=0.56):
    """Draw a free energy diagram: one level per state, joined by dots.

    State ``k`` sits at x = k, so the states can be named with
    ``ax.set_xticks(range(n), names)``. ``label`` is written at the last
    level, in the color of the levels. Returns the dotted connecting line.
    """
    energies = np.asarray(energies, dtype=float)
    x = np.arange(len(energies))
    ends = np.column_stack([x - width / 2, x + width / 2]).ravel()
    line, = ax.plot(ends, np.repeat(energies, 2), color=color, lw=2.2,
                    dashes=(0.6, 1.8), dash_capstyle='round')
    color = line.get_color()
    for xi, e in zip(x, energies):
        ax.plot([xi - width / 2, xi + width / 2], [e, e], color=color,
                lw=5.5, solid_capstyle='butt')
    if label is not None:
        ax.annotate(label, (x[-1] + width / 2, energies[-1]), xytext=(8, 0),
                    textcoords='offset points', va='center_baseline',
                    color=color, fontweight='bold')
    return line


def halo(text, width=3.5, color='white'):
    """Give a text a white outline, so that it stays readable on color."""
    text.set_path_effects([patheffects.withStroke(linewidth=width,
                                                  foreground=color)])
    return text

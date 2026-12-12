"""Colormaps in the lab colors."""
import numpy as np
from matplotlib import colormaps
from matplotlib.colors import LinearSegmentedColormap, to_rgb


def _lightness(color):
    """CIE L* of a color: 0 is black, 100 is white."""
    rgb = np.array(to_rgb(color))
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    y = lin @ [0.2126, 0.7152, 0.0722]
    return 116 * np.cbrt(y) - 16 if y > 0.008856 else 903.3 * y


def _ramp(steps):
    """The steps of one color family from pale to dark, without repeats."""
    colors = [steps[s] for s in ('pale', 'light', 'base', 'text', 'dark')]
    return [c for i, c in enumerate(colors) if c not in colors[:i]]


def _darken_to(colors, lightness):
    """Lighten the first (darkest) color of a ramp to this lightness."""
    if _lightness(colors[0]) >= lightness:
        return list(colors)
    dark, nxt = np.array(to_rgb(colors[0])), np.array(to_rgb(colors[1]))
    lo, hi = 0.0, 1.0
    for _ in range(30):
        mix = (lo + hi) / 2
        if _lightness(dark + mix * (nxt - dark)) < lightness:
            lo = mix
        else:
            hi = mix
    return [tuple(dark + hi * (nxt - dark))] + list(colors[1:])


def make(name, shades, neutral):
    """Build the colormap ``ringelab_<name>``; see ``rl.cmap``."""
    if name in shades:
        colors = _ramp(shades[name])
        light = np.array([_lightness(c) for c in colors])
        where = (light[0] - light) / (light[0] - light[-1])
    elif name == 'copper_teal':
        low = _ramp(shades['copper'])[::-1][:-1]
        high = _ramp(shades['teal'])[1:]
        # both ends equally dark, so that neither side looks more important
        end = max(_lightness(low[0]), _lightness(high[-1]))
        low, high = _darken_to(low, end), _darken_to(high[::-1], end)[::-1]
        colors = low + [neutral] + high
        light = np.array([_lightness(c) for c in colors])
        k, mid = len(low), light[len(low)]
        where = np.concatenate([0.5 * (light[:k] - end) / (mid - end), [0.5],
                                1 - 0.5 * (light[k + 1:] - end) / (mid - end)])
    else:
        raise ValueError(f'unknown colormap {name!r}: use one of '
                         f'{", ".join(shades)} or copper_teal')
    where = np.clip(where, 0, 1)
    where[0], where[-1] = 0, 1
    return LinearSegmentedColormap.from_list(f'ringelab_{name}',
                                             list(zip(where, colors)))


def register(shades, neutral):
    """Register all lab colormaps with matplotlib, once."""
    for name in list(shades) + ['copper_teal']:
        cmap = make(name, shades, neutral)
        if cmap.name not in colormaps:
            colormaps.register(cmap)
            colormaps.register(cmap.reversed())

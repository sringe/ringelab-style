"""Automatic labels next to the lines of a plot, instead of a legend."""
import re

import numpy as np
from matplotlib import rcParams
from matplotlib.artist import Artist
from matplotlib.collections import LineCollection, PathCollection
from matplotlib.container import ErrorbarContainer
from matplotlib.font_manager import FontProperties
from matplotlib.text import Annotation, Text
from matplotlib.transforms import Bbox, IdentityTransform

_MATH = re.compile(r'(\$[^$]*\$)')
PLACES = ('curve', 'along', 'beside', 'end', 'legend')


def label_lines(ax, where='curve', lines=None, side='auto', **kwargs):
    """Label the lines of ``ax`` with the names given as ``label=`` in plot.

    where
        'curve'   next to each line, where there is room; the text follows
                  the bends of the line (the default)
        'along'   next to the line and parallel to it, as one straight text
        'beside'  next to the line, horizontal
        'end'     at the right end of each line; labels that would collide
                  are moved apart
        'legend'  a legend without a box, with the text in the line colors;
                  it moves outside the frame if it would cover a line
    lines
        the lines to label; by default all lines that have a label
    side
        for 'curve', 'along' and 'beside': 'above', 'below' or 'auto'

    Labels keep clear of the other lines, of all points, of the frame and of
    each other. Where a line is too steep for readable text the label is set
    horizontally, and a line without room next to it gets its label at the
    end. The places are worked out when the figure is drawn, so the labels
    follow later changes of the limits, the size or the layout.

    In a PDF or SVG a curved label is one text object per letter; on a
    straight stretch, and with 'along', 'beside' and 'end', it is one text
    object that is easy to edit in Inkscape.

    Further keyword arguments (``fontsize``, ``fontweight``, ...) go to the
    text. Returns the labels as one artist with the list ``.texts`` (for
    'legend', the legend); ``.remove()`` takes them off again.
    """
    if where not in PLACES:
        raise ValueError(f'where must be one of {", ".join(PLACES)}')
    if side not in ('auto', 'above', 'below'):
        raise ValueError("side must be 'auto', 'above' or 'below'")
    if lines is None:
        _name_errorbars(ax)
        lines = [ln for ln in ax.get_lines()
                 if ln.get_visible() and not ln.get_label().startswith('_')]
    kwargs.setdefault('fontweight', 'bold')
    if where == 'legend':
        return _legend(ax, lines, kwargs)
    figure = ax.figure.figure
    figure.draw_without_rendering()          # let the layout settle first
    labels = LineLabels(ax, where, lines, side, kwargs)
    ax.add_artist(labels)
    labels.set_clip_on(False)
    figure.draw_without_rendering()          # place the labels right away
    return labels


def _name_errorbars(ax):
    """Give the line of ``ax.errorbar(..., label=...)`` the name of the set.

    matplotlib keeps the name on the error bar container, not on the line.
    """
    for bars in ax.containers:
        if not isinstance(bars, ErrorbarContainer):
            continue
        line, name = bars.lines[0], bars.get_label()
        if (line is not None and not name.startswith('_')
                and line.get_label().startswith('_')):
            line.set_label(name)
            bars.set_label('_' + name)      # keep a legend from listing it twice


class LineLabels(Artist):
    """The labels of the lines of one axes; made by ``label_lines``.

    ``texts`` holds the text objects. They are placed again whenever the
    figure is drawn and something has changed.
    """

    def __init__(self, ax, where, lines, side, kwargs):
        super().__init__()
        self._ax, self._where, self._lines = ax, where, list(lines)
        self._side, self._kwargs = side, dict(kwargs)
        self._seen = None
        self.texts = []
        self.set_zorder(max([ln.get_zorder() for ln in self._lines] + [2]) + 1)

    def _state(self, renderer):
        """Everything the places depend on, to notice when it changes."""
        ax = self._ax
        state = [ax.figure.dpi, ax.get_xscale(), ax.get_yscale(),
                 *ax.get_xlim(), *ax.get_ylim(),
                 *np.round(ax.get_window_extent(renderer).bounds, 2)]
        for line in ax.get_lines():
            state += [id(line), line.get_visible(), line.get_label(),
                      line.get_linewidth(), line.get_markersize(),
                      hash(np.asarray(line.get_xydata()).tobytes())]
        for dots in ax.collections:
            if isinstance(dots, PathCollection):
                state.append(hash(np.ma.filled(np.ma.asarray(
                    dots.get_offsets(), dtype=float), np.nan).tobytes()))
            elif isinstance(dots, LineCollection):
                state += [id(dots), len(dots.get_segments())]
        return state

    def _update(self, renderer):
        state = self._state(renderer)
        if state == self._seen:
            return
        geometry = _Geometry(self._ax, renderer, self._kwargs)
        lines = [ln for ln in self._lines
                 if ln.get_visible() and ln.axes is self._ax]
        self.texts = _place(geometry, self._where, lines, self._side,
                            self._kwargs)
        self._seen = state

    def get_window_extent(self, renderer=None):
        boxes = self._boxes(renderer, [True, False])
        return Bbox.union(boxes) if boxes else Bbox.null()

    def get_tightbbox(self, renderer=None):
        # only labels outside the frame ask the layout for room
        boxes = self._boxes(renderer, [True])
        return Bbox.union(boxes) if boxes else None

    def _boxes(self, renderer, in_layout):
        if renderer is None:
            renderer = _renderer(self._ax.figure)
        if not self.get_visible():
            return []
        self._update(renderer)
        return [text.get_window_extent(renderer) for text in self.texts
                if text.get_in_layout() in in_layout]

    def draw(self, renderer):
        if not self.get_visible():
            return
        self._update(renderer)
        for text in self.texts:
            text.draw(renderer)
        self.stale = False


def _place(geometry, where, lines, side, kwargs):
    if where == 'end':
        return _label_ends(geometry, lines, kwargs)
    texts, placed, no_room = [], [], []
    for line in lines:
        made = _label_along(geometry, line, placed, side, where, kwargs)
        if made is None and where != 'beside':   # too steep or too bent
            made = _label_along(geometry, line, placed, side, 'beside', kwargs)
        if made is None:
            no_room.append(line)
        else:
            texts.extend(made)
    return texts + _label_ends(geometry, no_room, kwargs)


# --- helpers -----------------------------------------------------------------
def _renderer(fig):
    get = getattr(fig.canvas, 'get_renderer', None)
    return get() if get else fig._get_renderer()


def _font(kwargs):
    return FontProperties(
        size=kwargs.get('fontsize', kwargs.get('size', rcParams['font.size'])),
        weight=kwargs.get('fontweight', kwargs.get('weight', 'bold')))


def _tokens(text):
    """Split a label into the pieces that are set one by one along a curve:
    single characters, and each $...$ group as a whole."""
    if text.count('$') % 2:
        return [text]
    pieces = []
    for part in _MATH.split(text):
        if part.startswith('$'):
            pieces.append(part)
        else:
            pieces.extend(part)
    return pieces


def _has_line(line):
    return line.get_linestyle() not in ('None', 'none', ' ', '')


def _has_points(line):
    return line.get_marker() not in ('None', 'none', None, ' ', '')


class _Path:
    """A line in display pixels, resampled in even steps along its length."""

    def __init__(self, points, step, smooth):
        seg = np.hypot(*np.diff(points, axis=0).T)
        length = np.concatenate([[0], np.cumsum(seg)])
        self.length = length[-1]
        n = int(min(max(np.ceil(self.length / step), 2), 4000)) + 1
        self.s = np.linspace(0, self.length, n)
        self.xy = np.column_stack(
            [np.interp(self.s, length, points[:, k]) for k in (0, 1)])
        self.real = self.xy                  # the line as it is drawn
        self.dev = np.zeros(n)               # real line minus xy, along normal
        self._smooth = smooth
        self._directions()

    def _directions(self):
        # direction of the line, averaged over +-smooth to round off corners
        i = np.arange(len(self.xy))
        m = max(int(round(self._smooth * (len(i) - 1) / self.length)), 1)
        chord = (self.xy[np.minimum(i + m, len(i) - 1)]
                 - self.xy[np.maximum(i - m, 0)])
        norm = np.hypot(chord[:, 0], chord[:, 1])
        norm[norm == 0] = 1
        self.tangent = chord / norm[:, None]
        self.normal = np.column_stack([-self.tangent[:, 1], self.tangent[:, 0]])

    def smoothed(self, window):
        """The same line with wiggles shorter than ``window`` ironed out, so
        that text can follow noisy data calmly."""
        n = len(self.s)
        length, xy = self.length, self.xy
        for _ in range(5):
            # noise makes the drawn line much longer than the smooth one:
            # choose the window by the length of the smoothed line
            k = int(min(round(window / 2 * (n - 1) / length), (n - 1) // 2))
            if k < 1:
                break
            kernel = np.hanning(2 * k + 3)[1:-1]
            kernel /= kernel.sum()
            xy = np.column_stack([
                np.convolve(np.pad(self.xy[:, c], k, mode='reflect',
                                   reflect_type='odd'), kernel, mode='valid')
                for c in (0, 1)])
            shorter = np.hypot(*np.diff(xy, axis=0).T).sum()
            if shorter > 0.9 * length:
                break
            length = shorter
        other = object.__new__(_Path)
        # what is left of the noise must not tilt single letters: measure
        # the direction over a longer stretch
        other.xy, other.real, other._smooth = xy, self.real, window / 2
        step = np.maximum(np.hypot(*np.diff(xy, axis=0).T), 1e-9)
        other.s = np.concatenate([[0], np.cumsum(step)])
        other.length = other.s[-1]
        other._directions()
        other.dev = ((self.real - xy) * other.normal).sum(axis=1)
        return other

    def at(self, s):
        return np.column_stack([np.interp(s, self.s, self.xy[:, 0]),
                                np.interp(s, self.s, self.xy[:, 1])])

    def direction(self, s):
        t = np.column_stack([np.interp(s, self.s, self.tangent[:, 0]),
                             np.interp(s, self.s, self.tangent[:, 1])])
        norm = np.hypot(t[:, 0], t[:, 1])
        norm[norm == 0] = 1
        return t / norm[:, None]

    def reversed(self):
        other = object.__new__(_Path)
        other.length, other._smooth = self.length, self._smooth
        other.s = (self.s[-1] - self.s)[::-1]
        other.xy = self.xy[::-1]
        other.real = self.real[::-1]
        other.tangent = -self.tangent[::-1]
        other.normal = -self.normal[::-1]
        other.dev = -self.dev[::-1]
        return other


class _Geometry:
    """Sizes and paths in display pixels for one axes."""

    def __init__(self, ax, renderer, kwargs):
        self.ax = ax
        self.renderer = renderer
        self.px = ax.figure.dpi / 72                 # pixels per point
        self.box = ax.get_window_extent(renderer)
        self.fontsize = _font(kwargs).get_size_in_points()
        self.unit = self.fontsize * self.px          # font size in pixels
        self._probe = Text(0, 0, '', **kwargs)   # measures text, never drawn
        self._probe.set_figure(ax.figure)
        self._anchor = 0.0
        self._base = self._extent('xx').width

    def _extent(self, text):
        self._probe.set_text(text)
        return self._probe.get_window_extent(self.renderer)

    def width(self, piece):
        """Advance width of a piece of text, in pixels."""
        return self._extent(f'x{piece}x').width - self._base

    def rise(self, text):
        """How far the text reaches above and below its baseline, in pixels."""
        box = self._extent(text)
        return box.y1 - self._anchor, self._anchor - box.y0

    def points(self, line):
        """Display coordinates of the data points of a line, left to right."""
        data = np.asarray(line.get_xydata(), dtype=float)
        data = data[np.isfinite(data).all(axis=1)]
        if not len(data):
            return np.empty((0, 2))
        points = line.get_transform().transform(data)
        points = points[np.isfinite(points).all(axis=1)]
        if len(points) > 1 and points[-1, 0] < points[0, 0]:
            points = points[::-1]
        return points

    def path(self, line, step=1.5):
        points = self.points(line)
        if len(points) > 1:
            steps = np.hypot(*np.diff(points, axis=0).T)
            points = points[np.concatenate([[True], steps > 1e-9])]
        if len(points) < 2:
            return None
        return _Path(points, step * self.px, 0.3 * self.unit)

    def to_data(self, point):
        return self.ax.transData.inverted().transform(point)

    def inside(self, points, margin=0.0):
        return ((points[:, 0] >= self.box.x0 + margin)
                & (points[:, 0] <= self.box.x1 - margin)
                & (points[:, 1] >= self.box.y0 + margin)
                & (points[:, 1] <= self.box.y1 - margin))

    def radius(self, line):
        """Half the width of a line, and the radius of its points, in px."""
        half = line.get_linewidth() / 2 if _has_line(line) else 0.0
        dot = (line.get_markersize() / 2 + line.get_markeredgewidth()
               if _has_points(line) else half)
        return half * self.px, dot * self.px

    def obstacles(self, skip=None):
        """Everything a label should stay away from: the other lines and all
        points. Returns positions and how far each reaches, in pixels."""
        where, reach = [], []
        for line in self.ax.get_lines():
            if not line.get_visible():
                continue
            half, dot = self.radius(line)
            if line is not skip and _has_line(line):
                path = self.path(line)
                if path is not None:
                    where.append(path.xy)
                    reach.append(np.full(len(path.xy), half))
            if _has_points(line):
                points = self.points(line)
                where.append(points)
                reach.append(np.full(len(points), dot))
        for bars in self.ax.collections:     # error bars and other line sets
            if not (isinstance(bars, LineCollection) and bars.get_visible()):
                continue
            half = np.max(bars.get_linewidth(), initial=0.0) / 2 * self.px
            for segment in bars.get_segments():
                points = bars.get_transform().transform(segment)
                points = points[np.isfinite(points).all(axis=1)]
                if len(points) > 1 and np.ptp(points, axis=0).max() > 1e-9:
                    xy = _Path(points, 1.5 * self.px, 0.3 * self.unit).xy
                    where.append(xy)
                    reach.append(np.full(len(xy), half))
        for dots in self.ax.collections:     # scatter plots
            if not (isinstance(dots, PathCollection) and dots.get_visible()):
                continue
            offsets = np.ma.filled(np.ma.asarray(dots.get_offsets(),
                                                 dtype=float), np.nan)
            if not len(offsets) or not len(dots.get_sizes()):
                continue
            points = dots.get_offset_transform().transform(offsets)
            size = np.sqrt(np.resize(dots.get_sizes(), len(points))) / 2
            keep = np.isfinite(points).all(axis=1)
            where.append(points[keep])
            reach.append(size[keep] * self.px)
        if not where:
            return np.empty((0, 2)), np.empty(0)
        return np.vstack(where), np.concatenate(reach)


def _box_clearance(box, where, reach):
    """Smallest distance between a (turned) rectangle and obstacles."""
    centre, tangent, normal, half_width, half_height = box
    if not len(where):
        return np.inf
    rel = where - centre
    dx = np.maximum(np.abs(rel @ tangent) - half_width, 0)
    dy = np.maximum(np.abs(rel @ normal) - half_height, 0)
    return (np.hypot(dx, dy) - reach).min()


def _clearance(samples, where, reach):
    """Smallest distance between sample points and a set of obstacles."""
    if not len(where):
        return np.inf
    d = np.hypot(samples[:, None, 0] - where[None, :, 0],
                 samples[:, None, 1] - where[None, :, 1]) - reach
    return d.min()


def _annotate(geometry, text, point, offset, line, kwargs, **more):
    """Text anchored at a data point, shifted by ``offset`` pixels."""
    options = dict(color=line.get_color(), annotation_clip=False)
    options.update(kwargs)
    options.update(more)
    ax = geometry.ax
    note = Annotation(
        text, xy=geometry.to_data(point), textcoords='offset points',
        xytext=(offset[0] / geometry.px, offset[1] / geometry.px), **options)
    note.set_transform(IdentityTransform())
    note.axes = ax                           # drawn by LineLabels, not by ax
    note.set_figure(ax.figure)
    return note


# --- legend ------------------------------------------------------------------
def _legend(ax, lines, kwargs):
    options = dict(handles=lines, frameon=False, labelcolor='linecolor',
                   handlelength=1.1, handletextpad=0.5, prop=_font(kwargs))
    legend = ax.legend(loc='best', **options)
    fig = ax.figure
    fig.draw_without_rendering()
    renderer = _renderer(fig)
    where, reach = _Geometry(ax, renderer, kwargs).obstacles()
    box = legend.get_window_extent(renderer)
    covered = ((where[:, 0] + reach > box.x0) & (where[:, 0] - reach < box.x1)
               & (where[:, 1] + reach > box.y0) & (where[:, 1] - reach < box.y1))
    if covered.any():                     # no free corner: go outside the frame
        legend.remove()
        legend = ax.legend(loc='upper left', bbox_to_anchor=(1.0, 1.0),
                           borderaxespad=0.2, **options)
    return legend


# --- labels at the right end -------------------------------------------------
def _label_ends(geometry, lines, kwargs):
    ends = []
    for line in lines:
        path = geometry.path(line)
        points = geometry.points(line) if path is None else path.xy
        visible = points[geometry.inside(points, margin=-1.0)]
        if len(visible):
            ends.append((line, visible[np.argmax(visible[:, 0])]))
    if not ends:
        return []
    unit = geometry.unit
    # move labels apart that would sit on top of each other
    order = np.argsort([end[1] for _, end in ends])
    gap = 1.15 * unit
    target = np.array([ends[i][1][1] for i in order], dtype=float)
    shown = target.copy()
    for _ in range(200):
        moved = False
        for a in range(len(shown) - 1):
            lack = gap - (shown[a + 1] - shown[a])
            if lack > 1e-6:
                shown[a] -= lack / 2
                shown[a + 1] += lack / 2
                moved = True
        if not moved:
            break
    # ... and keep the stack beside the frame
    low, high = geometry.box.y0 + 0.4 * unit, geometry.box.y1 - 0.4 * unit
    if gap * (len(shown) - 1) <= high - low:
        shown[0] = max(shown[0], low)
        for a in range(1, len(shown)):
            shown[a] = max(shown[a], shown[a - 1] + gap)
        shown[-1] = min(shown[-1], high)
        for a in range(len(shown) - 2, -1, -1):
            shown[a] = min(shown[a], shown[a + 1] - gap)
    texts = []
    for k, i in enumerate(order):
        line, end = ends[i]
        _, dot = geometry.radius(line)
        shift = dot + 0.3 * unit
        room = geometry.box.x1 - end[0]
        if shift + geometry.width(line.get_label()) > room - 0.2 * unit:
            # not enough room inside the frame: start just outside of it
            shift = max(shift, room + 0.35 * unit)
        texts.append(_annotate(
            geometry, line.get_label(), end, (shift, shown[k] - target[k]),
            line, kwargs, ha='left', va='center_baseline'))
    return texts


# --- labels along the line ---------------------------------------------------
def _label_along(geometry, line, placed, side, where, kwargs):
    """Find the best place for a label next to ``line`` and write it there.

    Returns the text objects, or None if there is no place without a
    collision. ``placed`` collects the labels set so far.
    """
    path = geometry.path(line)
    if path is None:
        return None
    curved, flat = where == 'curve', where == 'beside'
    unit = geometry.unit
    text = line.get_label()
    pieces = _tokens(text) if curved else [text]
    widths = np.array([geometry.width(piece) for piece in pieces])
    total = widths.sum()
    if total + 0.8 * unit > path.length:
        return None
    up, down = geometry.rise(text)
    middle = (up - down) / 2                 # middle of the text above baseline
    thick = (up + down) / 2                  # half the height of the text
    half, _ = geometry.radius(line)
    gap = half + 0.3 * unit                  # line centre to the text edge
    # baseline of the text, measured from the line
    base = {'above': gap + down, 'below': -(gap + up)}

    blocks, reach = geometry.obstacles(skip=line)
    if placed:
        blocks = np.vstack([blocks] + [p[0] for p in placed])
        reach = np.concatenate([reach] + [np.full(len(p[0]), p[1]) for p in placed])
    sides = ('above', 'below') if side == 'auto' else (side,)
    n = int(max(np.ceil(total / max(thick, 1.0)), 4)) + 1
    along = np.linspace(-total / 2, total / 2, n)
    starts = np.concatenate([[0], np.cumsum(widths)[:-1]]) + widths / 2 - total / 2

    best = None
    paths = [path]
    if not flat and (np.diff(path.xy[:, 0]) < 0).any():   # also runs left
        paths.append(path.reversed())
    if curved:                               # follow the line, not its noise
        calm = [q.smoothed(2 * unit) for q in paths]
        if calm[0].length < path.length / 1.15:
            # noisy data: follow only the trend, over about the text length
            calm = [q.smoothed(max(2 * unit, total)) for q in paths]
        paths = calm
    for q in paths:
        for name in sides:
            if curved:
                # the baseline runs parallel to the line; letters are set at
                # even spacing along the baseline, not along the line
                run = q.xy + base[name] * q.normal
                step = np.diff(run, axis=0)
                pace = np.hypot(*np.diff(q.xy, axis=0).T)
                pace[pace == 0] = 1
                stretch = (step * q.tangent[:-1]).sum(axis=1) / pace
                ruler = np.concatenate([[0], np.cumsum(np.hypot(*step.T))])
            else:
                ruler = q.s
            centres = np.arange(total / 2 + 0.4 * unit,
                                ruler[-1] - total / 2 - 0.4 * unit,
                                max(2.0 * geometry.px, ruler[-1] / 150))
            for centre in centres:
                s = np.interp(centre + along, ruler, q.s)
                if curved:
                    i0, i1 = np.searchsorted(q.s, [s[0], s[-1]])
                    if stretch[max(i0 - 1, 0):i1 + 1].min() < 0.7:
                        continue             # bend too tight: letters collide
                    tangent = q.direction(s)
                    normal = np.column_stack([-tangent[:, 1], tangent[:, 0]])
                    angle = np.degrees(np.arctan2(tangent[:, 1], tangent[:, 0]))
                    if (np.abs(angle) > 75).any() or np.abs(angle).mean() > 50:
                        continue             # too steep to read
                    # clear the line as drawn, which wiggles around q
                    wiggle = q.dev[max(i0 - 1, 0):i1 + 1]
                    lift = (max(wiggle.max(), 0) if name == 'above'
                            else min(wiggle.min(), 0)) + base[name]
                    samples = q.at(s) + (lift + middle) * normal
                    steep = np.abs(angle).mean()
                    bend = np.ptp(angle) + abs(lift - base[name]) / unit * 30
                    if not geometry.inside(samples, thick + 0.25 * unit).all():
                        continue
                    free = _clearance(samples, blocks, reach) - thick
                    # the rest of the line itself (loops, sharp turns)
                    far = (np.abs(q.s - (s[0] + s[-1]) / 2)
                           > (s[-1] - s[0]) / 2 + thick)
                    if far.any() and (_clearance(samples, q.real[far], half)
                                      - thick < 0.15 * unit):
                        continue
                    anchor, on_line = lift, None
                else:
                    if flat:
                        tangent = np.array([1.0, 0.0])
                    else:
                        a, b = q.at(np.array([s[0], s[-1]]))
                        chord = b - a
                        norm = np.hypot(*chord)
                        if norm < 0.5 * total or chord[0] / norm < 0.5:
                            continue         # folded back, or too steep to read
                        tangent = chord / norm
                    normal = np.array([-tangent[1], tangent[0]])
                    centre_s = np.interp(centre, ruler, q.s)
                    on_line = q.at(np.array([centre_s]))[0]
                    # push the text out until it clears its own line
                    far = (np.abs((q.xy - on_line) @ tangent)
                           > total / 2 + half + 0.25 * unit)
                    here = min(np.searchsorted(q.s, centre_s), len(far) - 1)
                    before = np.flatnonzero(far[:here])
                    after = np.flatnonzero(far[here:])
                    lo = before[-1] + 1 if len(before) else 0
                    hi = here + after[0] if len(after) else len(far)
                    local = (q.xy[lo:hi] - on_line) @ normal
                    if not len(local):
                        continue
                    edge = local.max() if name == 'above' else local.min()
                    anchor = on_line + (edge + base[name]) * normal
                    middle_xy = anchor + middle * normal
                    box = (middle_xy, tangent, normal, total / 2, thick)
                    corners = middle_xy + np.array(
                        [i * total / 2 * tangent + j * thick * normal
                         for i in (-1, 1) for j in (-1, 1)])
                    if not geometry.inside(corners, 0.25 * unit).all():
                        continue
                    if _box_clearance(box, q.xy, half) < 0.15 * unit:
                        continue             # the line itself comes back
                    free = _box_clearance(box, blocks, reach)
                    samples = middle_xy + np.outer(along, tangent)
                    steep = abs(np.degrees(np.arctan2(tangent[1], tangent[0])))
                    # a straight text drifts away from a bent line: count
                    # that more than a gentle bend under curved text
                    bend = np.ptp(local) / unit * 90
                    # ... and it must not sit closer to another line than
                    # to its own
                    own = np.abs(edge - local).mean() + gap
                    bend += 220 * min(own / max(free, 1e-9), 1.0)
                if free < 0.15 * unit:
                    continue
                middle_of_line = abs(centre / ruler[-1] - 0.5) * 2
                # enough room counts, more room does not: after that a flat,
                # straight stretch near the middle of the line is preferred
                score = (min(free / unit, 0.6) - steep / 90 - 0.4 * bend / 90
                         - 0.3 * middle_of_line + (0.05 if name == 'above' else 0))
                if best is None or score > best[0]:
                    best = (score, q, name, centre, ruler, samples, anchor,
                            on_line)
    if best is None:
        return None
    _, q, name, centre, ruler, samples, anchor, on_line = best
    placed.append((samples, thick))

    texts = []
    if curved:
        s = np.interp(centre + starts, ruler, q.s)
        tangent = q.direction(s)
        turn = np.degrees(np.arctan2(tangent[:, 1], tangent[:, 0]))
        if np.ptp(turn) < 2.0:               # straight here: one piece of text
            pieces, s = [text], np.interp([centre], ruler, q.s)
            tangent = tangent.mean(axis=0, keepdims=True)
            turn = np.degrees(np.arctan2(tangent[:, 1], tangent[:, 0]))
        normal = np.column_stack([-tangent[:, 1], tangent[:, 0]])
        on_line = q.at(s)
        for k, piece in enumerate(pieces):
            if piece.isspace():
                continue
            texts.append(_annotate(
                geometry, piece, on_line[k], anchor * normal[k], line,
                kwargs, ha='center', va='baseline', rotation_mode='anchor',
                rotation=turn[k]))
    else:
        tangent = samples[-1] - samples[0]
        texts.append(_annotate(
            geometry, text, on_line, anchor - on_line, line, kwargs,
            ha='center', va='baseline', rotation_mode='anchor',
            rotation=np.degrees(np.arctan2(tangent[1], tangent[0]))))
    for item in texts:
        item.set_in_layout(False)
    return texts

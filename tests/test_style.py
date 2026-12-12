import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pytest

import ringelab_style as rl


def test_style_sets_the_lab_look():
    rl.use()
    assert plt.rcParams['font.size'] == 20
    assert plt.rcParams['lines.linewidth'] == 4
    cycle = plt.rcParams['axes.prop_cycle'].by_key()['color']
    assert ['#' + c.lstrip('#') for c in cycle] == rl.PALETTE


def test_style_loads_by_name():
    plt.style.use('ringelab_style.ringelab')
    assert plt.rcParams['lines.markersize'] == 15


def test_color_dict_keeps_one_color_per_name():
    assert rl.color_dict(['C1', 'C2']) == {'C1': rl.COPPER, 'C2': rl.TEAL}
    with pytest.raises(ValueError):
        rl.color_dict(['a', 'a'])
    with pytest.raises(ValueError):
        rl.color_dict(range(7))


def test_shade():
    assert rl.shade('teal', 'pale') == '#edf6f4'
    with pytest.raises(ValueError):
        rl.shade('pink')


def test_figure_label_and_save(tmp_path):
    rl.use()
    fig, axes = rl.figure(1, 2)
    assert tuple(fig.get_size_inches()) == (9.6, 3.8)
    axes[0].plot([0, 1], [0, 1], 'o-')
    text = rl.label(axes[0], 'A', (0.5, 0.5), color=rl.COPPER)
    assert text.get_fontweight() == 'bold'
    rl.panel_label(axes[0], 'a')
    files = rl.save(fig, tmp_path / 'fig1')
    assert [f.name for f in files] == ['fig1.pdf', 'fig1.png']
    assert all(f.stat().st_size > 0 for f in files)
    plt.close(fig)



def _three_curves():
    import numpy as np
    rl.use()
    fig, ax = rl.figure(panel=(5.6, 4.5))    # room for all labels beside
    U = np.linspace(-1.6, -0.4, 80)
    ax.plot(U, 0.02 + 0.2 / (1 + np.exp(9 * (U + 1.25))), label='hydrogen')
    ax.plot(U, 0.19 * np.exp(-((U + 0.95) / 0.33) ** 2),
            label=r'C$_\mathbf{2}$ products')
    ax.plot(U, 0.12 / (1 + np.exp(-8 * (U + 0.75))), label='CO')
    ax.plot(U, 0 * U, color=rl.LINE)             # no label: stays unlabelled
    ax.set(xlim=(-1.6, -0.4), ylim=(0, 0.26))
    return fig, ax


def _clear_of_lines(fig, ax, texts):
    """True if no text box contains a piece of a line or leaves the frame."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    frame = ax.get_window_extent(renderer)
    for text in texts:
        box = text.get_window_extent(renderer)
        if not (frame.x0 < box.x0 and box.x1 < frame.x1
                and frame.y0 < box.y0 and box.y1 < frame.y1):
            return False
        for line in ax.get_lines():
            x, y = ax.transData.transform(line.get_xydata()).T
            if ((x > box.x0) & (x < box.x1) & (y > box.y0) & (y < box.y1)).any():
                return False
    return True


def test_label_lines_follows_the_curves_by_default():
    fig, ax = _three_curves()
    labels = rl.label_lines(ax)
    letters = [t.get_text() for t in labels.texts]
    assert ''.join(letters).count('hydrogen') == 1     # one text per letter
    turns = [t.get_rotation() for t in labels.texts[:8]]
    assert max(turns) - min(turns) > 5                 # the text bends
    assert all(t.get_fontweight() == 'bold' for t in labels.texts)
    assert labels.texts[0].get_color() == ax.get_lines()[0].get_color()
    assert _clear_of_lines(fig, ax, labels.texts)
    plt.close(fig)


@pytest.mark.parametrize('where', ['along', 'beside', 'end'])
def test_label_lines_writes_one_text_per_line(where):
    fig, ax = _three_curves()
    labels = rl.label_lines(ax, where)
    assert sorted(t.get_text() for t in labels.texts) == sorted(
        ['hydrogen', r'C$_\mathbf{2}$ products', 'CO'])
    if where == 'beside':                        # boxes of level text are tight
        assert all(t.get_rotation() == 0 for t in labels.texts)
        assert _clear_of_lines(fig, ax, labels.texts)
    if where == 'along':
        assert any(t.get_rotation() != 0 for t in labels.texts)
    plt.close(fig)


def test_label_lines_follow_later_changes():
    fig, ax = _three_curves()
    labels = rl.label_lines(ax, 'beside')
    before = [tuple(t.xy) for t in labels.texts]
    ax.set_xlim(-1.6, 0.4)                       # the curves move to the left
    fig.canvas.draw()
    assert [tuple(t.xy) for t in labels.texts] != before
    assert _clear_of_lines(fig, ax, labels.texts)
    labels.remove()
    assert labels not in ax.get_children()
    plt.close(fig)


def test_label_lines_on_noisy_and_steep_data():
    import numpy as np
    rl.use()
    rng = np.random.default_rng(1)
    fig, ax = rl.figure()
    t = np.linspace(0, 10, 400)
    ax.plot(t, 1 - np.exp(-t / 2) + 0.03 * rng.standard_normal(400),
            lw=2, label='measured')
    ax.plot([0.2, 0.4], [0, 1.1], label='steep')
    ax.set(xlim=(0, 10), ylim=(0, 1.2))
    labels = rl.label_lines(ax)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    word = [t for t in labels.texts if len(t.get_text()) == 1]
    assert ''.join(t.get_text() for t in word) == 'measured'
    left = [t.get_window_extent(renderer).x0 for t in word]
    assert left == sorted(left)                  # letters stay in order
    turns = [(t.get_rotation() + 180) % 360 - 180 for t in word]
    assert max(turns) - min(turns) < 40          # and do not tumble
    steep = [t for t in labels.texts if t.get_text() == 'steep']
    assert len(steep) == 1 and steep[0].get_rotation() == 0
    plt.close(fig)


def test_label_lines_legend_and_wrong_place():
    fig, ax = _three_curves()
    legend = rl.label_lines(ax, 'legend')
    assert [t.get_text() for t in legend.get_texts()][0] == 'hydrogen'
    with pytest.raises(ValueError):
        rl.label_lines(ax, 'somewhere')
    with pytest.raises(ValueError):
        rl.label_lines(ax, side='left')
    plt.close(fig)


def test_two_axes_and_shared_y_drawn_once():
    rl.use()
    fig, axes = rl.figure(2, 3, sharey='row')
    for ax in axes.ravel():
        assert not ax.spines['top'].get_visible()
        assert not ax.spines['right'].get_visible()
        assert ax.spines['bottom'].get_visible()
    assert axes[1, 0].spines['left'].get_visible()
    assert not axes[1, 2].spines['left'].get_visible()
    plt.close(fig)


def test_colormaps():
    import numpy as np
    from ringelab_style._maps import _lightness
    rl.use()
    assert plt.rcParams['image.cmap'] == 'ringelab_teal'
    for name in list(rl.SHADES) + ['copper_teal']:
        assert rl.cmap(name).name == f'ringelab_{name}'
        assert rl.cmap(name + '_r').name == f'ringelab_{name}_r'
    light = [_lightness(rl.cmap('teal')(x)[:3]) for x in np.linspace(0, 1, 11)]
    assert all(a > b for a, b in zip(light, light[1:]))   # pale to dark
    middle = rl.cmap('copper_teal')(0.5)[:3]
    assert np.allclose(middle, plt.matplotlib.colors.to_rgb(rl.PANEL), atol=0.01)
    ends = [_lightness(rl.cmap('copper_teal')(x)[:3]) for x in (0, 1)]
    assert abs(ends[0] - ends[1]) < 1.5                    # equally dark ends
    with pytest.raises(ValueError):
        rl.cmap('rainbow')


def test_errorbar_names_and_other_helpers():
    import numpy as np
    rl.use()
    fig, ax = rl.figure()
    x = np.linspace(0, 1, 6)
    ax.errorbar(x, x ** 2, 0.05, fmt='o-', label='first')
    ax.errorbar(x, 1 - x, 0.05, fmt='o-', label='second')
    labels = rl.label_lines(ax, 'beside')
    assert sorted(t.get_text() for t in labels.texts) == ['first', 'second']
    assert len(ax.get_legend_handles_labels()[0]) == 2     # not listed twice
    mesh = ax.pcolormesh(np.random.default_rng(1).random((3, 3)))
    bar = rl.colorbar(mesh, ax, 'value')
    assert bar.ax.get_ylabel() == 'value'
    line = rl.energy_levels(ax, [0, 0.5, -0.3], label='0 V')
    assert line.get_color() is not None
    assert rl.halo(ax.text(0, 0, 'A')).get_path_effects()
    plt.close(fig)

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
    assert tuple(fig.get_size_inches()) == (11.2, 4.5)
    axes[0].plot([0, 1], [0, 1], 'o-')
    text = rl.label(axes[0], 'A', (0.5, 0.5), color=rl.COPPER)
    assert text.get_fontweight() == 'bold'
    rl.panel_label(axes[0], 'a')
    files = rl.save(fig, tmp_path / 'fig1')
    assert [f.name for f in files] == ['fig1.pdf', 'fig1.png']
    assert all(f.stat().st_size > 0 for f in files)
    plt.close(fig)

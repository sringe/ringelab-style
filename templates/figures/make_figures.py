"""Generate the matplotlib figures shown in the RingeLab guide.

    python make_figures.py

The snippets in code/ are the code printed on the slides. Each figure is
produced by running the snippets up to that step, so a slide always shows
exactly what the code next to it draws.
"""
import os
import shutil
import sys
import tempfile
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
CODE = HERE / 'code'

# figure file -> snippets that produce it
STEPS = {
    'mpl_step1_setup':  ['mpl1_setup'],
    'mpl_step2_plot':   ['mpl1_setup', 'mpl2_data', 'mpl2_plot'],
    'mpl_step3_colors': ['mpl1_setup', 'mpl2_data', 'mpl3_colors'],
    'mpl_step4_labels': ['mpl1_setup', 'mpl2_data', 'mpl3_colors',
                         'mpl4_axes', 'mpl4_annotate'],
    'mpl_step5_final':  ['mpl1_setup', 'mpl2_data', 'mpl3_colors',
                         'mpl4_axes', 'mpl5_place'],
}


def run(snippets):
    """Execute the snippets one after the other and return the figure."""
    namespace = {}
    for name in snippets:
        source = (CODE / f'{name}.py').read_text()
        exec(compile(source, f'{name}.py', 'exec'), namespace)
    return namespace['fig']


def bad_plot():
    """The plot for the 'bad slide': everything the guide warns about."""
    import numpy as np
    plt.rcdefaults()
    U = np.linspace(-1.5, -0.5, 6)
    fig = plt.figure(figsize=(4.2, 3.0))
    ax = fig.add_subplot()
    runs = ['run_01', 'run_02_new', 'run_03_final', 'test_b', 'test_b_v2',
            'CO_pathway_fix']
    cmap = plt.get_cmap('rainbow')
    for i, name in enumerate(runs):
        y = 0.2 * np.exp(1.6 * (i + 1) / 6 * (-0.5 - U)) / np.exp(1.6) \
            * (1 + 0.25 * np.sin(5 * U + i))
        ax.plot(U, y, '-s', ms=3, lw=0.8, color=cmap(i / 5), label=name)
    ax.set_xlabel('U', fontsize=7)
    ax.set_ylabel('j', fontsize=7)
    ax.set_title('plot_final_v3', fontsize=7)
    ax.tick_params(labelsize=6)
    ax.grid(True, lw=0.4)
    ax.legend(fontsize=5, loc='upper right')
    fig.savefig(HERE / 'mpl_bad_example.pdf')
    plt.close(fig)


def module_plot():
    """The figure of the ringelab_style slide, drawn by the module itself."""
    plt.rcdefaults()
    code = (CODE / 'mpl6_module.py').read_text()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)            # the snippet saves fig1.pdf and fig1.png
        try:
            exec(compile(code, 'mpl6_module.py', 'exec'), {})
            shutil.copy('fig1.pdf', HERE / 'mpl_module.pdf')
        finally:
            os.chdir(HERE)
    plt.close('all')


def main():
    os.chdir(HERE)   # the snippets load 'ringelab.mplstyle' from here
    source = HERE.parent / 'ringelab-style' / 'src'
    if source.is_dir():          # use the copy next to the guide, if present
        sys.path.insert(0, str(source))
    try:                         # step 5 and the module slide need the module
        import ringelab_style  # noqa: F401
    except ImportError:
        sys.exit('ringelab_style is not installed: '
                 'pip install git+https://github.com/sringe/ringelab-style')
    for figure, snippets in STEPS.items():
        fig = run(snippets)
        fig.savefig(f'{figure}.pdf')
        plt.close(fig)
    # the two export options of the guide: PDF, or PNG with at least 300 dpi
    fig = run(STEPS['mpl_step5_final'])
    fig.savefig('mpl_step5_final.png', dpi=300)
    plt.close(fig)
    module_plot()
    bad_plot()


if __name__ == '__main__':
    main()

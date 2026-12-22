"""Draw the plot gallery of the RingeLab guide.

    python make_data.py        # once: the synthetic data in data/
    python make_examples.py    # the figures in out/, the slide code in code/

Each NN_name.py is a complete script. It runs inside out/ (where data/ is
linked), so that the code on the slides can read 'data/...' and save next
to itself. code/NN_name.py is the same script without the five lines of
imports that every example starts with: that is what the slides show.
"""
import os
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
module = here.parent.parent / 'ringelab-style' / 'src'
header = ('import numpy as np\nimport pandas as pd\n'
          'import ringelab_style as rl\n\nrl.use()\n')
env = dict(os.environ, MPLBACKEND='Agg', PYTHONDONTWRITEBYTECODE='1',
           PYTHONPATH=os.pathsep.join([str(module),
                                       os.environ.get('PYTHONPATH', '')]))
out, code = here / 'out', here / 'code'
out.mkdir(exist_ok=True)
code.mkdir(exist_ok=True)
(code / 'header.py').write_text(header)
if not (out / 'data').exists():
    (out / 'data').symlink_to('../data')

failed = []
for script in sorted(here.glob('[0-9][0-9]_*.py')):
    source = script.read_text()
    if not source.startswith(header):
        sys.exit(f'{script.name} does not start with the common header')
    (code / script.name).write_text(source[len(header):])
    body = source[len(header):].splitlines()
    long = [n for n, line in enumerate(body, 1) if len(line) > 60]
    done = subprocess.run([sys.executable, str(script)], cwd=out, env=env,
                          capture_output=True, text=True)
    ok = done.returncode == 0
    print('ok    ' if ok else 'FAILED', f'{script.name:22s}',
          f'{len(body):2d} lines', f'too long: {long}' if long else '')
    if not ok:
        failed.append(script.name)
        print(done.stderr[-1500:])
sys.exit(1 if failed else 0)

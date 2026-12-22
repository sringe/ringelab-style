"""Compile a beamer deck or poster, report problems and render every page.

    python check_deck.py talk.tex [--dpi 80]
    python check_deck.py poster.tex --dpi 40

Runs latexmk (pdfLaTeX), then lists overfull boxes, undefined references,
missing files and poster columns that are too long from the log, and writes one PNG per page to
<deck>_pages/ (needs pdftoppm from poppler). Look at every page image
afterwards: the log does not see text that runs into the footer or
overlapping drawings.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('deck', type=Path)
    parser.add_argument('--dpi', type=int, default=80)
    args = parser.parse_args()

    deck = args.deck.resolve()
    folder, stem = deck.parent, deck.stem
    run = subprocess.run(['latexmk', '-pdf', '-interaction=nonstopmode', deck.name],
                         cwd=folder, capture_output=True, text=True)
    log = (folder / f'{stem}.log').read_text(errors='replace') if (folder / f'{stem}.log').exists() else ''

    problems = []
    for match in re.finditer(r'^(Overfull \\[hv]box \(([\d.]+)pt too \w+\).*)$', log, re.M):
        if float(match.group(2)) > 0.5:          # ignore rounding noise
            problems.append(match.group(1))
    problems += re.findall(r'^(LaTeX Warning: (?:Reference|Citation).*undefined.*)$', log, re.M)
    problems += re.findall(r'^(! .*)$', log, re.M)
    problems += re.findall(r"^(LaTeX Warning: File `.*' not found.*)$", log, re.M)

    for what, points in re.findall(r'^Package beamerthemeringelabposter Warning: '
                                   r'(Column|Rows) too long by ([\d.]+)pt', log, re.M):
        problems.append(f'{what} too long by {float(points):.0f} pt '
                        f'({float(points) / 28.45:.1f} cm in the file): shorten the text.')

    pdf = folder / f'{stem}.pdf'
    if run.returncode != 0 or not pdf.exists():
        print('Compilation failed. The end of the log:')
        print('\n'.join(log.splitlines()[-40:]))
        sys.exit(1)

    print(f'Compiled {pdf.name}.')
    print('\n'.join(problems) if problems else 'No overfull boxes, undefined references, missing files or long columns.')

    if shutil.which('pdftoppm'):
        out = folder / f'{stem}_pages'
        out.mkdir(exist_ok=True)
        for old in out.glob('page-*.png'):
            old.unlink()
        subprocess.run(['pdftoppm', '-png', '-r', str(args.dpi), str(pdf), str(out / 'page')], check=True)
        pages = sorted(out.glob('page-*.png'))
        count = '1 page' if len(pages) == 1 else f'{len(pages)} pages'
        print(f'{count} rendered to {out}/. Look at every one.')
    else:
        print('pdftoppm not found: open the PDF and look at every page.')


if __name__ == '__main__':
    main()

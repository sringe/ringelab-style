"""Compile a beamer deck, report layout problems and render every page.

    python check_deck.py talk.tex [--dpi 80]

Runs latexmk (pdfLaTeX), then lists overfull boxes, undefined references
and missing files from the log, and writes one PNG per page to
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

    pdf = folder / f'{stem}.pdf'
    if run.returncode != 0 or not pdf.exists():
        print('Compilation failed. The end of the log:')
        print('\n'.join(log.splitlines()[-40:]))
        sys.exit(1)

    print(f'Compiled {pdf.name}.')
    print('\n'.join(problems) if problems else 'No overfull boxes, undefined references or missing files.')

    if shutil.which('pdftoppm'):
        out = folder / f'{stem}_pages'
        out.mkdir(exist_ok=True)
        for old in out.glob('page-*.png'):
            old.unlink()
        subprocess.run(['pdftoppm', '-png', '-r', str(args.dpi), str(pdf), str(out / 'page')], check=True)
        pages = sorted(out.glob('page-*.png'))
        print(f'{len(pages)} pages rendered to {out}/. Look at every one.')
    else:
        print('pdftoppm not found: open the PDF and look at every page.')


if __name__ == '__main__':
    main()

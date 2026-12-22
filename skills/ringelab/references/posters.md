# Posters in the RingeLab style

## Before you build anything

- Get the one message from the user, written as a sentence. It becomes the
  title. Then the abstract, the figures and the point of each figure.
- Use only the user's figures, numbers and references. The template's text
  and figures are examples with synthetic data: replace all of them.
- Ask for the size and orientation the conference wants. The template is A0
  portrait.

## Set up a poster

Copy into the poster folder, keeping the names:

```
assets/beamerthemeringelabposter.sty  ->  beamerthemeringelabposter.sty
assets/beamerthemeringelab.sty        ->  beamerthemeringelab.sty   (needed too)
assets/logo/                          ->  logo/
assets/ringelab_poster.tex            ->  poster.tex
assets/figures/                       ->  figures/   (examples; replace them)
```

Compile with `latexmk -pdf poster.tex`. The page is designed at one third of
A0 and scaled for printing: 10 pt in the file is 30 pt on paper.

## Rules for posters

- **The title states the message.** One line if possible, two at most.
- **300 to 800 words in total.** The figures carry the poster.
- **A bold sentence opens every part** (`\postersub{...}`) and states what
  the figure next to it shows. The text explains, it does not repeat.
- **Text on the left, its figure on the right**, a short caption under it.
- **The same number of sections in every column.** They then stand side by
  side in rows, with headings and lines at the same height. Keep the two
  sections of a row about equally long.
- **Color only where it means something**: in the figures. The frame stays
  beige and crimson; do not add boxes, icons or gradients.
- Body text stays at the size of the theme. If it does not fit, cut words;
  do not shrink the text. Nothing below 8 pt in the file, also in figures.
- Figures from `ringelab_style`, with labels at the curves. PDF, not PNG.
- A QR code to the paper, the code or the data.

## The elements

```latex
\documentclass[10pt]{beamer}
\usetheme[a0,portrait]{ringelabposter}     % a0, a1, a2; portrait, landscape
\title{The title states the one message}
\author{Name\textsuperscript{1}, ...}
\institute[RingeLab $\cdot$ Korea University]{\textsuperscript{1}RingeLab, ...}
\posterlogo[0.56]{logo/partners/ibs_logo}  % partners and funders in the footer
\posterlogo[0.65]{logo/partners/cmsd_logo}
\posterlogo{logo/partners/nrf_logo}
\posterlogo[0.72]{logo/partners/samsung_logo}
\postercontact{name@korea.ac.kr}
\posterthanks{Collaborators, funding and grant number.}
\posterqr{https://...}{Scan for the paper}
\begin{document}
\begin{poster}
  \begin{posterabstract} Three to five sentences. \end{posterabstract}
  \begin{postercolumn}
    \begin{posterblock}{Introduction}
      \postercols[0.5]{Text}{\centering\includegraphics[width=\linewidth]{fig.pdf}
        \figcaption{What the figure shows}}
    \end{posterblock}
    ...
  \end{postercolumn}
  \begin{postercolumn} ... \end{postercolumn}
\end{poster}
\end{document}
```

| Element or setting | Use |
|---|---|
| `\begin{posterabstract}[Heading]` | the abstract over the full width, in its box; before the first column |
| `\begin{posterblock}{Heading}` | one section; the heading is set in capitals |
| `\postercols[share]{left}{right}` | text and figure side by side; share is the width of the text |
| `\postersub{Sentence.}` | bold sentence that opens a part |
| `\begin{postercolumn}[2]` | a column as wide as two |
| `\posterlogo[share]{file}` | a logo in the footer; share is its height in the row, so that all look equally large. The row shrinks when it gets too wide |
| `\setpostercolumns{3}` | number of columns (2 in portrait, 3 in landscape) |
| `\setposteralign{columns}` | each column on its own, if rows do not suit the content |
| `\setpostercolor{grey}` | headings and lines in grey, ink or black instead of beige |
| `\setposterku{original}\setposteremblem{whole}` | official KU colors, emblem upright and complete |

**University emblem.** The header shows the emblem lying back, cropped and in
a muted crimson. Korea University's rules do not allow changed colors or
proportions. For posters at official KU events use
`\setposterku{original}\setposteremblem{whole}`, and tell the user why.

**Partner and funder logos.** `logo/partners/` has IBS, CMSD, NRF and Samsung
Electronics. Ask which of them took part in the work or paid for it, delete
the other `\posterlogo` lines, and name the same funders with their grant
numbers in `\posterthanks`. Never add a logo or a grant number on your own.
The IBS and CMSD files are small images that look soft at A0: ask the user for
vector files, or images at least 400 px high, before printing.

## Check every poster

```bash
python <this skill>/scripts/check_deck.py poster.tex --dpi 40
```

The script also reports `Column too long` and `Rows too long`: the text does
not fit, and the amount says by how much (28 pt is 1 cm in the file). Shorten
the taller section of a row until the message is gone. Then look at the page:
headings level across the columns, figures sharp, no overlap with the footer,
nothing left from the template.

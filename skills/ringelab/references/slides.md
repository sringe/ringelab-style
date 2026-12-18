# Talks and slides in the RingeLab style

## Before you build anything

- Get the outline from the user: one message per slide, written as a
  sentence. It becomes the slide title. If there is no outline, propose one
  and let the user correct it before you make slides.
- Use only the user's figures and results. Place them and build them up;
  never create results.
- Ask for the time limit and the audience. Not their topic? More
  introduction, a more general talk.

## Set up a deck

Copy into the talk folder, keeping the names:

```
assets/beamerthemeringelab.sty   ->  beamerthemeringelab.sty
assets/logo/                     ->  logo/
assets/ringelab_template.tex     ->  talk.tex   (start here, delete what you do not need)
```

The template shows every element of the theme on one or two slides each;
read it before writing slides. Compile with `latexmk -pdf talk.tex`
(pdfLaTeX, XeLaTeX and LuaLaTeX work). The footer map reads the section
list from the previous run, so it needs a second run; latexmk does that.
Put the user's figures in `figures/` (the template sets
`\graphicspath{{figures/}}`).

## Rules for slides

- **The title states the message** of the slide, as a short sentence: "C2
  products carry most of the current", not "Results".
- **Few words.** No full sentences that the speaker would read aloud. A bold
  heading and one grey line per point (the icon list).
- **Many figures, not too detailed.** Figures get the space. Build them up
  step by step (`\only<2->`, `\iconitem<2->`, one curve after the other).
- **Font size 20 equivalent.** The slide is 160 mm wide with 10 pt body
  text, the same on screen as 21 pt in PowerPoint. Nothing smaller than
  8 pt, including the text inside figures (use the module's 20 pt figures
  at about 45 to 50 mm height).
- **Color ties symbols to words.** In equations and text, give a symbol the
  color of the curve it stands for:
  `{\color{rlcoppertext}$\rho$}`.
- **Grey frame, color for content.** Titles, rules, icons and section slides
  are grey. Use copper, teal, plum and blue only where they carry meaning:
  data series, symbols, do (teal) and don't (copper).
- **One line to take home** per slide at most (`takeaway`), one filled
  `takeaway` for the final conclusion.
- No table of contents in talks under 15 minutes. "Introduction" is not a
  section title.
- A source for every result from the literature: `\slideref{...}`.

## The elements

```latex
\documentclass[aspectratio=169,10pt]{beamer}
\usetheme{ringelab}
\title{The title states the one message}
\author{Name}  \institute{RingeLab $\cdot$ Korea University}  \date{Occasion}
\begin{document}
\titleframe                                   % title slide with logo and art
\section[Short]{Long section title}           % short name goes in the footer
\sectionframe[\faIcon{chart-line}]{One sentence about the part.}{}
\begin{frame}{Slide title states the message}
  \slideref{Author \emph{et al.}, Journal \textbf{1}, 1 (2026)}
  ...
\end{frame}
\end{document}
```

| Element | Use |
|---|---|
| `\begin{iconlist} \iconitem{\faIcon{bullseye}}{Heading}{One line.} \end{iconlist}` | the main points of a slide; `iconlist*` is the compact version for narrow columns |
| `\numitem{Heading}{Line}` | numbered steps inside an icon list |
| `\iconitem<2->{...}{...}{...}` | reveal an item later |
| `\iconcolor{teal}` or `\begin{iconlist}[teal]` | color the icons that follow, when the color means something |
| `\begin{panel}[icon=\faIcon{flask}]{Heading} ... \end{panel}` | grey box for side notes |
| `\begin{tintpanel}{Heading}`, `\begin{dashedbox}` | pale box; dashed box for quoted examples |
| `\begin{dobox}`, `\begin{dontbox}` | good and bad practice (teal and copper) |
| `\begin{takeaway} ... \end{takeaway}`, `[filled]` | outlined or filled pill for the message |
| `\kicker{Outcome}` | small bold label above a pill |
| `\figcaption{...}` | italic caption under a figure |
| `\begin{pycode}[codetag=python] ... \end{pycode}` | code in a grey box; the frame needs `[fragile]` |
| `\pyfile{code/script.py}`, `\textfile{...}`, `\svgfile{...}` | the same, read from a file (no `[fragile]` needed) |
| `\pill[teal]{text}`, `\opill`, `\circnum{1}`, `\iconcircle`, `\iconring` | small labels and markers |
| `\lead{text}`, `\muted{text}`, `\alert{text}`, `\code{text}`, `\link{url}{text}` | inline styles |
| `\begin{frame}[tracks={grey,grey,grey},t]` with `\begin{track}{grey}{Part 1}{Title}` | overview slide in parallel columns, separated by `\hfill` |
| `[tag=Example]` frame option | small grey pill before the title |

Icons are Font Awesome 5 (`\faIcon{name}`), for example `pen-nib`,
`chart-line`, `flask`, `atom`, `bolt`, `search`, `check`, `layer-group`.

Settings for the preamble, rarely needed:
`\setaccentcycle{copper,teal,plum}` gives each section its own color (the
lab default is grey); `\setlogocolor{original}` gives the official logo
colors; `\setheadercolor{accent}` colors the title rule.

Two columns: `\begin{columns}[c,onlytextwidth]` with
`\begin{column}{0.48\textwidth}`; leave about 4 % of the width between them.

## Check every deck

Run the check script of this skill. It compiles, lists overfull boxes and
undefined references, and renders every page as a PNG:

```bash
python <this skill>/scripts/check_deck.py talk.tex
```

Then look at every page image. Fix text that runs into the footer or out of
a box, overlapping elements, figures with tiny text, and titles that name a
topic instead of a message. Compile and look again.

## PowerPoint

If the user must use PowerPoint, keep the same look: white slides, grey
title on a thin grey rule, the emblem at the end of the rule, Helvetica or
Arial, body text 20 pt or more, the palette above, the same rules. Ask for
one finished slide as a model.

## The generic LLM slide: never make it

Gradient title bars, a grid of cards with an icon each, titles like "Key
Insights & Takeaways", buzzwords ("leveraging", "cutting-edge",
"transformative"), decoration instead of the user's figures, and claims
nobody checked. State the result in the title, use plain words and the
user's terms, and show one of their figures instead.

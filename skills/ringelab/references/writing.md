# Writing manuscripts in the RingeLab style

## The title

- Short and precise: leave out every word that is not needed.
- One clear message, ideally the main result as a statement.
- No field-specific vocabulary: method names and abbreviations lose most
  readers.
- Understood by a general audience. Test: would a scientist from a
  neighbouring field know what the paper found?
- Adjust to the journal: a high-impact journal takes a bold statement, a
  technical journal a slightly more descriptive title.

Example:

- Too long, several messages, jargon: "A combined density functional theory
  and size-modified Poisson–Boltzmann study of the influence of alkali metal
  cations on the interfacial electric field, the activity and the
  selectivity of CO2 reduction on Ag and Cu electrodes"
- Better: "Cation size controls CO2 reduction through the interfacial
  field" or, for a technical journal, "Cation effects in CO2 reduction
  explained by the interfacial electric field: a multi-scale model"

When you suggest titles, give two or three, each with one message, and say
which journal type each suits.

## The abstract: a recipe in five steps

| Step | Length |
|---|---|
| 1. General topic | one sentence that introduces the field |
| 2. Specific context | one sentence on the context of this work |
| 3. Main result | one sentence, the one to highlight |
| 4. Method and results | in detail; the only part that gets more room |
| 5. Outlook | one sentence |

- The abstract is the key part of the manuscript: polish it in several
  rounds.
- Read it as an outsider. Would it capture the interest of a person who
  does not know the field?
- Concise is good: one sentence per step except step 4.

When reviewing an abstract, label each sentence with its step, point out
missing or doubled steps, and suggest cuts. Keep the user's results and
numbers exactly as written.

## Equations

- Physical quantities are italic: $\rho$, $E$, $U$, $G$, $x$.
- Labels and abbreviations are upright: $\rho_\mathrm{el}$ (electron),
  $G_\mathrm{a}$ (activation), $k_\mathrm{B}$.
- Every equation has a number, given automatically (LaTeX, or Word's
  equation numbering).
- One notation everywhere: the same symbol in text, equations and all
  figures. Agree on a convention before writing.
- Chemical equations in LaTeX with `\ce{...}` from `mhchem`:
  `\ce{CO2 + 2 H+ + 2 e- -> CO + H2O}`.

## References

- Always use a reference manager (the lab recommends Paperpile; Mendeley
  and EndNote work too). In LaTeX, BibTeX.
- Check every reference by hand before submission.
- Never invent or guess a reference. If a claim needs a source you do not
  have, mark it `[citation needed]` and tell the user.

## Figures in the manuscript

- Write the main story first, then select the figures for the main text
  and for the SI.
- Captions: a short description in bold, then the detailed explanation of
  each panel: "**Fig. 1: Polarization curves from multi-scale modeling.**
  a) CO polarization curve, b) C1 products, c) C2 products."
- For the figures themselves see [figures.md](figures.md).

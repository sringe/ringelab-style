"""Write the example data sets of the guide's plot gallery into data/.

All numbers are SYNTHETIC: they are made up to look like typical lab data
(electrochemical CO2 reduction, adsorption energies, free energies) and do
not come from any measurement or calculation. data/README.txt says so and
lists what each file holds.

    python make_data.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
DATA = Path(__file__).parent / 'data'
DATA.mkdir(exist_ok=True)
for old in DATA.glob('*.csv'):
    old.unlink()
README = ['SYNTHETIC example data for the plot gallery of the RingeLab guide.',
          'The numbers are made up; they come from no measurement or',
          'calculation. Written by make_data.py.', '']


def write(name, table, what):
    path = DATA / f'{name}.csv'
    table.to_csv(path, index=False, float_format='%.4g')
    README.append(f'{path.name:18s} {what}')
    print(f'{path.name:18s} {len(table):5d} rows')


# 1  partial current densities, three repeated runs per potential ------------
U = np.array([-0.6, -0.7, -0.8, -0.9, -1.0, -1.1])
mean = {'H2': [0.30, 0.55, 0.95, 1.6, 2.6, 4.0],
        'C1': [0.20, 0.60, 1.10, 1.3, 1.0, 0.7],
        'C2': [0.05, 0.40, 1.50, 3.0, 4.1, 4.5]}
rows = [(u, p, run, m * (1 + 0.11 * rng.standard_normal()))
        for p in mean for u, m in zip(U, mean[p]) for run in (1, 2, 3)]
write('currents', pd.DataFrame(rows, columns=['U', 'product', 'run', 'j']),
      'partial current density j (mA/cm2) against potential U (V vs. RHE), '
      'three runs')

# 2  Faradaic efficiencies ---------------------------------------------------
fe = pd.DataFrame({'U': [-0.7, -0.8, -0.9, -1.0, -1.1],
                   'H2': [52, 38, 27, 24, 30],
                   'CO': [30, 24, 14, 8, 5],
                   'C2H4': [9, 22, 36, 42, 39],
                   'EtOH': [4, 10, 16, 20, 19]})
write('fe', fe,
      'Faradaic efficiency (%) of four products against potential U (V vs. RHE)')

# 3  adsorption energies from three solvation models -------------------------
facets = ['(111)', '(100)', '(211)']
models = {'vacuum': [-0.52, -0.66, -0.81],
          'implicit': [-0.61, -0.78, -0.90],
          'explicit': [-0.70, -0.92, -1.08]}
spread = {'vacuum': np.nan, 'implicit': np.nan, 'explicit': 1.0}  # sampled only once
rows = [(f, m, e, spread[m] * s) for m in models
        for f, e, s in zip(facets, models[m], [0.05, 0.07, 0.06])]
write('adsorption',
      pd.DataFrame(rows, columns=['facet', 'model', 'E_ads', 'std']),
      'CO adsorption energy (eV) on three facets from three solvation models; '
      'std over sampled water structures')

# 4  activity map over two binding energies ----------------------------------
x = np.linspace(-1.6, 0.4, 81)             # binding energy of CO (eV)
y = np.linspace(-0.8, 0.8, 65)             # binding energy of H (eV)
X, Y = np.meshgrid(x, y)
limits = np.array([3.2 * (X + 0.55), -2.4 * (X + 0.55),
                   1.6 * (Y - 0.15) + 0.8 * (X + 0.55), -2.0 * (Y - 0.15)])
activity = -np.log(np.exp(3 * limits).sum(axis=0)) / 3 - 0.55   # smooth maximum
write('activity', pd.DataFrame({'E_CO': X.ravel(), 'E_H': Y.ravel(),
                                    'log_rate': activity.ravel()}),
      'log10 of a model reaction rate on a grid of two binding energies (eV)')
catalysts = pd.DataFrame({'name': list('ABCDEFG'),
                          'E_CO': [-1.35, -1.05, -0.62, -0.30, 0.05, -0.85, 0.22],
                          'E_H': [-0.45, -0.25, 0.12, 0.38, 0.55, 0.42, 0.20]})
write('catalysts', catalysts,
      'binding energies (eV) of seven model catalysts A to G')

# 5  change of selectivity with pH and potential -----------------------------
pH = np.array([7, 9, 11, 13, 14])
Uh = np.array([-0.6, -0.7, -0.8, -0.9, -1.0, -1.1])
P, V = np.meshgrid(pH, Uh, indexing='ij')
change = 22 * np.tanh((P - 10.5) / 2.5) * np.exp(-((V + 0.9) / 0.28) ** 2) \
    - 9 * np.exp(-((V + 0.62) / 0.12) ** 2) + 1.5 * rng.standard_normal(P.shape)
write('selectivity', pd.DataFrame({'pH': P.ravel(), 'U': V.ravel(),
                                         'dFE': np.round(change.ravel())}),
      'change of the C2 Faradaic efficiency (percentage points) relative to '
      'a reference electrolyte')

# 6  the same measurement in three electrolytes ------------------------------
conc = {'0.1 M': 0.55, '0.5 M': 1.0, '1.0 M': 1.45}
Uc = np.array([-0.7, -0.8, -0.9, -1.0, -1.1])
rows = []
for c, f in conc.items():
    for p, base in {'C1': [0.6, 1.1, 1.3, 1.0, 0.7],
                    'C2': [0.4, 1.5, 3.0, 4.1, 4.5]}.items():
        gain = f if p == 'C2' else 1 / np.sqrt(f)
        rows += [(c, p, u, b * gain * (1 + 0.04 * rng.standard_normal()))
                 for u, b in zip(Uc, base)]
write('electrolytes', pd.DataFrame(rows, columns=['electrolyte', 'product', 'U', 'j']),
      'partial current density j (mA/cm2) in three electrolyte concentrations')

# 7  one hour of electrolysis ------------------------------------------------
t = np.arange(0, 60.01, 0.1)
rows = {'t': t}
for name, j0, loss in [('pristine', 9.5, 0.45), ('modified', 11.0, 0.08)]:
    rows[name] = (j0 * (1 - loss * (1 - np.exp(-t / 25)))
                         + 0.18 * rng.standard_normal(t.size)
                         + 0.25 * np.sin(t / 1.7 + j0))
write('stability', pd.DataFrame(rows),
      'total current density (mA/cm2) against time (min) for two electrodes')
tg = np.arange(5, 60.01, 10)
write('stability_fe', pd.DataFrame({
    't': tg,
    'pristine': 41 - 0.33 * tg + 1.2 * rng.standard_normal(tg.size),
    'modified': 46 - 0.05 * tg + 1.2 * rng.standard_normal(tg.size)}),
    'C2 Faradaic efficiency (%) from gas samples taken every 10 min')

# 8  free energy diagram -----------------------------------------------------
states = ['CO$_2$', '*COOH', '*CO', 'CO']
electrons = np.array([0, 1, 2, 2])
G0 = np.array([0.00, 0.62, 0.18, 0.31])
write('fed', pd.DataFrame({
    'state': states, 'electrons': electrons, '0 V': G0,
    '-0.6 V': G0 + electrons * (-0.6)}),
    'free energies (eV) of the intermediates of CO2 to CO at two potentials')

# 9  machine-learned against calculated energies -----------------------------
dft = rng.uniform(-2.4, 0.4, 160)
write('parity', pd.DataFrame({'E_dft': dft,
                              'E_model': dft + 0.13 * rng.standard_normal(160)}),
      'adsorption energies (eV) from DFT and from a fitted model')

# 10 Tafel data --------------------------------------------------------------
logj = np.linspace(-1.0, 1.2, 9)
rows = []
for name, slope, eta0 in [('pristine', 118, 310), ('modified', 62, 240)]:
    rows += [(name, 10 ** lj, eta0 + slope * lj + 5 * rng.standard_normal())
             for lj in logj]
write('tafel', pd.DataFrame(rows, columns=['electrode', 'j', 'eta']),
      'overpotential eta (mV) against current density j (mA/cm2)')

# 11 free energy profiles with uncertainty -----------------------------------
xi = np.linspace(0, 1, 101)
rows = {'xi': xi}
for name, barrier, final in [('no field', 0.78, 0.22), ('with field', 0.49, -0.12)]:
    profile = (barrier * np.exp(-((xi - 0.52) / 0.19) ** 2)
               + final / (1 + np.exp(-(xi - 0.6) * 14)))
    rows[name] = profile - profile[0]
    rows[f'{name} error'] = 0.02 + 0.07 * np.exp(-((xi - 0.55) / 0.25) ** 2)
write('profiles', pd.DataFrame(rows),
      'free energy F (eV) along a reaction coordinate xi, with its statistical '
      'error, for two conditions')

# 12 distributions of adsorption energies ------------------------------------
write('sites', pd.DataFrame({
    'alloy A': np.concatenate([rng.normal(-0.75, 0.10, 260),
                               rng.normal(-0.45, 0.07, 140)]),
    'alloy B': rng.normal(-0.52, 0.13, 400)}),
    'CO adsorption energy (eV) on 400 surface sites of two alloys')

# 13 density profiles of four models, each trained in two ways ----------------
z = np.linspace(1.5, 7.5, 181)


def bump(center, width):
    return np.exp(-((z - center) / width) ** 2)


def step(center, width):
    return 1 / (1 + np.exp(-(z - center) / width))


rows = []
for model, first, second, lost in [('model A', 4.5, 0.80, 0.04),
                                   ('model B', 4.6, 0.78, 0.06),
                                   ('model C', 4.6, 0.84, 0.36)]:
    for training, keep in [('specific', 1.0), ('mixed', 1 - lost)]:
        rho = (first * (0.9 + 0.1 * keep) * bump(3.15, 0.21)
               + 0.33 * step(2.95, 0.07) + second * keep * bump(5.9, 0.52)
               + 0.50 * step(5.3, 0.35) + 0.08 * (1 - keep) * bump(4.6, 0.7))
        turned = (-3.1 * (0.86 + 0.14 * keep) * bump(3.15, 0.21)
                  - 0.09 * step(3.6, 0.15) * (1 - step(5.5, 0.2))
                  + 0.13 * bump(6.25, 0.42))
        rows += [(model, training, zi, r, t) for zi, r, t in zip(z, rho, turned)]
write('density', pd.DataFrame(
    rows, columns=['model', 'training', 'z', 'density', 'orientation']),
    'water density rho and orientation rho<cos theta> (g/cm3) against the '
    'height z (Angstrom) above a surface, for three models trained in two ways')

(DATA / 'README.txt').write_text('\n'.join(README) + '\n')

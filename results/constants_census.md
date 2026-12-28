# Physical constants census, first pass (issue #189)

Two public packages were checked against CODATA 2022, using the values in
`physverify.constants` as the reference. For each package this note lists the
constants checked, the edition the code claims, and every difference found.
A value from an older edition that the code says it uses is not counted as a
bug. A difference in the last digits is counted as a defect only if it is
larger than the change between editions.

Relative differences below are `package value / reference value - 1`. For
SciPy they use the runtime values, since SciPy replaces the table entries
ending in "..." with exact values when it loads (`replace_exact` in
`_codata.py`); for ASE they use the literals as written in the pinned
source file.

## SciPy 1.18.1 (`scipy.constants`)

Source: tag `v1.18.1`, `scipy/constants/_codata.py` and
`scipy/constants/_constants.py`.

Edition claimed: CODATA 2022. The module docstring says the constants are
taken from CODATA 2022, `_current_codata = "CODATA 2022"`, and the default
table is the 2022 table. Tables for 2002, 2006, 2010, 2014 and 2018 are also
kept in the file, and older values stay reachable under their old names.

Constants checked: the 21 constants that are both in SciPy's default set and
in `physverify.constants`: g, G, c, h, hbar, k_B, e, m_e, m_p, m_n, the
atomic mass unit, epsilon_0, N_A, R, sigma, the astronomical unit, the light
year, the parsec, the standard atmosphere, the torr and the nautical mile.
The astronomical unit, light year, parsec, torr and nautical mile are
hard-coded or derived in `_constants.py` (for example
`parsec = au / arcsec` and `light_year = Julian_year * c`). The standard
atmosphere and the rest come from the 2022 table in `_codata.py`.

Result: no numeric defect found in SciPy. Every checked value matches the
CODATA 2022 or exact value, with these differences to note:

| Constant | SciPy 1.18.1 | Reference | Relative difference | Reading |
|---|---|---|---|---|
| epsilon_0 | 8.8541878188e-12 F/m | 8.8541878128e-12 F/m in `physverify.constants` | +6.776e-10 | SciPy is right. 8.8541878128e-12 is the CODATA 2018 value and 8.8541878188e-12 is the CODATA 2022 value, so the difference is exactly the change between editions. `physverify.constants` accepted only the 2018 value, so a correct 2022 literal was reported as a near miss. Both editions are now accepted, as for m_e, m_p, m_n and the atomic mass unit. |
| R | 8.31446261815324 J/(mol K) at runtime | 8.31446261815324 J/(mol K), exact as N_A k_B | 0 | The printed table entry ends in trailing dots, but `replace_exact` restores the exact value when SciPy loads, so the runtime value is not truncated. Not a defect. |
| hbar | 1.0545718176461565e-34 J s at runtime | 1.054571817e-34 J s in `physverify.constants`; h / (2 pi) = 1.0545718176461565e-34 J s | +6.127e-10 against `physverify.constants`, 0 against h / (2 pi) | SciPy is right. The printed table entry ends in trailing dots, but `replace_exact` restores the full-precision value at load. `physverify.constants` accepted only the rounded value, so a correct full-precision literal was noted as a near miss. Both are now accepted. |
| sigma | 5.6703744191844314e-08 W m^-2 K^-4 at runtime | 5.670374419e-8 W m^-2 K^-4 in `physverify.constants` | +3.25e-11 | Same gap as hbar, smaller. `physverify.constants` accepted only the rounded value; the full-precision value is now accepted too. |
| mmHg | set equal to the torr, 101325 / 760 Pa | 133.322387415 Pa for the conventional mmHg, as noted in `physverify.constants` | -1.425e-7 against the conventional mmHg | SciPy aliases `mmHg = torr = atm / 760` in `_constants.py`. The torr value itself is exact. Whether the alias is a defect or a stated simplification is a question for discussion here first, not a report to SciPy. |

One documentation difference: the top of `_codata.py` says CODATA 2022, but
the Source section lower in the same docstring still says the values are
termed the "2018 CODATA recommended values" and became available on
20 May 2019. The values in the default table are the 2022 ones (for example
m_e = 9.1093837139e-31 kg and epsilon_0 above), so this is stale text, not
stale numbers.

Not covered: the rest of SciPy's 2022 table (322 entries parsed from the
table text) has no counterpart in `physverify.constants`, so it was not
compared here. mu_0 is one such case: SciPy has the CODATA 2022 value
1.25663706127e-6 N A^-2, and `physverify.constants` has no mu_0 entry at
all, so a mistyped mu_0 literal would not be noted.

## ASE 3.30.0 (`ase.units`)

Source: tag `3.30.0`, `ase/units.py`.

Edition claimed: CODATA 2014 by default. The module sets
`__codata_version__ = '2014'` with the comment "the version we actually
use". Tables for 1986, 1998, 2002, 2006, 2010, 2014, 2018 and 2022 are all
hard-coded in the file, and `create_units` can build units from any of them.
The 2022 table is labelled "(current)" in its comment, but it is not the
default.

Constants checked: the 10 hard-coded constants in each of the 2014, 2018
and 2022 tables, 30 entries in all: c, mu_0, G, h, e, m_e, m_p, N_A, k_B
and the atomic mass unit. epsilon_0 and hbar are derived in code from mu_0,
c and h, so they were checked through those values.

Result: no defect found. All 10 entries in the 2022 table match CODATA 2022
(the 9 that `physverify.constants` lists match it exactly, and mu_0 matches
SciPy's 2022 table). All 10 entries in the 2018 table match CODATA 2018.
The epsilon_0 derived from the 2022 mu_0 is 8.8541878187894329e-12 F/m,
which differs from the CODATA 2022 epsilon_0 by -1.193e-12 relative, inside
the rounding of the mu_0 literal.

The default 2014 values differ from CODATA 2022 as follows. Each one
matches the CODATA 2014 value (checked against SciPy's 2014 table), and ASE
states that 2014 is the version it uses, so none of these is a bug. They
are listed because a reference written with 2022 values will disagree with
ASE's default units at these levels, largest for G and k_B.

| Constant | ASE default (CODATA 2014) | CODATA 2022 | Relative difference |
|---|---|---|---|
| c | 299792458.0 m/s | 299792458.0 m/s | 0 |
| mu_0 | 4 pi e-7 N A^-2, exact in 2014 | 1.25663706127e-6 N A^-2 | +1.320e-10 |
| G | 6.67408e-11 m^3 kg^-1 s^-2 | 6.67430e-11 m^3 kg^-1 s^-2 | -3.296e-05 |
| h | 6.626070040e-34 J s | 6.62607015e-34 J s, exact | -1.660e-08 |
| e | 1.6021766208e-19 C | 1.602176634e-19 C, exact | -8.239e-09 |
| m_e | 9.10938356e-31 kg | 9.1093837139e-31 kg | -1.689e-08 |
| m_p | 1.672621898e-27 kg | 1.67262192595e-27 kg | -1.671e-08 |
| N_A | 6.022140857e23 1/mol | 6.02214076e23 1/mol, exact | +1.611e-08 |
| k_B | 1.38064852e-23 J/K | 1.380649e-23 J/K, exact | -3.477e-07 |
| atomic mass unit | 1.660539040e-27 kg | 1.66053906892e-27 kg | -1.742e-08 |

## What this pass does and does not show

Two packages, 21 constants checked in one and 30 table entries in the
other, no numeric defect in either package. The fixes that came out of
the pass are in physverify itself: `physverify.constants` now accepts the
CODATA 2022 epsilon_0 next to the 2018 value, and the full-precision hbar
and sigma next to their rounded values, so correct code is no longer noted
as a near miss. The counts describe these two packages only;
they are not an error rate for physics code. Nothing has been reported to
SciPy or ASE.

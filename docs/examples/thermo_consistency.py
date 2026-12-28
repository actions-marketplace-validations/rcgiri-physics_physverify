"""Thermodynamic consistency of a monatomic ideal gas: pressure, entropy and c_p against derivatives.

The reference is the Helmholtz function A(T, V) = C_V T (1 - ln(T/T0)) - R T ln(V/V0), from
dA = -S dT - p dV (Callen, Thermodynamics and an Introduction to Thermostatistics, ch. 7) with
constant C_V = 3R/2. Volume is in L/mol, pressure in kPa, energy in J/mol (1 kPa L = 1 J).
"""

from math import log

from physverify.identities import check_derivative, fd_derivative

R = 8.314
CV = 1.5 * R
CP = CV + R
T0, V0 = 300.0, 25.0
temperatures = [280.0, 330.0, 400.0]
volumes = [12.0, 25.0, 40.0]
pressures = [80.0, 120.0]


def helmholtz(t, v):
    return CV * t * (1 - log(t / T0)) - R * t * log(v / V0)


def pressure(t, v):
    return R * t / v


def entropy(t, v):
    return CV * log(t / T0) + R * log(v / V0)


def enthalpy(t, p):
    volume = R * t / p
    return CV * t + p * volume


# Bugs a reference-state check would miss: pressure stuck at T0, and the volume term's sign reversed.
def pressure_bug(t, v):
    return R * T0 / v


def entropy_bug(t, v):
    return CV * log(t / T0) - R * log(v / V0)


def report(result, what):
    print(result.status, what)


# At T = T0 and V = V0 the logarithms vanish, so errors in them are invisible there.
# Hold the other variable at values away from the reference state.
for t in temperatures:
    report(check_derivative(lambda v: helmholtz(t, v), lambda v: -pressure(t, v), volumes),
           f"p = -dA/dV at T = {t:g} K")
for v in [12.0, 40.0]:
    report(check_derivative(lambda t: helmholtz(t, v), lambda t: -entropy(t, v), temperatures),
           f"S = -dA/dT at V = {v:g} L/mol")

# Maxwell relation dS/dV = dp/dT, each side from its own function.
for t in temperatures:
    report(check_derivative(lambda v: entropy(t, v),
                            lambda v: fd_derivative(lambda tt: pressure(tt, v), t), volumes),
           f"Maxwell relation at T = {t:g} K")

# c_p is the temperature derivative of enthalpy at fixed pressure.
for p in pressures:
    report(check_derivative(lambda t: enthalpy(t, p), lambda t: CP, temperatures),
           f"c_p = dh/dT at p = {p:g} kPa")

# The two bugs pass at the reference state and fail away from it.
report(check_derivative(lambda v: helmholtz(T0, v), lambda v: -pressure_bug(T0, v), volumes),
       "pressure ignoring T, checked only at T = T0")
report(check_derivative(lambda v: helmholtz(330.0, v), lambda v: -pressure_bug(330.0, v), volumes),
       "pressure ignoring T, checked at T = 330 K")
report(check_derivative(lambda t: helmholtz(t, V0), lambda t: -entropy_bug(t, V0), temperatures),
       "entropy with the wrong volume sign, checked only at V = V0")
report(check_derivative(lambda t: helmholtz(t, 12.0), lambda t: -entropy_bug(t, 12.0), temperatures),
       "entropy with the wrong volume sign, checked at V = 12 L/mol")

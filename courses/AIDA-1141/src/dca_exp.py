"""
Exponential decline-curve forecast (the selected method, tested against the
baselines in evaluate_methods.py).

f(X, h): X is batteries x months of history (NaN = missing), h is how many
months ahead; returns one predicted mean level per battery.
"""
import numpy as np


def dca_exp(X, h, n=12):
    t = np.arange(n)
    out = np.empty(len(X))
    for i, row in enumerate(X[:, -n:]):
        ok = ~np.isnan(row) & (row > 0)
        if ok.sum() < 6:
            out[i] = X[i, -1]
            continue
        b, a = np.polyfit(t[ok], np.log(row[ok]), 1)
        if b > 0:
            b, a = 0.0, np.log(row[ok]).mean()
        out[i] = np.exp(a + b * np.arange(n, n + h)).mean()
    return out

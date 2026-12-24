from __future__ import annotations

def solve(coefficients,x):
    if not coefficients: raise ValueError("coefficients required")
    value=0
    for c in coefficients: value=value*x+c
    return value

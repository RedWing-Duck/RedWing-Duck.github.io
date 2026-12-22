#!/usr/bin/env python3
"""Replay test for the sample filter test report.

Recomputes the optimal error variance P for the matched-variance tau sweep
(lambda = Sigma = v = 1) from the governing equation

    ((1 - tau)^2 / tau) * P^2 + 8P - 4 = 0        (positive root)

and checks every grid point against the accuracy limit P <= 0.40, the same
grid and limit as sample-filter-test-report.pdf and sweep-results.csv.

Run:  python3 replay-test.py
Exit code 0 means the recomputed table matches the published sample table
and the failure window is present as documented. A filter change that
removes the window will change the FAIL rows below; that is the regression
signal this test exists to surface.
"""
import math, sys

LAM = SIG = V = 1.0
TOL = 0.40
GRID = [0.05, 0.1, 0.125, 0.177, 0.25, 0.5, 1.0, 2.0, 4.0, 5.657, 8.0, 10.0, 20.0]
EXPECTED_FAILS = {0.177, 0.25, 0.5, 1.0, 2.0, 4.0, 5.657}

def P(tau):
    A = (1 - LAM * tau) ** 2 / tau
    B = 4 * (SIG + LAM * V)
    C = 4 * SIG * V
    return 2 * C / (B + math.sqrt(B * B + 4 * A * C))

def main():
    fails = set()
    print(f"{'tau':>8} {'P':>8}  result (limit {TOL})")
    for tau in GRID:
        p = P(tau)
        ok = p <= TOL
        if not ok:
            fails.add(tau)
        print(f"{tau:>8g} {p:>8.4f}  {'pass' if ok else 'FAIL'}")
    if fails == EXPECTED_FAILS:
        print("\nWindow present as documented: bounded window, edges bracketed by "
              "(0.125, 0.177) and (5.657, 8).")
        return 0
    print(f"\nCHANGED: failing settings are now {sorted(fails)}, expected {sorted(EXPECTED_FAILS)}.")
    print("If every previously failing setting now passes, the observed failure has been "
          "resolved at the tested settings; refinement between grid points decides whether "
          "a narrower window remains.")
    return 1

if __name__ == "__main__":
    sys.exit(main())

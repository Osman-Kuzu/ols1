"""ols1

A straight line through noisy pairs needs an explicit fit. ols1 is ordinary least squares in one variable.

Standard library only. No network calls.
"""
import sys

def ols(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("shape")
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    varx = sum((x - mx) ** 2 for x in xs)
    if varx == 0:
        raise ValueError("zero variance in x")
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = cov / varx
    intercept = my - slope * mx
    return slope, intercept


def r_squared(xs, ys):
    slope, intercept = ols(xs, ys)
    mean_y = sum(ys) / len(ys)
    ss_tot = sum((y - mean_y) ** 2 for y in ys)
    if ss_tot == 0:
        return 1.0
    pred = [slope * x + intercept for x in xs]
    ss_res = sum((y - p) ** 2 for y, p in zip(ys, pred))
    return 1 - ss_res / ss_tot


def main():
    if len(sys.argv) > 1:
        try:
            xs = [float(p) for p in sys.argv[1].split(",")]
            ys = [float(p) for p in sys.argv[2].split(",")]
            print(ols(xs, ys))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python ols1.py XS YS\n")
            raise SystemExit(2)
        return

    print(ols([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]))



if __name__ == "__main__":
    main()

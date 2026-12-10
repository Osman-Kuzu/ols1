"""ols1

A straight line through noisy pairs needs an explicit fit. ols1 is ordinary least squares in one variable.

Standard library only. No network calls.
"""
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

def main():
    print(ols([1.0, 2.0, 3.0], [3.0, 5.0, 7.0]))


if __name__ == "__main__":
    main()

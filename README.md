# ols1

Ordinary least squares for one variable. Returns `(slope, intercept)` for `y = slope * x + intercept`.

```python
import ols1

ols1.ols([1.0, 2.0, 3.0], [3.0, 5.0, 7.0])  # (2.0, 1.0)
```

`python ols1.py` prints:

```
(2.0, 1.0)
```

## What it does

`slope = cov(x, y) / var(x)`, then `intercept = mean(y) - slope * mean(x)`. The points `(1, 3), (2, 5), (3, 7)` sit on `y = 2x + 1`, so the fit is exact.

Fewer than two points, mismatched lengths, or zero variance in `x` (a vertical stack) raise `ValueError`.

## Run the tests

```
python -m unittest test_ols1.py
```

## Limits

No predict step and no R². You have the line. Scoring new `x` values is unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python ols1.py 1,2,3 3,5,7
```

```
(2.0, 1.0)
```

The first argument is `x`, the second is `y`. No arguments still prints the example above.

`r_squared` on that same line is `1.0`.

# polynomial-horner

Evaluate a polynomial efficiently with Horner’s method.

## Python API

```python
from polynomial_horner import solve
value = solve(coefficients, x)
```

Provide coefficients in descending power order. For example, `[2, 0, 1]` represents `2x² + 1`.

```python
from polynomial_horner import solve
print(solve([2, 0, 1], 3))  # 19
```

The function returns the polynomial value and rejects an empty coefficient sequence.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```

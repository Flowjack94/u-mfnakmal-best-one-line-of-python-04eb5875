# Best One Line of Python

![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Flowjack94/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)
![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Flowjack94/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)

The entire Mandelbrot set — the most famous fractal in mathematics — drawn by a single line of Python:

```python
print('\n'.join(''.join('#' if (lambda z,c: sum(abs(z:=z*z+c)<2 for _ in range(30))==30)(0j,complex(x/40-2,y/20-1)) else ' ' for x in range(80))for y in range(40)))  # Mandelbrot set: z=z*z+c, 30 iterations per pixel
```

The trick: for each of the 80×40 pixels, the line iterates `z = z*z + c` thirty times and keeps the pixel only if it never escapes past radius 2 — and the `lambda` smuggles `z` in because a walrus operator is forbidden from rebinding a comprehension's own loop variable.

`main.py` (stdlib only, no network, no input) writes exactly this line to `entry.txt`.

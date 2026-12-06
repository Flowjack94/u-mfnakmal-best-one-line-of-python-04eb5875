# Best One Line of Python

![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Flowjack94/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)
![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Flowjack94/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)

The entire Mandelbrot set — the most famous fractal in mathematics — drawn by a single line of Python, shaded in ten characters so the picture has depth:

```python
print('\n'.join(''.join(' .:-=+*#%@'[(lambda z,c:sum(abs(z:=z*z+c)<2 for _ in range(30)))(0j,complex(x/40-2,y/20-1))*9//30]for x in range(80))for y in range(40)))  # Mandelbrot set, 10 shades of escape speed: z=z*z+c, 30 iterations per pixel
```

The trick: for each of the 80×40 pixels, the line iterates `z = z*z + c` thirty times and counts how many iterations pass before the point escapes past radius 2 — that count picks one of ten shades (`' .:-=+*#%@'`), so the set's solid heart (`@`) is ringed by a glowing halo of escape speed instead of flat ink — and the `lambda` smuggles `z` in because a walrus operator is forbidden from rebinding a comprehension's own loop variable.

`main.py` (stdlib only, no network, no input) writes exactly this line to `entry.txt`.

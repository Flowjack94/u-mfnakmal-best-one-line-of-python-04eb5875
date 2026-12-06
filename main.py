import os

# The Mandelbrot set, drawn by one line of Python: for each of 80x40 pixels,
# iterate z = z*z + c thirty times; the count of iterations before escape
# picks one of ten shades, so the picture has depth instead of flat ink.
# The lambda carries z because a walrus may not rebind a comprehension variable.
LINE = r"print('\n'.join(''.join(' .:-=+*#%@'[(lambda z,c:sum(abs(z:=z*z+c)<2 for _ in range(30)))(0j,complex(x/40-2,y/20-1))*9//30]for x in range(80))for y in range(40)))  # Mandelbrot set, 10 shades of escape speed: z=z*z+c, 30 iterations per pixel"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

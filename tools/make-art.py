# Draws the header bands of the wavelet plug-in pages (img/grain.svg for
# gimp-wavelet-denoise, img/edges.svg for gimp-wavelet-sharpen).
# Usage: python3 tools/make-art.py DIR, where DIR holds both gh-pages worktrees.
# img/og.png is a screenshot of tools/og.html at 1200 x 630.
import math, random, sys, os
P = sys.argv[1]
# denoise: chroma grain band, density fades left to right
random.seed(4235)
W, H = 1600, 150
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
cols = ['#b4483a', '#3d6e8c', '#6b8a3c', '#8a7f6e']
for i in range(3600):
    x = random.random() * W
    keep = (1 - x / W) ** 1.2
    if random.random() > keep: continue
    y = random.random() * H
    r = random.choice((0.9, 1.2, 1.6))
    c = random.choice(cols)
    o = 0.35 + 0.55 * random.random() * keep
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" fill-opacity="{o:.2f}"/>')
out.append('</svg>')
os.makedirs(f'{P}/gimp-wavelet-denoise/img', exist_ok=True)
open(f'{P}/gimp-wavelet-denoise/img/grain.svg', 'w').write('\n'.join(out))

# sharpen: edges from soft to crisp
os.makedirs(f'{P}/gimp-wavelet-sharpen/img', exist_ok=True)
W, H = 1600, 150
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', '<defs>']
n = 24
for k in range(n):
    sd = 9 * (1 - k / (n - 1)) ** 2
    o.append(f'<filter id="b{k}" x="-50%" y="-10%" width="200%" height="120%"><feGaussianBlur stdDeviation="{sd:.2f} 0"/></filter>')
o.append('</defs>')
step = W / n
for k in range(n):
    x = k * step + step * 0.3
    w = step * 0.22
    o.append(f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="{H}" fill="#8a3510" fill-opacity="0.11" filter="url(#b{k})"/>')
o.append('</svg>')
open(f'{P}/gimp-wavelet-sharpen/img/edges.svg', 'w').write('\n'.join(o))

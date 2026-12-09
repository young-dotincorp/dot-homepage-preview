import math, re
INK, SIDE, TOP, DARK, DARK2, ACC = '#2a2a2c', '#f1efea', '#ffffff', '#2a2a2c', '#3a3a3d', '#f15b2b'
C, S = math.cos(math.radians(30)), 0.5
class Iso:
    def __init__(s, k=2.0): s.k, s.out = k, []
    def P(s, x, y, z): return (300 + (x - y) * C * s.k, 500 + (x + y) * S * s.k - z * s.k)
    def poly(s, pts, fill, stroke=INK, sw=1.2):
        d = ' '.join(f'{a:.1f},{b:.1f}' for a, b in (s.P(*p) for p in pts))
        s.out.append(f'<polygon points="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>')
    def line(s, a, b, stroke=INK, sw=1.2):
        (x1, y1), (x2, y2) = s.P(*a), s.P(*b)
        s.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>')
    def dot(s, p, r, fill):
        a, b = s.P(*p); s.out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{r}" fill="{fill}"/>')
    def box(s, x0, x1, y0, y1, z0, z1, top=TOP, front=TOP, side=SIDE):
        s.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top)
        s.poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], front)
        s.poly([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side)
    def svg(s, label, pad=12):
        nums = [tuple(map(float, m)) for m in re.findall(r'(-?[\d.]+),(-?[\d.]+)', ' '.join(s.out))]
        nums += [(float(a), float(b)) for a, b in re.findall(r'cx="(-?[\d.]+)" cy="(-?[\d.]+)"', ' '.join(s.out))]
        X = [a for a, b in nums]; Y = [b for a, b in nums]
        vb = f'{min(X)-pad:.0f} {min(Y)-pad:.0f} {max(X)-min(X)+2*pad:.0f} {max(Y)-min(Y)+2*pad:.0f}'
        w, h = vb.split()[2:]
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" role="img" aria-label="{label}">{"".join(s.out)}</svg>'
BR8 = {1: (0, 0), 2: (0, 1), 3: (0, 2), 7: (0, 3), 4: (1, 0), 5: (1, 1), 6: (1, 2), 8: (1, 3)}

"""Shared parts of the Eldar remakes, in the style of portal.py (bld_support_portal): bone over black wraithbone, oval red
gems in gold bezels, ribbed channels, stepped plinths, swept horns.

    from kit import *
    from common_eldar import *
    K = Kit("eldar", "bld_x"); mats(K)

Blade is the main shape: a curved horn or wing between an inner and an outer curve, lens-shaped in section."""
from stagekit import *


def mats(K, scale=1.0, *more):
    """bone, dark, gem, trim as on the support portal; more = any of 'stone', 'cloth', 'field', 'blue', 'glass', 'hot'."""
    up = (1, 1, .22)
    K.mat("bone", (190, 170, 138), (158, 136, 106), (224, 210, 182), .46, bump=.3, scale=.9 * scale, grain=up)
    K.mat("dark", (60, 56, 58), (46, 44, 47), (110, 104, 104), .40, bump=.25, scale=1.3 * scale, grain=up, dirt=.5)
    K.mat("gem", (150, 14, 14), (84, 5, 8), (196, 40, 32), .14, bump=0, scale=2.6 * scale, glow=.35, dirt=.3, wear=.3)
    K.mat("trim", (150, 116, 66), (108, 80, 44), (206, 172, 112), .38, .85, .15, 2 * scale)
    if "stone" in more:
        K.mat("stone", (84, 78, 71), (56, 52, 49), (128, 119, 106), .8, bump=.6, scale=.7 * scale, grain=(1.4, 1.4, .12))
    if "cloth" in more:
        K.mat("cloth", (44, 38, 40), (30, 26, 30), (74, 64, 62), .85, bump=.5, scale=2, grain=(3, 3, .4), wear=.2)
    if "field" in more:
        K.mat("field", (134, 108, 72), (104, 82, 54), (164, 136, 96), .85, bump=.5, scale=2, grain=(3, 3, .4), wear=.2)
    if "blue" in more:
        K.mat("blue", (40, 62, 104), (28, 42, 74), (70, 96, 142), .7, scale=2, wear=.2)
    if "glass" in more:
        K.mat("glass", (150, 152, 154), (104, 106, 110), (190, 192, 194), .25, bump=.1, scale=2 * scale)


def tally(K, name):
    """Prints how many triangles came in since the last call: for finding what eats the budget (read the .log)."""
    n = sum(len(f.verts) - 2 for f in K.bm.faces)
    print("TALLY", name, n - getattr(K, "_tally", 0))
    K._tally = n


# ---- gems, ribbons, small parts ----------------------------------------------------------------------------------------
def gem(K, c, nrm, r, up=(0, 0, 1), long=1.3, n=12, sink=.25, low=False):
    """Oval gem in a gold bezel at c, looking along nrm, long axis along up. low = cheap one for rows (90 triangles)."""
    c = Vector(c)
    with K.at(aim(c, c + Vector(nrm), up), scale(r, r * long, r)):
        if low:
            K.revolve([(1.32, -sink), (1.32, .16, "trim"), (1.04, .26, "trim"), (.98, .22, "gem"), (.62, .56, "gem"), (.05, .66, "gem")], "trim", max(8, n - 4))
        else:
            K.revolve([(1.34, -sink), (1.32, .16, "trim"), (1.12, .26, "trim"), (1.0, .10, "trim"), (.94, .28, "gem"),
                       (.66, .54, "gem"), (.05, .69, "gem")], "trim", n)


def flat(z=0.0):
    return lambda u, w, v: (u, v, z + w)


def ribbon(K, P, w, h, mat, pos=None, n=22, thin=.12, sink=.3):
    """Raised, rounded stroke that thins out to both ends. P = 2D points; pos(u, w, v) puts them on a surface, w = height over it."""
    pos = pos or flat()
    P = [Vector(p) for p in P]
    L = []
    for i in range(n):
        t = i / (n - 1)
        c, a, b = spline(P, t), spline(P, max(t - .02, 0)), spline(P, min(t + .02, 1))
        d = (b - a).normalized()
        s = Vector((-d.y, d.x))
        ww = w * (thin + (1 - thin) * sin(pi * min(max(t, .02), .98)) ** .6)
        L.append([pos(c.x + s.x * ww * x, h * y, c.y + s.y * ww * x) for x, y in ((-1, -sink), (-.72, .8), (0, 1), (.72, .8), (1, -sink))])
    K.loft(L, mat)


def rune(K, s, h, mat, pos=None, gemmed=True, n=16):
    """The craftworld eye-rune of the support portal, about 1.3 s wide."""
    q = lambda P: [(x * s, y * s) for x, y in P]
    for P, w in (([(-.62, .02), (-.30, .27), (.08, .30), (.45, .12), (.66, -.04)], .055), ([(-.62, .02), (-.30, -.16), (.05, -.20), (.36, -.10), (.66, -.04)], .045),
                 ([(-.24, -.15), (-.30, -.38), (-.22, -.58), (-.06, -.62)], .05), ([(.16, -.18), (.22, -.40), (.42, -.50), (.62, -.42)], .045),
                 ([(-.52, .28), (-.16, .50), (.30, .46), (.62, .26)], .05)):
        ribbon(K, q(P), w * s, h, mat, pos, n)
    if gemmed:
        p = pos or flat()
        a, b, c = Vector(p(.02 * s, 0, .05 * s)), Vector(p(.02 * s, .1, .05 * s)), Vector(p(.02 * s, 0, .15 * s))
        gem(K, a, b - a, .085 * s, c - a, 1.0, 12, low=True)


def oval(rx, ry, p=.62, n=28, cx=0.0, cy=0.0):
    return [(cx + rx * spow(cos(2 * pi * k / n), p), cy + ry * spow(sin(2 * pi * k / n), p)) for k in range(n)]


def collar(K, rx, ry, z0, z1, mat, p=.62, n=26, cap=True):
    """One smooth step of a socket: superellipse with a rounded upper edge."""
    L = []
    for g, z in ((1.05, z0), (1.05, z0 + (z1 - z0) * .45), (1.0, z0 + (z1 - z0) * .85), (.94, z1), (.80, z1)):
        L.append([(x, y, z) for x, y in oval(rx * g, ry * g, p, n)])
    K.loft(L, mat, caps=(False, cap))


def socket(K, rx, ry, z=0.0, h=.5, n=26):
    """The three-step foot of a horn: bone, gold, black."""
    collar(K, rx * 1.18, ry * 1.32, z - .05, z + h * .42, "bone", n=n)
    collar(K, rx * 1.07, ry * 1.14, z + h * .3, z + h * .74, "trim", n=n)
    collar(K, rx, ry, z + h * .6, z + h, "dark", n=n)


def pill(K, x, y, w, d, z, h, mat, r=None, b=.015, seg=2):
    """Small raised block with round corners on the local xy plane."""
    K.plate(rect(w, d, x, y), [(0, z - .02, mat), (0, z + h - b, mat), (b, z + h, mat)], r if r is not None else min(w, d) * .3, seg)


def slot(K, x, y, w, d, z, h=.03):
    """Bone plaque with a dark slit."""
    pill(K, x, y, w, d, z, h, "bone", d * .45, h * .5, 3)
    pill(K, x, y, w * .76, d * .3, z + h * .8, h * .7, "dark", d * .12, h * .3, 2)


def glyphs(K, w, d, z, h, n=7, x=0.0, y=0.0):
    """A line of black and gold script blocks along x."""
    rel = [K.rng.choice((.9, .55, .7, 1.1)) for _ in range(n)]
    s, u = sum(rel) + .25 * (n - 1), -.5
    for i, a in enumerate(rel):
        pill(K, x + (u + a / s / 2) * w, y, a / s * w, d, z, h, "dark" if i % 2 else "trim", d * .2, h * .35)
        u += (a + .25) / s


def channel(K, L, w, z, n=9, every=4, frame="bone"):
    """Ribbed channel along +y from the origin, length L: raised frame, dark bed, blocks across."""
    b = w * .3
    q = rect(w, L, 0, L / 2)
    K.plate(q, [(-b, z - .03, frame), (-b, z + .025, frame), (-b * .7, z + .045, frame), (-.012, z + .045, frame), (0, z + .005, "dark")], w * .15, 3)
    for i in range(n):
        pill(K, 0, (i + .7) * L / (n + .4), w * .7, L / n * .56, z + .005, .045, "trim" if i % every == 1 else "dark", .02)


def dome(K, c, rx, ry, h, n=28, ribs=12, boss="gem"):
    """The ribbed generator dome of the lobes: bone rim, black dome, gold ring, gem."""
    with K.at(T(*c)):
        K.revolve([(1.16, -.02), (1.14, .20 * h, "bone"), (1.06, .28 * h, "bone"), (1.02, .14 * h, "dark"), (.97, .14 * h, "dark"), (.93, .36 * h, "dark"),
                   (.80, .58 * h, "dark"), (.70, .68 * h, "dark"), (.68, .60 * h, "trim"), (.62, .62 * h, "trim"), (.60, .74 * h, "dark"),
                   (.45, .83 * h, "dark"), (.32, .90 * h, "dark"), (.30, .83 * h, "dark"), (.27, .83 * h, boss), (.17, .95 * h, boss), (.04, h, boss)], "bone", n, rx, ry)
        for i in range(ribs):
            a = 2 * pi * (i + .5) / ribs
            d = Vector((rx * cos(a), ry * sin(a), 0))
            K.ball(d * .80 + Vector((0, 0, .53 * h)), (min(rx, ry) * .2, min(rx, ry) * .036, .16 * h), "dark", 6, 4, rz(degrees(atan2(d.y, d.x))))


def boss(K, r, n=24, face="bone", h=1.0):
    """Round housing on a horn's flank, on the local xy plane: black ring, gold line, bone button."""
    K.revolve([(r, -.1 * r), (r, .26 * r * h, "dark"), (.95 * r, .35 * r * h, "dark"), (.84 * r, .38 * r * h, "dark"), (.80 * r, .33 * r * h, "trim"), (.75 * r, .33 * r * h, "trim"),
               (.71 * r, .39 * r * h, "dark"), (.50 * r, .46 * r * h, "dark"), (.47 * r, .41 * r * h, "dark"), (.41 * r, .41 * r * h, "dark"),
               (.38 * r, .48 * r * h, face), (.22 * r, .54 * r * h, face), (.04 * r, .56 * r * h, face)], "dark", n)


def wand(K, a, b, r=.05, n=10):
    """Thin mast with gold rings and a bone tip."""
    a, b = Vector(a), Vector(b)
    L = (b - a).length
    with K.at(aim(a, b)):
        K.revolve([(1.7 * r, -.05 * L), (1.7 * r, .12 * L, "dark"), (r, .15 * L, "dark"), (.85 * r, .45 * L, "dark"), (1.25 * r, .47 * L, "trim"), (1.25 * r, .53 * L, "trim"),
                   (.8 * r, .55 * L, "dark"), (.72 * r, .8 * L, "dark"), (1.25 * r, .82 * L, "trim"), (1.3 * r, .86 * L, "trim"), (r, .88 * L, "bone"),
                   (1.05 * r, .95 * L, "bone"), (.05 * r, L, "bone")], "dark", n)


# ---- horns and wings ---------------------------------------------------------------------------------------------------
class Blade:
    """IN, OU = 2D points (u, v) of the inner and outer edge, equally many; WI = half thickness per point.
    pos(u, w, v) -> 3D, w = thickness direction; default (u, w, v): u outwards, v up."""

    def __init__(self, K, IN, OU, WI, pos=None):
        self.K, self.IN, self.OU = K, IN, OU
        self.WI = [(w, 0) for w in WI]
        self.pos = pos or (lambda u, w, v: (u, w, v))

    def frame(self, t):
        return spline(self.IN, t), spline(self.OU, t), max(spline(self.WI, t)[0], .004)

    @staticmethod
    def _v(x, t):
        return x(t) if callable(x) else x

    def section(self, t, f0, f1, wide, n, p, extra=0.0):
        i, o, w = self.frame(t)
        f0, f1 = self._v(f0, t), self._v(f1, t)
        d = (o - i).normalized()
        a, b = i.lerp(o, f0) - d * extra, i.lerp(o, f1) + d * extra
        c, h = (a + b) / 2, (b - a) / 2
        L = []
        for k in range(n):
            u = 2 * pi * k / n
            q = c + h * spow(cos(u), p)
            L.append(self.pos(q.x, w * wide * spow(sin(u), p), q.y))
        return L

    def skin(self, mat, f0=0.0, f1=1.0, wide=1.0, t0=0.0, t1=1.0, N=26, n=16, p=.8, extra=0.0, ends=(1.0, 1.0)):
        """One closed skin over the share f0..f1 of the depth, t0..t1 of the length. ends = how much of the width is left at the ends
        (under 1: the end is rounded off)."""
        L = []
        for i in range(N + 1):
            s = i / N
            g = 1.0
            for e, x in ((ends[0], s), (ends[1], 1 - s)):
                if e < 1:
                    q = min(x * 6, 1)
                    g = min(g, e + (1 - e) * sqrt(max(0, 1 - (1 - q) ** 2)))
            t = t0 + (t1 - t0) * s
            a, b = self._v(f0, t), self._v(f1, t)
            k = (b - a) * (1 - g) * .5
            L.append(self.section(t, a + k, b - k, self._v(wide, t) * (.6 + .4 * g if g < 1 else 1), n, p, extra))
        self.K.loft(L, mat)

    def panels(self, mat, f0, f1, wide, cuts, N=5, n=12, p=.55, gap=.008, edge=.05, seam=None):
        """Inlaid plates that follow the blade, with narrow gaps between: cuts = t values. seam = material showing in the gaps."""
        for a, b in zip(cuts, cuts[1:]):
            a, b = a + gap, b - gap
            e = min(.012, (b - a) * .1)
            L = []
            for t, g in [(a, 1)] + [(a + e + (b - a - 2 * e) * i / N, 0) for i in range(N + 1)] + [(b, 1)]:
                x, y = self._v(f0, t), self._v(f1, t)
                L.append(self.section(t, x + (y - x) * edge * g, y - (y - x) * edge * g, self._v(wide, t) * (1 - .14 * g), n, p))
            self.K.loft(L, mat)
        if seam:
            self.skin(seam, lambda t: self._v(f0, t) + .04, lambda t: self._v(f1, t) - .04, lambda t: self._v(wide, t) * .9, cuts[0] + .02, cuts[-1] - .02, N * (len(cuts) - 1), n, p)

    def half(self, t, f, f0=0.0, f1=1.0, wide=1.0, p=.8):
        """Half thickness of that skin at depth f."""
        f0, f1 = self._v(f0, t), self._v(f1, t)
        c = min(abs((2 * f - f0 - f1) / (f1 - f0)), .98)
        return self.frame(t)[2] * self._v(wide, t) * (1 - c ** (2 / p)) ** (p / 2)

    def at(self, t, f, w):
        i, o, _ = self.frame(t)
        c = i.lerp(o, f)
        return Vector(self.pos(c.x, w, c.y))

    def gem(self, t, f, r, side=1, over=(0.0, 1.0, 1.0, .8), long=1.3, n=12, low=False, lift=0.0):
        """Gem on the flank (side = 1 or -1), long axis along the blade; over = (f0, f1, wide, p) of the skin it sits on."""
        w = self.half(t, f, *over) + lift
        c, e = self.at(t, f, side * w), .04
        up = self.at(min(t + e, 1), f, side * w) - self.at(max(t - e, 0), f, side * w)
        gem(self.K, c, self.at(t, f, side * (w + .1)) - c, r, up, long, n, low=low, sink=.6)

    def on_side(self, side=1, over=(0.0, 1.0, 1.0, .8)):
        """pos function for ribbon(): u = t, v = f."""
        return lambda u, w, v: tuple(self.at(min(max(u, 0), 1), v, side * (self.half(min(max(u, 0), 1), v, *over) + w)))

    def ribs(self, t0, t1, n, mat="dark", f=0.0, wide=.62, out=.035, r=.07, h=.04):
        """Ribs across the inner (f=0) or outer (f=1) edge."""
        for k in range(n):
            t = t0 + (t1 - t0) * k / max(n - 1, 1)
            i, o, w = self.frame(t)
            d = (o - i).normalized() * (-1 if f < .5 else 1)
            up = Vector((-d.y, d.x))
            c = i.lerp(o, f) + d * out
            L = []
            for a in range(4):
                v = -pi / 2 + pi * (a + .35) / 3.7
                L.append([self.pos(c.x + d.x * r * cos(q) * cos(v) + up.x * h * sin(v), w * wide * sin(q) * cos(v), c.y + d.y * r * cos(q) * cos(v) + up.y * h * sin(v)) for q in (2 * pi * j / 8 for j in range(8))])
            self.K.loft(L, mat)

    def fins(self, t0, dt, n, size=.5, shrink=.075, mat="dark", wide=.8, up=.68, root=.16, thick=.17, lean=1.8, steps=5, ns=10):
        """Overlapping thorns on the outer edge, each one over the next: the silhouette of the portal's horns."""
        for i in range(n):
            t, g = t0 + dt * i, (1 - shrink * i) * size / .5
            a, o, w = self.frame(t)
            o2 = self.frame(min(t + .02, 1))[1]
            d, q = (o - a).normalized(), (o2 - o)
            q = q.normalized() if q.length > 1e-6 else Vector((-d.y, d.x))
            L = []
            for j in range(steps + 1):
                s = j / steps
                c = o - d * root * g + d * (.50 * g * s) + q * (.50 * up * g * s ** lean)
                tk, wd = thick * g * (1 - s) ** .65 + .008, w * wide * (1 - s) ** .5 + .008
                L.append([self.pos(c.x + q.x * tk * spow(cos(x), .8), wd * spow(sin(x), .8), c.y + q.y * tk * spow(cos(x), .8)) for x in (2 * pi * k / ns for k in range(ns))])
            self.K.loft(L, mat)


def thorn(K, B, t0, t1, tip, mat="dark", wide=.8, sink=.10, bulge=.10, bite=.40, N=8, n=10):
    """Shark-fin thorn on the outer edge of blade B: root from t0 to t1, tip = (u, v). Full below, bitten out above: bite = share of
    the root's height left halfway."""
    (i0, a, w0), (i1, b, w1) = B.frame(t0), B.frame(t1)
    tip = Vector(tip)
    a, b = a - (a - i0).normalized() * sink, b - (b - i1).normalized() * sink
    m = (a + b) / 2
    out = (tip - m).normalized()
    q = Vector((-out.y, out.x))
    q = q if q.dot(b - a) > 0 else -q
    w = (w0 + w1) / 2 * wide
    lo = [a, a.lerp(tip, .5) - q * bulge * (tip - a).length, a.lerp(tip, .8) - q * bulge * .55 * (tip - a).length, tip]
    gap, La = abs((b - a).dot(q)), (tip - a).length                     # the upper edge keeps its distance from the lower one
    hi = [b, a.lerp(tip, .46) - q * (bulge * .95 * La - gap * bite), a.lerp(tip, .8) - q * (bulge * .55 * La - gap * .17), tip + q * .012]
    Blade(K, lo, hi, [w, w * .72, w * .42, .010], B.pos).skin(mat, N=N, n=n, p=.7)


def cloth(K, w, h, mats_, pos, nx=10, nz=12, thick=.02, hem=.1, point=.25, wave=.05):
    """Hanging cloth on pos(u, w, v): u across, v down from 0. mats_ = (border, field). Lower edge runs to a point."""
    def P(i, j, s):
        x, t = (i / nx - .5) * 2, j / nz
        v = -t * (h - point * abs(x) ** 1.3)
        return pos(x * w / 2, s * thick / 2 + wave * t * sin(x * 4 + t * 3), v)
    V = [P(i, j, s) for s in (-1, 1) for j in range(nz + 1) for i in range(nx + 1)]
    m, N, F, M = nx + 1, (nx + 1) * (nz + 1), [], []
    for j in range(nz):
        for i in range(nx):
            q = (j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i)
            c = mats_[0] if i in (0, 1, nx - 1, nx - 2) or j in (0, nz - 1) else mats_[1]
            F += [q, tuple(k + N for k in q[::-1])]
            M += [c, c]
    e = [i for i in range(m)] + [j * m + nx for j in range(1, nz + 1)] + [nz * m + i for i in range(nx - 1, -1, -1)] + [j * m for j in range(nz - 1, 0, -1)]
    F += [(a, e[(k + 1) % len(e)], e[(k + 1) % len(e)] + N, a + N) for k, a in enumerate(e)]
    M += [mats_[0]] * len(e)
    K.emit(V, F, M)


from eldar_stage import Kit                                        # last: the kit with construction, work and webway light

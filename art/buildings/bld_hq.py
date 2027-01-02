"""Craftworld headquarters: three swept wing walls one behind the other on a boomerang-shaped foundation, webway passage
through the middle. The front looks to -x; the building is mirrored in y."""
from common_eldar import *

K = Kit("eldar", "bld_hq")
mats(K, .9, "stone", "cloth", "field", "blue")

# ---- foundation: stands 2 m in the ground, its deck is z = 0 ----------------------------------------------------------
half = [(1.74, 6.74), (.56, 6.74), (-1.62, 1.24), (-1.30, .98), (-1.08, .55)]
poly = [(1.12, 0), (1.17, 1.3)] + half + [(-1.0, 0)] + [(x, -y) for x, y in half[::-1]] + [(1.17, -1.3)]
K.plate(poly, [(0, -1.96, "stone"), (0, -1.72, "stone"), (.07, -1.64, "stone"), (.10, -.74, "stone"), (.03, -.62, "stone"), (0, -.52, "stone"),
               (0, -.40, "dark"), (.07, -.36, "dark"), (.07, -.31, "trim"), (.03, -.28, "trim"), (-.02, -.25, "bone"), (-.03, -.12, "bone"), (0, -.05, "bone"), (.06, 0, "bone"),
               (.12, 0, "bone"), (.135, -.05, "dark"), (.175, -.05, "dark"), (.19, .02, "bone")], .10, 3)


def wall(a, b, n, h0=-1.96, h1=-.42):
    """Grown buttresses and sunken slits along one side of the foundation."""
    a, b = Vector((*a, 0)), Vector((*b, 0))
    d = (b - a).normalized()
    out = Vector((d.y, -d.x, 0))
    for i in range(n):
        c = a.lerp(b, (i + .5) / n)
        with K.at(Matrix((d, out, (0, 0, 1))).transposed().to_4x4()):        # local: x along the wall, y outwards
            q = Vector((c.dot(d), c.dot(out), 0))
            L = []
            for z, w, o in ((h0, .30, .03), (h0 + .35, .22, -.02), (h0 + .8, .15, -.04), (h0 + 1.2, .19, -.01), (h1 + .06, .34, .05)):
                L.append([(q.x + w * cos(v), q.y - .08 + (.09 + o) * spow(sin(v), .8) * 1.4, z) for v in (2 * pi * k / 8 for k in range(8))])
            K.loft(L, "stone")
        if i < n - 1:
            m = a.lerp(b, (i + 1) / n) + Vector((0, 0, -1.2))
            with K.at(aim(m - out * .11, m + out)):
                K.plate(oval(.07, .42, .8, 8), [(-.02, -.02, "stone"), (0, .05, "stone"), (.03, .02, "dark")], .02, 1)


for s in (1, -1):
    with K.at(scale(1, s, 1)):                                      # the outline runs counter-clockwise: outside is to the right
        wall((1.17, 1.3), (1.74, 6.74), 4)
        wall((1.74, 6.74), (.56, 6.74), 1)
        wall((.56, 6.74), (-1.62, 1.24), 4)

# ---- deck ---------------------------------------------------------------------------------------------------------------
fa = degrees(atan2(-5.50, -2.18))                                  # direction of the front edge
edge = lambda y: .56 - (6.74 - y) * 2.18 / 5.5
for s in (1, -1):
    with K.at(scale(1, s, 1)):
        for y in (1.62, 3.55, 5.35):
            gem(K, (edge(y) + .37, y, .01), (0, 0, 1), .15, (-2.18, -5.5, 0), 1.35)
        gem(K, (1.42, 6.42, .01), (0, 0, 1), .13, (0, 1, 0), 1.2)
        for y in (2.60, 4.50):                                      # the three slits between the gems
            with K.at(T(edge(y) + .40, y, 0), rz(fa)):
                for i in (-1, 0, 1):
                    pill(K, i * .17, 0, .13, .40, .01, .03, "bone", .05)
                    pill(K, i * .17, 0, .05, .32, .035, .02, "dark", .02, .008)
        with K.at(T(edge(6.05) + .36, 6.05, 0), rz(fa)):
            glyphs(K, .62, .15, .01, .035, 5)
        for x, y in ((1.42, 5.0), (1.12, 2.0)):                     # script along the back edge
            with K.at(T(x, y, 0), rz(84)):
                glyphs(K, 1.2, .13, .01, .035, 7)


# ---- the three walls ------------------------------------------------------------------------------------------------------
def wing(s, x0, slope):
    """Upright sheet across the building: u = distance from the middle, v = height; w > 0 looks to the front."""
    return lambda u, w, v: (x0 + slope * abs(u) - w, s * u, v)


MOU = [(6.62, .62), (5.35, 1.12), (4.05, 1.72), (2.85, 2.55), (1.98, 3.60), (1.42, 4.75), (1.02, 5.75), (.60, 6.62), (.50, 7.45), (.62, 8.25)]
MIN = [(6.72, -.06), (5.55, -.06), (4.35, -.06), (3.10, -.06), (1.55, -.02), (.95, 1.9), (.42, 3.6), (-.06, 5.2), (-.06, 6.8), (-.04, 8.05)]
MW = [.13, .20, .23, .25, .26, .25, .23, .21, .18, .13]
ROU = [(5.42, .42), (4.35, .82), (3.25, 1.38), (2.35, 2.15), (1.78, 3.05), (1.42, 4.0), (1.18, 4.80), (1.06, 5.35), (1.16, 5.90)]
RIN = [(5.46, -.06), (4.05, -.06), (2.75, -.06), (1.45, -.04), (.82, 1.2), (.28, 2.35), (-.05, 3.5), (.04, 4.75), (1.10, 5.86)]
RW = [.10, .16, .19, .20, .20, .19, .16, .13, .02]
GOU = [(2.86, .0), (2.42, .72), (1.92, 1.62), (1.52, 2.70), (1.22, 3.85), (.98, 4.95), (.84, 5.85)]
GIN = [(1.06, .0), (.76, .72), (.42, 1.62), (.02, 2.62), (-.05, 3.50), (-.05, 4.50), (.22, 5.55)]
GW = [.22, .21, .20, .19, .17, .15, .06]
XM, XR, XG = (-.52, .215), (.42, .175), (-1.28, .26)

for s in (1, -1):
    # main wall
    B = Blade(K, MIN, MOU, MW, wing(s, *XM))
    B.skin("dark", N=30, n=14, p=.8)
    S = Blade(K, [(2.62, -.05), (2.00, .95), (1.55, 2.0), (1.15, 3.2), (.86, 4.3), (.70, 5.35)],              # its bone inlay, beside the gate
              [(3.42, -.05), (2.66, .98), (2.12, 2.05), (1.66, 3.2), (1.30, 4.35), (1.02, 5.45)], [.285] * 6, wing(s, *XM))
    S.panels("bone", 0, 1, 1, [0, .24, .46, .64, .82, .99], 3, 10)
    B.skin("dark", .93, 1.0, .9, .03, .60, 18, 8, .9, .035, (.2, .2))                         # rolled edge along the sweep
    for f, t0, t1, m in ((.80, .06, .43, "trim"), (.52, .05, .345, "dark"), (.34, .05, .315, "dark")):   # feather lines
        ribbon(K, [(t0, f), ((t0 + t1) / 2, f + .02), (t1, f + .05)], .020, .035, m, B.on_side(1), 14)
    for side in (1, -1):
        B.gem(.035, .55, .21, side, long=1.25)
        B.gem(.345, .66, .19, side, long=1.45)
        B.gem(.645, .72, .15, side, long=1.4)
    B.gem(.295, .74, .085, 1, low=True)
    B.gem(.40, .72, .085, 1, low=True)
    for i in range(7):                                                                         # the row along the foot
        B.gem(.075 + .034 * i, .155, .065, 1, long=1.2, low=True)
    for m, a, w in (("trim", .455, 1.12), ("bone", .467, 1.10), ("bone", .443, 1.10)):        # bands where the wing turns up
        B.skin(m, .56, 1.0, w, a, a + .007, 2, 12, .8, .03)
    P = wing(s, *XM)                                                                           # horns of the spire: crown, middle, shoulder
    for pts, r in (([(.10, 7.55), (.42, 7.95), (.72, 8.22), (1.02, 8.67)], [.34, .30, .20, .01]),
                   ([(.15, 6.15), (.50, 6.50), (.86, 6.72), (1.10, 7.18)], [.36, .32, .20, .01]),
                   ([(.60, 5.15), (.95, 5.42), (1.16, 5.58), (1.36, 5.98)], [.34, .26, .16, .01])):
        K.tube([P(u, 0, v) for u, v in pts], r, "dark", 12, 12, flat=.62)
        c = Vector(P(pts[1][0], 0, pts[1][1]))
        for side in (1, -1):
            gem(K, c + Vector((-side * r[1] * .56, 0, 0)), (-side, 0, 0), .11, (0, s * .7, .7), 1.35, sink=.5, low=True)
        a, b = Vector(P(*(pts[2][0], 0, pts[2][1]))), Vector(P(pts[3][0], 0, pts[3][1] + .02))
        K.tube([a, a.lerp(b, .5) + Vector((0, s * .035, -.05)), b], [r[2] * 1.08, r[2] * .66, .012], "bone", 10, 6, flat=.66)
    # rear wall, lower, with thorns on its edge
    R = Blade(K, RIN, ROU, RW, wing(s, *XR))
    R.skin("dark", N=24, n=14)
    S = Blade(K, [(1.12, -.05), (.82, 1.1), (.42, 2.3), (.12, 3.4), (.16, 4.55)], [(2.20, -.05), (1.78, 1.1), (1.38, 2.4), (1.12, 3.6), (.92, 4.85)], [.23, .23, .23, .21, .18], wing(s, *XR))
    S.panels("bone", 0, 1, 1, [0, .33, .64, .97], 4, 12)
    R.skin("dark", .92, 1.0, .9, .05, .52, 14, 8, .9, .03, (.2, .2))
    R.fins(.44, .085, 5, .80, .06, wide=.95, up=.8, root=.2)
    for side in (1, -1):
        R.gem(.05, .55, .13, side)
    R.gem(.31, .62, .14, -1, long=1.45)
    for i in range(4):
        R.gem(.13 + .045 * i, .30, .065, -1, low=True)
    # gate in front
    G = Blade(K, GIN, GOU, GW, wing(s, *XG))
    G.skin("dark", N=20, n=16)
    G.panels("bone", .06, .64, 1.2, [.045, .40, .66, .90], 6, 12)
    G.ribs(.05, .42, 9, "dark", 0, .8, .02, .06, .04)
    for t in (.85, .875, .90):
        G.skin("bone", .66, 1.0, 1.12, t, t + .010, 2, 10, .7, .02)
    for i, t in enumerate((.50, .59, .68, .77)):
        G.gem(t, .80, .085 - .006 * i, 1, long=1.35, low=True)
    G.gem(.27, .82, .10, 1, long=1.35)
    K.tube([G.at(.90, .6, 0), G.at(.965, .75, 0), G.at(1, .9, 0) + Vector((0, s * .10, .22))], [.15, .12, .01], "bone", 10, 8, flat=.7)
    c = (G.at(0, 0, 0) + G.at(0, 1, 0)) / 2                                                    # its foot
    with K.at(T(c.x, c.y, 0), rz(s * degrees(atan2(1, XG[1])))):
        collar(K, 1.06, .36, -.05, .16, "trim", .5)
        collar(K, 1.0, .30, .1, .27, "dark", .5)
        for x in (-.62, 0, .62):
            for sd in (1, -1):
                gem(K, (x, sd * (.385 - .04 * abs(x)), .07), (0, sd, .25), .05, (1, 0, 0), 1.4, low=True)
    # ribbed body between the walls: a leg on each side of the passage, one above it
    C = Blade(K, [(.72, -.05), (.66, .9), (.42, 1.7), (-.05, 2.35), (-.05, 3.4), (-.05, 4.6), (-.05, 5.2)],
              [(1.62, -.05), (1.52, .9), (1.24, 1.9), (1.0, 2.9), (.82, 3.8), (.60, 4.8), (.35, 5.3)], [.66, .66, .64, .60, .54, .42, .3], wing(s, -.36, .02))
    C.skin("dark", N=12, n=12, p=.6)
    for i in range(10):
        t = .07 + .083 * i
        C.skin("dark", .02, 1.0, 1.06, t - .014, t + .014, 1, 10, .6, .05)

# ---- middle: passage, steps, seam gems ---------------------------------------------------------------------------------------
for i, (x, r) in enumerate(((-1.02, .13), (-.62, .10), (-.22, .10), (.18, .10), (.56, .13))):      # vertebrae of the passage
    pts = [(x, -.74, -.02), (x, -.69, .8), (x, -.42, 1.6), (x, 0, 2.08), (x, .42, 1.6), (x, .69, .8), (x, .74, -.02)]
    K.tube(pts, r, ("bone", "dark", "trim", "dark", "bone")[i], 8 if i in (0, 4) else 6, 18)
for i in range(4):
    z = .05 * i
    K.plate(rect(.40, 1.40 - .04 * i, -1.02 + i * .34, 0), [(0, -.02, "bone"), (0, .04 + z, "bone"), (.03, .07 + z, "bone"), (.10, .07 + z, "bone"), (.115, .05 + z, "dark")], .1, 3)
K.plate(rect(1.0, 1.16, .72, 0), [(0, -.02, "bone"), (0, .19, "bone"), (.03, .22, "bone"), (.12, .22, "bone"), (.135, .19, "dark")], .1, 3)
xg = XG[0]
K.tube([(xg - .06, 0, 2.55), (xg - .12, 0, 3.4), (xg - .10, 0, 4.4), (xg - .04, 0, 5.3)], [.02, .06, .06, .02], "dark", 8, 12)
gem(K, (xg - .19, 0, 4.12), (-1, 0, 0), .23, (0, 0, 1), 1.7, 18, sink=.6)                         # the great gem of the gate
with K.at(T(xg - .19, 0, 3.22), rz(-90), rx(90)):
    rune(K, .42, .05, "trim", gemmed=False)
xr = XR[0]
K.tube([(xr + .06, 0, 2.4), (xr + .15, 0, 3.4), (xr + .14, 0, 4.4), (xr + .05, 0, 5.0)], [.02, .07, .06, .02], "dark", 8, 12)
gem(K, (xr + .20, 0, 4.0), (1, 0, 0), .19, (0, 0, 1), 1.7, 16, sink=.6)
xm = XM[0]                                                                                         # spine of the tower, both sides
SP = [(.16, 4.9), (.20, 6.2), (.17, 7.4), (.10, 8.35)]
for sd in (1, -1):
    K.tube([(xm - sd * d, 0, z) for d, z in SP], [.06, .13, .11, .03], "bone", 10, 14)
    for i in range(11):
        z = 7.0 + .115 * i if sd > 0 else 5.4 + .27 * i
        d = spline(SP, (z - 4.9) / 3.45)[0] + .09
        K.ball((xm - sd * d, 0, z), (.05, .10, .035), "dark", 8, 4)
K.spike((xm, 0, 8.05), (xm, 0, 8.62), .12, "bone")
gem(K, (xm - .31, 0, 6.62), (-1, 0, .1), .21, (0, 0, 1), 1.5, 18)

# ---- the banner ----------------------------------------------------------------------------------------------------------------
xb, zb = -1.58, 7.18
K.tube([(xm - .1, 0, 7.30), (xb, 0, zb), (-1.72, 0, zb - .02)], [.05, .035, .035], "dark", 8, 6)
K.ball((xm - .26, 0, 7.29), .10, "trim", 12, 6)
K.tube([(-1.68, 0, zb - .02), (-1.76, 0, zb - .02), (-1.90, 0, zb)], [.07, .06, .004], "bone", 8, 6)
K.mover("banner", (xb, 0, zb), axis=(0, 1, 0), sway=5, seconds=6)
with K.on("banner"):
    K.tube([(xb, -1.0, zb + .05), (xb, -.5, zb), (xb, 0, zb - .02), (xb, .5, zb), (xb, 1.0, zb + .05)], .035, "dark", 8, 12)
    for s in (1, -1):
        K.tube([(xb, s * .94, zb + .045), (xb, s * 1.04, zb + .07), (xb, s * 1.24, zb + .14)], [.075, .06, .004], "bone", 8, 6)
        K.ring((xb, s * .66, zb), .05, .02, "trim", (0, 1, 0), 10, 6)
    cloth(K, 1.22, 1.42, ("cloth", "field"), lambda u, w, v: (xb - w, u, zb - .03 + v))
    rune(K, .55, .03, "blue", lambda u, w, v: (xb - .035 - w, -u, zb - .72 + v))
K.finish()

"""The webway gate, also the webway portal: one great hooked arch on a long pointed base. gate(K). The arch stands in the plane
x = -.135 and hangs over the nose of the base (-y)."""
from eldar_more import *

X0 = -.135
IN = [(.42, .24), (.80, .92), (1.07, 1.50), (1.15, 2.10), (1.00, 2.62), (.60, 3.25), (.40, 3.90), (.02, 4.62), (-.55, 5.09), (-1.25, 5.25), (-1.82, 5.14), (-2.24, 4.95), (-2.515, 4.80)]
OU = [(2.70, .24), (2.52, 1.02), (2.06, 1.72), (1.86, 2.30), (1.66, 2.95), (1.24, 3.55), (1.05, 4.18), (.66, 4.85), (.26, 5.66), (-.45, 6.35), (-1.28, 5.98), (-1.98, 5.42), (-2.535, 4.83)]
WI = [.22, .215, .205, .195, .19, .185, .185, .19, .20, .19, .165, .125, .03]
F1 = [.56, .56, .42, .56, .52, .46, .60, .36, .34, .16, .28, .60, .8]


def pos(u, w, v):
    return (X0 + w, u, v)


def f1(t):
    return spline([(f, 0) for f in F1], t)[0]


def side_gem(K, B, t, f, r, over, long=1.4, n=16):
    for s in (1, -1):
        B.gem(t, f, r, s, over, long, n)


def machine(K, a, b, w, h, ribs, gems=4):
    """Ribbed black casing along a-b (in the arch's plane) with a row of small red lights on its open face (to the left of a-b)."""
    a, b = Vector(pos(a[0], 0, a[1])), Vector(pos(b[0], 0, b[1]))
    L = (b - a).length
    d = (b - a).normalized()
    out = Vector((0, -d.z, d.y))                                   # turned a quarter in the plane
    with K.at(aim(a, b, out)):                                     # y = out
        K.plate(rect(w, h), [(.02, 0, "dark"), (0, .03, "dark"), (0, L - .03, "dark"), (.02, L, "dark")], .04, 2)
        for i in range(ribs):
            z = .05 + (L - .10) * (i + .5) / ribs
            K.box((0, .0, z), (w + .035, h + .035, (L - .1) / ribs * .52), "dark", .012)
        with K.at(T(0, h / 2, 0), rx(-90)):                        # local z = out of the open face, y = back along the casing
            K.plate(rect(w * .42, L * .72, 0, -L / 2), [(-.015, -.02, "trim"), (-.015, .035, "trim"), (0, .035, "trim"), (.008, .018, "dark")], .02, 2)
            for i in range(gems):
                gem(K, (0, -L * (.20 + .60 * (i + .5) / gems), .018), (0, 0, 1), .030, (0, 1, 0), 1.4, 10, low=True)


def arch(K):
    B = Blade(K, IN, OU, WI, pos)
    over = (0, 1, 1, .6)
    B.skin("dark", t1=.985, N=52, n=18, p=.6)
    B.panels("bone", -.02, f1, 1.16, [.015, .155, .30, .425, .555, .70, .855], 8, 14, .5, .005)
    B.skin("bone", -.04, 1.05, 1.17, .862, 1.0, 9, 14, .6, .012)   # the bone point
    for t in (.872, .888, .904):
        B.skin("dark", .10, .92, 1.24, t, t + .007, 1, 12, .6)
    for s in (1, -1):                                              # gold line along the wavy seam, thin veins on the bone
        K.tube([B.at(t, f1(t) + .035, s * (B.half(t, f1(t) + .035, *over) + .004)) for t in [.02 + .80 * i / 26 for i in range(27)]], .020, "trim", 6, 52)
        for t0, t1, f in ((.035, .135, .28), (.175, .285, .22), (.33, .41, .30), (.575, .68, .24)):
            ribbon(K, [(t0, f), ((t0 + t1) / 2, f + .008), (t1, f)], .05, .014, "dark", B.on_side(s, (0, f1((t0 + t1) / 2), 1.16, .5)), 10)
    for s in (1, -1):                                              # the great gem of the crest, then one to every tooth
        gem(K, pos(-.36, s * .200, 5.80), (s, 0, 0), .175, (0, .12, 1), 1.65, 22, sink=.6)
    side_gem(K, B, .500, .80, .105, over)
    side_gem(K, B, .310, .82, .110, over)
    side_gem(K, B, .092, .84, .110, over)
    for t, f in ((.775, .62), (.665, .62), (.80, .62)):
        for s in (1, -1):
            B.gem(t, f, .040, s, over, 1.4, 10, low=True)
    gem(K, B.at(.085, 1.0, 0), (0, 1, .15), .11, (0, 0, 1), 1.4, 14, sink=.5)
    for ta, tb, tip in ((.055, .165, (2.86, 1.66)), (.235, .345, (2.20, 3.16)), (.425, .53, (1.52, 4.58)), (.60, .70, (.66, 5.86))):
        thorn(K, B, ta, tb, tip, wide=.84, bite=.74, N=10, n=14, bulge=.14)
    B.fins(.20, .018, 2, .20, .1, wide=.7, up=.8, root=.10, thick=.10)
    B.fins(.385, .018, 2, .20, .1, wide=.7, up=.8, root=.10, thick=.10)
    B.fins(.565, .018, 2, .20, .1, wide=.7, up=.8, root=.10, thick=.10)
    B.ribs(.775, .855, 6, "dark", 1, .60, .004, .05, .030)
    S = Blade(K, [(1.02, 2.72), (.66, 2.88), (.285, 2.965)], [(.60, 3.42), (.45, 3.20), (.275, 3.005)], [.215, .17, .02], pos)        # spur on the inner edge
    S.skin("bone", N=8, n=14, p=.55)
    for s in (1, -1):
        S.gem(.45, .5, .045, s, (0, 1, 1, .55), 1.2, 10, low=True)
        with K.at(aim(B.at(.625, .16, s * .232), B.at(.625, .16, s), B.at(.68, .16, 0) - B.at(.60, .16, 0))):                 # dark slit under the crest
            K.plate(oval(.045, .13, .5, 14), [(-.02, -.03, "bone"), (-.02, .010, "bone"), (0, .012, "bone"), (.008, -.0, "dark")], .02, 1)
    machine(K, (.26, 3.95), (-.47, 4.97), .26, .22, 11, 5)
    machine(K, (1.05, 2.04), (.74, 2.80), .25, .22, 9, 4)
    machine(K, (-.10, .56), (.78, .91), .25, .22, 9, 4)
    h = lambda P, r=.032: K.tube([pos(u, 0, v) for u, v in P], r, "dark", 8, 16)
    h([(-.47, 5.0), (-.70, 4.88), (-.86, 4.98), (-.82, 5.17)])     # hoses
    h([(1.02, 2.10), (.86, 1.92), (.96, 1.80), (1.12, 1.84)])
    K.cyl(pos(-.10, 0, .56), pos(-.20, 0, .515), .075, "trim", n=12)
    K.ball(pos(-.20, 0, .515), .055, "gem", 10, 6)
    with K.at(Matrix(((0, 0, 1, X0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))):                                           # ramp in front of the foot: local x = y, y = z
        K.prism([(.60, .22), (.60, .66), (.22, .56), (-.92, .30), (-.96, .22)], -.17, .17, "dark", .035, 2)
        for i in range(6):
            x = .10 - .15 * i
            K.box((x, .535 + (x - .22) * .228, 0), (.07, .04, .22), "trim" if i == 5 else "dark", .012, rz(13))


def dome_(K):
    with K.at(T(X0, 1.72, 0)):
        K.revolve([(1.09, .22), (1.09, .33, "bone"), (1.055, .375, "bone"), (1.0, .375, "bone"), (.985, .33, "dark"), (.965, .33, "dark"), (.955, .40, "trim"), (.925, .41, "trim"), (.915, .37, "dark"),
                   (.905, .52, "dark"), (.84, .70, "dark"), (.71, .87, "dark"), (.52, 1.0, "dark"), (.28, 1.075, "dark"), (.03, 1.10, "dark")], "bone", 36, .66, .72)
        for k in range(8):
            a = pi / 4 * k + pi / 8
            L = [Vector((.66 * r * cos(a), .72 * r * sin(a), z)) for r, z in ((.935, .40), (.90, .62), (.77, .84), (.55, 1.005), (.30, 1.085))]
            K.tube(L, [.030, .036, .032, .026, .006], "dark", 6, 10)
        for a, r, z, nz in [(s * d, .885, .60, .30) for s in (0, 180) for d in (0,)] + [(k, .865, .655, .45) for k in (42, 138, 222, 318)] + [(k, .68, .895, 1.0) for k in (16, 164, 196, 344)][:0] + [(0, .60, .955, 1.5), (180, .60, .955, 1.5)]:
            v = Vector((.66 * r * cos(radians(a)), .72 * r * sin(radians(a)), z))
            n = Vector((cos(radians(a)), sin(radians(a)), nz)).normalized()
            gem(K, v, n, .078, (0, 0, 1), 1.75, 14, sink=.5)


def base(K):
    hx, yb, ys, yn = .775, 2.99, -1.08, -1.88
    q = [(X0 + hx, ys), (X0 + hx, yb), (X0 - hx, yb), (X0 - hx, ys), (X0 - .07, yn), (X0 + .07, yn)]
    K.plate(q, [(0, 0, "bone"), (0, .06, "bone"), (.03, .10, "bone"), (.045, .105, "dark"), (.06, .13, "dark"), (.055, .14, "bone"), (.11, .29, "bone"), (.135, .325, "bone"), (.175, .33, "bone"),
                (.19, .27, "dark"), (.205, .27, "dark"), (.212, .295, "trim"), (.228, .295, "trim"), (.236, .255, "dark")], .07, 4)
    z = .255
    for s in (1, -1):
        for i in range(3):
            gem(K, (X0 + s * .425, -.34 - .215 * i, z), (0, 0, 1), .072, (1, 0, 0), 1.5, 14)
        K.plate(rect(.17, 1.05, X0 + s * .43, .50), [(0, z - .02, "dark"), (0, z + .02, "dark"), (.015, z + .035, "dark"), (.035, z + .035, "dark"), (.045, z + .01, "dark")], .03, 3)     # script panel
        with K.at(T(X0 + s * .43, .50, 0), rz(90)):
            script(K, .92, .075, z + .01, .03, 9)
        for i in range(5):
            bead(K, X0 + s * .41, 2.52 + .055 * i - .02, .20, .028, z, .025, "dark")
        for y in (2.15, .25):                                       # slits in the flanks
            p = Vector((X0 + s * (hx - .082), y, .215))
            with K.at(aim(p, p + Vector((s, 0, .37)), (0, 0, 1))):
                K.plate(oval(.17, .036, .5, 14), [(-.02, -.03, "bone"), (-.02, .012, "bone"), (0, .014, "bone"), (.008, .002, "dark")], .02, 1)
        a, b = Vector((X0 + s * hx, ys)), Vector((X0 + s * .07, yn))
        m = (a + b) / 2
        d = (b - a).normalized()
        n = Vector((-d.y, d.x)) if s < 0 else Vector((d.y, -d.x))
        n = n if n.y < 0 else -n
        p = Vector((m.x - n.x * .082, m.y - n.y * .082, .215))
        with K.at(aim(p, p + Vector((n.x, n.y, .37)), (0, 0, 1))):
            K.plate(oval(.13, .034, .5, 14), [(-.02, -.03, "bone"), (-.02, .012, "bone"), (0, .014, "bone"), (.008, .002, "dark")], .02, 1)
    with K.at(T(X0, 2.88, 0)):
        glyphs(K, .60, .06, .325, .02, 6)
    F = Blade(K, [(-1.18, z - .02), (-1.24, .40), (-1.44, .56)], [(-1.62, z - .02), (-1.60, .40), (-1.46, .57)], [.10, .075, .01], pos)                                            # the little fin on the nose
    F.skin("dark", N=8, n=12, p=.7)
    F.skin("bone", .02, .98, 1.12, .42, 1.0, 5, 12, .7, .005)
    with K.at(T(X0, -1.40, 0)):
        collar(K, .13, .25, z - .02, z + .05, "trim", .8, 18)


def gate(K):
    base(K)
    tally(K, "base")
    dome_(K)
    tally(K, "dome")
    arch(K)
    tally(K, "arch")

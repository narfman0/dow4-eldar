"""Soul shrine: a tall black slab with the same relief on both faces (+x and -x): pointed bone niche with six red drops, a violet
soul stone over it, two bone tusks in front, a round eye with a slit and a comb of fins at the top."""
from eldar_more import *
from eldar_power import crystal, drop, veins

X0 = -.115
R = [(0, 1.64), (.30, 1.605), (.62, 1.52), (.90, 1.40), (1.06, 1.12), (1.22, 1.0), (1.40, 1.07), (1.60, 1.27), (1.85, 1.235), (2.3, 1.17), (3.0, 1.08), (3.8, .995), (4.3, .94), (4.54, .895), (4.71, .72),
     (4.87, .645), (5.03, .72), (5.18, .86), (5.38, .88), (5.52, .72), (5.64, .635), (5.80, .60)]
TH = [(0, .385), (1.0, .365), (2.0, .328), (4.0, .285), (5.0, .240), (5.6, .205), (6.44, .175), (7.24, .125)]


def lin(P, z):
    for (a, u), (b, v) in zip(P, P[1:]):
        if z <= b:
            return u + (v - u) * max(z - a, 0) / (b - a)
    return P[-1][1]


def smooth_r(z):
    """The scalloped outline, a little rounded."""
    return (lin(R, z - .05) + 2 * lin(R, z) + lin(R, z + .05)) / 4 if .05 < z < 5.75 else lin(R, z)


P_ = .26


def face(y, z, w=0.0):
    """Distance of the face from the middle plane."""
    c = min(abs(y) / smooth_r(min(z, 5.6)), .985)
    return lin(TH, z) * (1 - c ** (2 / P_)) ** (P_ / 2) + w


def body(K):
    zs = [0, .10, .30, .50, .68, .82, .92, 1.0, 1.08, 1.16, 1.24, 1.32, 1.42, 1.52, 1.60, 1.70, 1.9, 2.2, 2.6, 3.0, 3.4, 3.8, 4.15, 4.38, 4.50, 4.58, 4.66, 4.74, 4.82, 4.90, 4.98, 5.06, 5.14, 5.22, 5.34, 5.42, 5.50, 5.58, 5.66, 5.80]
    L = []
    for z in zs:
        r, h = smooth_r(z), lin(TH, z) * (1 if z < 5.6 else .86)
        L.append([(X0 + h * spow(sin(q), P_), r * spow(cos(q), .55), z) for q in (2 * pi * k / 32 for k in range(32))])
    K.loft(L, "dark")
    def band(z0, z1, m, o):                                        # pale bands round the outer edges only
        for s in (1, -1):
            L = []
            for z in (z0, z0 + .012, z1 - .012, z1):
                e = o if z0 < z < z1 else o * .3
                r, h = smooth_r(z), lin(TH, z)
                q0 = math.acos(((r - .22) / r) ** (1 / .55))
                arc = [(q0 * (1 - 2 * k / 12)) for k in range(13)]
                L.append([(X0 + (h + e) * spow(sin(q), P_), s * (r + e) * spow(cos(q), .55), z) for q in arc] + [(X0 + (h - .06) * spow(sin(q), P_), s * (r - .06) * spow(cos(q), .55), z) for q in arc[::-1]])
            K.loft(L, m)
    for z in (1.96, 4.01):
        band(z, z + .05, "bone", .020)
        band(z - .05, z - .012, "trim", .012)
    for s in (1, -1):                                              # hooks on the teeth of the outline
        A = Blade(K, [(.3, z) for z in (0, 1.0, 2.0, 3.0, 4.0, 5.0, 5.8)], [(smooth_r(z) - .02, z) for z in (0, 1.0, 2.0, 3.0, 4.0, 5.0, 5.8)], [lin(TH, z) for z in (0, 1.0, 2.0, 3.0, 4.0, 5.0, 5.8)], lambda u, w, v, s=s: (X0 + w, s * u, v))
        for z0, z1, tip in ((.42, .92, (1.70, 1.16)), (1.52, 2.0, (1.45, 1.98)), (4.18, 4.55, (1.05, 4.78)), (5.14, 5.42, (1.0, 5.60))):
            a, b = smooth_r(z0) - .10, smooth_r(z1) - .10
            q, d = lin(TH, (z0 + z1) / 2) * .72, tip
            Blade(K, [(a, z0), ((a + d[0]) / 2 + .05, (z0 + d[1]) / 2 - .03), (d[0] - .015, d[1] - .06), d], [(b, z1), ((b + d[0]) / 2 + .02, z1 + (d[1] - z1) * .30 - .02), (d[0] - .035, d[1] - .035), (d[0] - .004, d[1] + .006)],
                  [q, q * .72, q * .25, .008], A.pos).skin("dark", N=9, n=12, p=.7)
        for z0, z1, n in ((2.25, 3.75, 9),):                       # ribs up the narrow sides
            for i in range(n):
                z = z0 + (z1 - z0) * i / (n - 1)
                K.box((X0, s * (smooth_r(z) + .0), z), (lin(TH, z) * 1.05, .05, .085), "dark", .016)


def crown(K):
    """The two halves over the shoulders: round eye, slit, four fins outwards."""
    Z = [5.56, 5.72, 5.90, 6.02, 6.13, 6.24, 6.36, 6.47, 6.57, 6.80, 7.02, 7.18]
    I = [.012, .012, .05, .205, .285, .305, .265, .165, .055, .040, .040, .060]
    O = [.70, .67, .84, .87, .88, .88, .86, .64, .47, .45, .45, .42]
    for s in (1, -1):
        B = Blade(K, list(zip(I, Z)), list(zip(O, Z)), [lin(TH, z) + .012 for z in Z], lambda u, w, v, s=s: (X0 + w, s * u, v))
        B.skin("dark", N=36, n=18, p=.36)
        over = (0, 1, 1, .36)
        for z0, h, x, up in ((6.41, .145, .92, .05), (6.615, .145, .915, .055), (6.82, .145, .91, .06), (7.02, .19, .925, .02)):       # the comb
            w = lin(TH, z0) + .006
            Blade(K, [(.40, z0), (.66, z0 + .005), (x, z0 + h * .42 + up)], [(.40, z0 + h), (.66, z0 + h + .004), (x + .006, z0 + h * .86 + up)], [w, w * .92, w * .30], B.pos).skin("dark", N=8, n=12, p=.42)
        K.tube([(X0, s * .06, 7.16), (X0, s * .22, 7.205), (X0, s * .42, 7.195)], [.06, .04, .05], "dark", 8, 6)
        for d in (1, -1):
            c = B.at(.70, .0, 0)
            gem(K, (X0 + d * (lin(TH, 6.75) + .012), s * .25, 6.77), (d, 0, .05), .070, (0, 0, 1), 1.7, 14)
            gem(K, (X0 + d * (lin(TH, 6.13) + .006), s * .70, 6.11), (d, 0, .03), .078, (0, 0, 1), 1.35, 14)
    for d in (1, -1):                                              # gold ring of the eye, open at the slit
        x = X0 + d * (lin(TH, 6.24) + .008)
        K.tube([(x + d * .10 * (z - 6.24) * -.45, .335 * cos(radians(a)), z) for a, z in ((q, 6.24 + .335 * sin(radians(q))) for q in range(102, 440, 14))], .024, "trim", 6, 40)
    K.box((X0, 0, 5.565), (.445, 1.02, .05), "trim", .015)


def relief(K, d):
    """One face; d = +1 / -1 for +x / -x."""
    z0 = 2.5
    tilt = degrees(math.atan(.026))
    M = T(X0 + d * lin(TH, z0), 0, z0) @ rz(90 if d > 0 else -90) @ rx(90 - tilt)          # local x along the wall, y up, z out
    H = lambda z: z - z0
    with K.at(M):
        q = [(-.24, H(.42)), (.24, H(.42)), (.42, H(2.2)), (.46, H(3.2)), (.45, H(4.18)), (.30, H(4.42)), (0, H(4.62)), (-.30, H(4.42)), (-.45, H(4.18)), (-.46, H(3.2)), (-.42, H(2.2))]
        K.plate(q, [(-.17, -.08, "dark"), (-.155, .035, "dark"), (-.12, .085, "dark"), (-.075, .095, "dark"), (-.065, .075, "trim"), (-.040, .080, "trim"), (-.030, .060, "dark"), (0, .010, "dark"), (.004, .024, "bone"), (.012, .030, "bone")], .05, 3)
        z = .030
        sp = [(-.022, H(3.22)), (0, H(3.12)), (.022, H(3.22)), (.062, H(3.42)), (.055, H(4.56)), (0, H(4.60)), (-.055, H(4.56)), (-.062, H(3.42))]
        K.prism(sp, z - .02, z + .055, "dark", .014)                # the spear, and three bars across
        for y in (3.60, 3.85, 4.10):
            for s in (1, -1):
                K.box((s * .245, H(y), z + .012), (.39, .068, .055), "dark", .012)
                K.box((s * .245, H(y + .125), z + .006), (.30, .10, .030), "bone", .012)
                if y == 3.85:
                    bead(K, s * .25, H(y + .125), .05, .05, z + .02, .015, "trim")
        for y in (3.14, 2.74, 2.34):
            for s in (1, -1):
                drop(K, (s * .255, H(y), z), (0, 0, 1), .068, (0, 1, 0), long=1.75)
                bead(K, s * .255, H(y) - .165, .12, .028, z, .018, "dark")
        for x, a, b, n in ((0, .62, 3.0, 17), (.105, .70, 2.95, 15), (-.105, .70, 2.95, 15)):          # columns of script
            with K.at(T(x, H((a + b) / 2), 0), rz(90)):
                u = -(b - a) / 2
                while u < (b - a) / 2 - .05:                       # cut signs, dark, a gold one now and then
                    w = K.rng.choice((.07, .11, .15))
                    bead(K, u + w / 2, 0, w, .055, z, .018, "trim" if K.rng.random() < .12 else "dark", .010, .007)
                    u += w + .032
        for y in (.30, .16):
            bead(K, 0, H(y), .13, .085, -.02, .065, "bone", .02, .015)
        for s in (1, -1):
            bead(K, s * .60, H(2.95), .10, .11, -.02, .06, "bone", .02, .015)
            ribbon(K, [(s * .70, H(3.95)), (s * .72, H(3.4)), (s * .80, H(2.6)), (s * .86, H(1.95))], .022, .020, "dark", flat(.0), 12)
            ribbon(K, [(s * .74, H(1.55)), (s * .72, H(1.1)), (s * .86, H(.75)), (s * 1.02, H(.45))], .022, .020, "dark", flat(.015), 12)
            glyph = [(s * .92, H(2.35)), (s * .96, H(2.62)), (s * .86, H(2.80))]
            ribbon(K, glyph, .024, .020, "trim", flat(.0), 8)
    out = lambda y, zz, w=0.0: (X0 + d * face(y, zz, w), y, zz)
    for s in (1, -1):
        for y, zz, r in ((.80, 4.30, .088), (1.10, 1.74, .098), (1.40, .30, .105)):
            gem(K, out(s * y, zz, -.005), (d, 0, .03), r, (0, 0, 1), 1.35, 16)
        for y in (.215, .375, .535):                                # the row of pale squares
            K.box(out(s * y, 4.97, .0), (.07, .095, .115), "bone", .016)
        K.box((X0 + d * .11, s * (smooth_r(4.97) + .005), 4.97), (.095, .06, .115), "bone", .016)
        ribbon(K, [(4.72, s * .30), (5.05, s * .34), (5.42, s * .20)], .02, .016, "trim", lambda u, w, v: (X0 + d * (lin(TH, u) + w), v, u), 10)
    for zz in (5.44, 5.625, 5.81):
        K.box((X0 + d * (lin(TH, zz) + .008), 0, zz), (.07, .125, .105), "bone", .016)
    K.box((X0, 0, 5.70), (.36, .12, .40), "dark", .02)
    with K.at(T(*out(0, 4.99, -.005))):                             # the soul stone in a gold claw setting
        with K.at(ry(90 * d), scale(1, 1, 1)):
            K.revolve([(1.18, -.05), (1.18, .02, "trim"), (1.02, .045, "trim"), (.95, .015, "dark"), (.6, .01, "dark")], "trim", 18, .345, .180)
        with K.at(scale(.85, 1, 1)):
            crystal(K, -.31, .03, .36, .150, "crystal", 6)
        for z, k in ((.335, -1), (-.29, 1)):                        # gold beaks above and below
            K.tube([(d * -.02, 0, z), (d * .06, 0, z + k * .02), (d * .10, 0, z + k * .09)], [.040, .034, .006], "trim", 7, 6)
    for s in (1, -1):                                              # tusks in their black shoes
        P = [(X0 + d * .555, s * .495, .02), (X0 + d * .60, s * .505, .45), (X0 + d * .600, s * .512, .95), (X0 + d * .555, s * .510, 1.45), (X0 + d * .475, s * .500, 1.92), (X0 + d * .375, s * .485, 2.30), (X0 + d * .27, s * .470, 2.60)]
        RR = [.205, .220, .205, .170, .120, .066, .006]
        K.tube(P, RR, "bone", 16, 30, flat=1.0)
        ra = lambda t: spline([(q, 0) for q in RR], t)[0]
        for t0, dt, o, m in ((.27, .022, .014, "dark"), (.62, .022, .012, "dark"), (.655, .008, .008, "trim")):
            K.cyl(spline(P, t0), spline(P, t0 + dt), ra(t0) + o, m, ra(t0 + dt) + o, 16, .008)
        for a in (-26, 0, 26):                                      # grooves carved up the horn's front
            v = Vector((d * cos(radians(a)), sin(radians(a)), 0))
            K.tube([spline(P, t) + v * (ra(t) + .000) for t in (.31, .39, .47, .55)], [.003, .013, .012, .003], "dark", 5, 9)
        K.box(spline(P, .13) + Vector((d * ra(.13) * .93, 0, 0)), (.05, .13, .26), "dark", .015)                       # the plate low on the front
        K.box(spline(P, .13) + Vector((d * (ra(.13) * .93 + .012), 0, 0)), (.05, .05, .17), "trim", .012)
        K.tube([(X0 + d * .30, s * .50, .0), (X0 + d * .33, s * .50, .8), (X0 + d * .30, s * .50, 1.6), (X0 + d * .22, s * .49, 2.2)], [.26, .235, .17, .05], "dark", 12, 12)      # black hollow behind them
        with K.at(T(X0 + d * .50, s * .50, 0)):
            collar(K, .325, .285, 0, .17, "dark", .7, 22)
            collar(K, .285, .262, .10, .225, "trim", .7, 22)
            for a in (-52, 0, 52):
                v = Vector((d * cos(radians(a)), sin(radians(a)), 0))
                gem(K, Vector((v.x * .325, v.y * .295, .095)), v, .044, (0, 0, 1), 1.25, 10, low=True)


def shrine(K):
    body(K)
    tally(K, "body")
    crown(K)
    tally(K, "crown")
    relief(K, 1)
    relief(K, -1)
    tally(K, "relief")

"""The Eldar listening post, tier 1 to 3 share these parts. Front = -y. post(K) is tier 1, post_2(K) adds the second deck,
the rear horns, the keyhole stele and the turning guns (bones aim_horz_main / aim_vert_main)."""
from common_eldar import *

CY = .09                                                           # middle of the platforms (y)
XZ = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))    # local x -> y, y -> z, z -> x


def octagon(hx, hy, c, cy=CY):
    return [(hx, cy - hy + c), (hx, cy + hy - c), (hx - c, cy + hy), (-hx + c, cy + hy), (-hx, cy + hy - c), (-hx, cy - hy + c), (-hx + c, cy - hy), (hx - c, cy - hy)]


def deck(K, hx, hy, z, h=.34, c=.44):
    """Stepped bone rim round a black floor whose top is z; underside closed."""
    K.plate(octagon(hx, hy, c), [(.55, z - h, "dark"), (.24, z - h, "dark"), (.20, z - h - .02, "bone"), (.05, z - h * .72, "bone"), (0, z - h * .55, "bone"), (.02, z - h * .40, "bone"), (.045, z - h * .34, "dark"), (.055, z - h * .28, "dark"), (.055, z - h * .22, "bone"), (.13, z + .015, "bone"),
                                 (.165, z + .035, "bone"), (.21, z + .03, "bone"), (.225, z - .03, "dark"), (.262, z - .03, "dark"), (.274, z - .002, "trim"), (.296, z - .002, "trim"), (.31, z - .02, "dark"), (.36, z, "dark")], .10, 4)
    for s in (1, -1):                                              # dark slits in the rim
        with K.at(aim((s * (hx - .098), CY, z - h * .08), (s * (hx + .672), CY, z - h * .08 + .64), (0, 0, 1))):
            K.plate(oval(.30, .040, .5, 16), [(-.024, -.03, "bone"), (-.024, .022, "bone"), (-.004, .022, "bone"), (.004, .009, "dark")], .02, 1)


def foot(K):
    """Flared pedestal under the platform."""
    L = [[(x, y + CY, z) for x, y in oval(rx, ry, .45, 28)] for rx, ry, z in ((.80, .62, .07), (.79, .61, .15), (.70, .53, .30), (.62, .46, .48), (.66, .50, .62), (.86, .70, .74))]
    K.loft(L, "dark")
    collar(K, .84, .66, .07, .16, "dark", .45)
    collar(K, .775, .595, .12, .20, "trim", .45)
    for y in (-1, 1):
        for x in (-.30, .30):
            K.tube([(x, CY + y * .60, .10), (x * .97, CY + y * .54, .30), (x * .94, CY + y * .47, .48), (x * 1.05, CY + y * .56, .68)], [.085, .07, .06, .07], "bone", 8, 8, flat=1.2)
        gem(K, (0, CY + y * .50, .40), (0, y, .2), .07, (0, 0, 1), 1.4)
    for x in (-1, 1):
        K.tube([(x * .78, CY, .10), (x * .70, CY, .30), (x * .63, CY, .48), (x * .74, CY, .68)], [.10, .08, .07, .08], "bone", 8, 8)


def louvre(K, w, h, n, frame="dark", slat="glass"):
    """Bright slats in a sunken frame, on the local xy plane."""
    K.plate(rect(w, h), [(-.05, -.05, frame), (-.05, .02, frame), (-.03, .04, frame), (-.005, .04, frame), (.01, -.005, frame)], .05, 3)
    for i in range(n):
        y = ((i + .5) / n - .5) * (h - .03)
        K.tube([(-w / 2 + .03, y, .012), (w / 2 - .03, y, .012)], h / n * .40, slat, 8, 1)


def housing(K, z, y0, y1, slope0, slope1, h, w=.36, low=.45, front2=True):
    """The generator between the horns: rounded body, slats down the flanks, bright louvres on the slanting ends."""
    prof = [(y0, z - .04), (y1, z - .04), (y1, z + h * low), (y1 - slope1, z + h), (y0 + slope0, z + h), (y0, z + h * low)]
    if slope1 <= 0:
        prof = [(y0, z - .04), (y1, z - .04), (y1, z + h), (y0 + slope0, z + h), (y0, z + h * low)]
    with K.at(XZ):
        K.prism(prof, -w, w, "dark", .07, 3)
    L = y1 - y0
    for s in (1, -1):
        for i in range(9):                                         # flank ribs: shorter where the ends slant
            v = (i + .7) / 9.6
            c = max(0, (v - low) / (1 - low))
            a, b = y0 + .10 + slope0 * c, y1 - .10 - max(slope1, 0) * c
            K.tube([(s * (w + .004), a, z + h * v), (s * (w + .012), (a + b) / 2, z + h * v), (s * (w + .004), b, z + h * v)], [.016, .030, .016], "dark", 6, 4)
    ends = [(y0, -1, slope0)] + ([(y1, 1, slope1)] if slope1 > 0 else [])
    for y, d, sl in ends:
        a, b = Vector((0, y, z + h * low)), Vector((0, y - d * sl, z + h))
        up = (b - a).normalized()
        nrm = Vector((0, d * up.z, abs(up.y)))
        c = (a + b) / 2
        with K.at(aim(c + nrm * .004, c + nrm, up)):
            louvre(K, w * 1.36, (b - a).length * .72, 6)
        if front2:
            c = Vector((0, y, z + h * low * .52))
            with K.at(aim(c + Vector((0, d * .004, 0)), c + Vector((0, d, 0)), (0, 0, 1))):
                louvre(K, w * 1.36, h * low * .66, 5)
    a, b = y0 + slope0 + .08, y1 - max(slope1, 0) - .08            # ribbed channel along the roof
    with K.at(T(0, a, 0)):
        channel(K, b - a, .16, z + h, 9)
    collar(K, w + .07, L / 2 + .07, z - .03, z + .07, "trim", .3) if abs((y0 + y1) / 2) < 1e-3 else None


def plinth(K, z, y0, y1, w):
    with K.at(T(0, (y0 + y1) / 2, 0)):
        K.plate(rect(2 * w, y1 - y0), [(0, z - .03, "trim"), (0, z + .035, "trim"), (.025, z + .055, "trim"), (.05, z + .055, "trim"), (.06, z + .02, "dark")], .08, 3)


HI = [(.24, 0), (.24, .22), (.27, .45), (.36, .64), (.55, .80), (.86, .92), (1.50, 1.0)]         # inner and outer edge: x, share of the height
HO = [(.62, 0), (.76, .21), (1.00, .40), (1.12, .56), (1.22, .72), (1.38, .87), (1.54, 1.0)]
HW = [.20, .20, .19, .18, .17, .13, .015]


def horn_pair(K, z0, z1, y, IN=HI, OU=HO, WI=HW, teeth=((.22, .46, 1.40, .555), (.50, .72, 1.52, .80)), gems=((.40, .66, .11), (.70, .60, .115)), rail=.72, stripes=1, foot_=True, sides=(1, -1)):
    """Two swept horns. teeth = (root from t, to t, x of the tip, share of the height of the tip); gems = (t, f, r)."""
    H = z1 - z0
    for s in (1, -1):
        B = Blade(K, [(u, z0 + v * H) for u, v in IN], [(u, z0 + v * H) for u, v in OU], WI, lambda u, w, v, s=s: (s * u, y - w, v))
        B.skin("dark", N=20, n=14, p=.62)
        w = B.frame(0)
        x0, x1 = w[0].x, w[1].x
        rel = lambda t: .40 - .26 * max(0, (t - .35) / (rail - .35)) ** 1.6                       # the rail runs out into the horn's edge
        if stripes == 1:
            B.panels("bone", -.04, rel, 1.17, [.0, .30, rail], 5, 12)
        else:
            B.panels("bone", -.04, lambda t: rel(t) * .52, 1.17, [.0, .30, rail], 5, 10)
            B.panels("bone", .33, .50, 1.13, [.0, .30, .55], 3, 8)
        B.skin("bone", .06, .96, 1.2, .90, 1.0, 5, 10, .62, .006)                                  # bone tip
        for t in (.79, .82, .85):                                                                 # the three bars under the tip
            B.skin("bone", .55, 1.0, 1.12, t, t + .013, 1, 10, .62, .012)
        for ta, tb, x, v in teeth:
            thorn(K, B, ta, tb, (x, z0 + v * H), wide=.68, bite=.72)
        for side in sides:
            for t, f, r in gems:
                B.gem(t, f, r, side, (0, 1, 1, .62), 1.4, 12)
            ribbon(K, [(gems[0][0] + .09, gems[0][1] - .02), (.55, .68), (gems[1][0] - .09, gems[1][1])], .022, .022, "trim", B.on_side(side, (0, 1, 1, .62)), 10)
        B.ribs(.755, .87, 5, "dark", 0, .7, .008, .04, .025)
        if foot_:
            with K.at(T(s * (x0 + x1) / 2, y, 0)):
                socket(K, (x1 - x0) / 2 + .02, WI[0] + .02, z0, .24, 24)


def studs(K, z, hx, hy, c=.44):
    for x in (-1, 1):
        for y in (-1, 1):
            with K.at(T(x * (hx - .47), CY + y * (hy - .47), z)):
                K.revolve([(.062, -.02), (.062, .02, "trim"), (.045, .035, "trim"), (.038, .022, "bone"), (.004, .03, "bone")], "trim", 12)


def post(K):
    """Tier 1."""
    foot(K)
    z = 1.0
    deck(K, 1.34, 1.36, z)
    studs(K, z, 1.34, 1.36)
    plinth(K, z, CY - .92, CY + .92, .46)
    housing(K, z + .02, CY - .82, CY + .82, .34, .34, 1.28)
    horn_pair(K, z, 4.50, .20)
    for s in (1, -1):
        for i in range(3):                                         # three bars beside the horns
            with K.at(T(s * .83, CY - .52 - .15 * i, 0)):
                pill(K, 0, 0, .30, .075, z - .005, .035, "bone", .03)
        with K.at(T(s * .82, CY + .62, 0)):
            glyphs(K, .34, .12, z - .005, .03, 4)
    for y in (-1, 1):
        with K.at(T(0, CY + y * 1.06 - (y > 0) * .0, 0)):
            glyphs(K, .62, .085, z - .005, .03, 6)


# ---- tier 2 --------------------------------------------------------------------------------------------------------------
RI = [(.44, 0), (.45, .20), (.48, .42), (.55, .60), (.74, .77), (1.08, .90), (1.88, 1.0)]
RO = [(.86, 0), (1.04, .19), (1.28, .38), (1.42, .55), (1.54, .71), (1.74, .87), (1.92, 1.0)]
RW = [.20, .20, .19, .18, .17, .13, .015]


def stele(K, z, y, top):
    """The keyhole stone between the rear horns, seen from both sides, with ribbed pipes left and right."""
    H = top - z
    q = [(-.27, 0), (.27, 0), (.26, H * .8), (.21, H * .95), (.10, H), (-.10, H), (-.21, H * .95), (-.26, H * .8)]
    for d in (1, -1):
        with K.at(T(0, y, z), rz(0 if d > 0 else 180), rx(90)):        # local x, up, z = towards -y
            K.plate(q, [(-.0, -.02, "bone"), (0, .10, "bone"), (.03, .15, "bone"), (.05, .155, "bone")], .05, 3)
            c = H * .76
            with K.at(T(0, c, 0)):
                K.revolve([(.225, .10), (.225, .175, "trim"), (.195, .19, "trim"), (.180, .16, "dark"), (.12, .163, "dark"), (.11, .175, "dark"), (.004, .185, "dark")], "trim", 22)
            K.plate(rect(.17, c - .16, 0, (c - .16) / 2 + .02), [(-.03, .14, "trim"), (-.03, .172, "trim"), (-.012, .172, "trim"), (0, .160, "dark")], .03, 2)
            for i in range(7):
                pill(K, 0, .12 + i * (c - .34) / 6.4, .12, .085, .158, .03, "dark", .02)
    for s in (1, -1):
        n = 22
        L = []
        for i in range(n + 1):
            r = .105 if i % 2 else .080
            L.append([(s * .355 + r * cos(a), y + r * 1.15 * sin(a), z - .02 + (H * .93) * i / n) for a in (2 * pi * k / 8 for k in range(8))])
        K.loft(L, "dark")
        K.ball((s * .355, y, z + H * .92), (.10, .11, .09), "trim", 10, 6, half=True)


def gun(K, x, z=1.27):
    """Long starcannon along -y; x = its side. Body on the pitch bone."""
    s = 1 if x > 0 else -1
    with K.at(T(x, 0, z), rx(90)):                                 # local z = forwards (-y), y = up
        q = lambda P, m, n=14, sx=1.0, sy=1.0: K.revolve(P, m, n, sx, sy)
        q([(.01, -1.42), (.05, -1.40, "bone"), (.085, -1.28, "bone"), (.105, -1.10, "bone"), (.09, -.95, "bone"), (.065, -.90, "dark"), (.065, -.86, "dark"), (.10, -.84, "trim"), (.115, -.80, "trim"),
           (.115, -.76, "trim"), (.10, -.74, "bone"), (.135, -.60, "bone"), (.15, -.35, "bone"), (.14, -.10, "bone"), (.115, .06, "bone"), (.095, .10, "dark"), (.095, .16, "dark"), (.12, .18, "bone"),
           (.12, .40, "bone"), (.10, .50, "bone"), (.085, .52, "trim"), (.085, .57, "trim"), (.07, .58, "dark")], "bone", 12, .92, 1.08)
        for i in range(6):                                         # vents along the body
            K.tube([(s * .125, .02, -.62 + i * .085), (s * .150, .055, -.60 + i * .085), (s * .115, .115, -.58 + i * .085)], [.012, .022, .010], "dark", 6, 4)
        K.tube([(0, .12, -.70), (0, .185, -.45), (0, .175, -.05), (0, .10, .22)], [.02, .05, .045, .01], "bone", 8, 6, flat=.7)    # sight fin
        K.tube([(0, -.12, -.40), (0, -.17, -.10), (0, -.13, .30)], [.02, .045, .015], "dark", 6, 6)
        gem(K, (s * .140, 0, -.22), (s, 0, 0), .055, (0, 0, 1), 1.6, 12)
        with K.at(aim((s * .11, -.07, .0), (s * .30, -.10, .0), (0, 0, 1))):                      # the round lock on the flank
            K.revolve([(.07, -.05), (.07, .06, "dark"), (.055, .08, "dark"), (.045, .065, "trim"), (.03, .065, "trim"), (.025, .085, "bone"), (.004, .09, "bone")], "dark", 12)


def muzzle(K, x, z=1.27):
    """The barrel: runs out into four red petals. On the bone that recoils."""
    with K.at(T(x, 0, z), rx(90)):
        K.revolve([(.075, .50), (.085, .56, "dark"), (.080, .70, "dark"), (.062, .72, "dark"), (.062, .75, "trim"), (.078, .76, "trim"), (.078, .80, "trim"), (.06, .81, "dark"), (.055, .98, "dark"), (.075, 1.02, "gem"),
                   (.07, 1.10, "gem"), (.045, 1.16, "gem"), (.035, 1.10, "dark"), (.004, 1.06, "dark")], "dark", 10)
        for k in range(4):
            with K.at(rz(45 + 90 * k)):
                K.tube([(.045, 0, .92), (.070, 0, 1.06), (.085, 0, 1.16), (.135, 0, 1.275)], [.03, .042, .040, .012], "gem", 7, 6, flat=1.5)
                K.tube([(.055, 0, .60), (.082, 0, .74), (.055, 0, .94)], [.008, .018, .006], "dark", 6, 5)


def post_2(K, guns=True):
    """Tier 2: a second deck over a ribbed neck, rear horns with the stele, two turning guns."""
    foot(K)
    z = 1.0
    deck(K, 1.34, 1.36, z)
    tally(K, "foot+deck")
    prof = [(1.02, z - .03)]                                       # neck
    for i in range(5):
        a = z + .02 + i * .085
        prof += [(1.0 - .03 * (i % 2), a), (1.0, a + .03), (1.0, a + .055), (.955, a + .07)]
    L = [[(x, y + CY, zz) for x, y in oval(r * .96, r * .98, .55, 24)] for r, zz in prof]
    K.loft(L, "dark", (False, False))
    for a in range(4):
        d = Vector((sin(pi / 2 * a), -cos(pi / 2 * a), 0))
        gem(K, d * (.96 if a % 2 else .98) + Vector((0, CY, z + .21)), d, .085, (0, 0, 1), 1.4)
    tally(K, "neck")
    u = 1.72
    deck(K, 1.20, 1.24, u, .30, .42)
    studs(K, u, 1.20, 1.24)
    plinth(K, u, CY - .84, CY + .58, .43)
    housing(K, u + .02, CY - .76, CY + .52, .38, 0, .92, .34, .30, False)
    tally(K, "deck2+housing")
    horn_pair(K, u, 4.50, .14, sides=(1,))
    tally(K, "front horns")
    horn_pair(K, u, 4.78, .80, RI, RO, RW, ((.10, .28, 1.54, .30), (.32, .50, 1.72, .545), (.54, .74, 1.88, .80)), ((.28, .72, .105), (.50, .66, .11), (.72, .60, .11)), .72, 2, False)
    tally(K, "rear horns")
    with K.at(T(0, .80, 0)):
        for s in (1, -1):
            with K.at(T(s * .65, 0, 0)):
                socket(K, .24, .22, u, .20, 22)
    tally(K, "sockets")
    stele(K, u, .80, 3.78)
    for s in (1, -1):
        for i in range(2):
            pill(K, s * .74, -.42 - .14 * i, .26, .07, u - .005, .033, "bone", .03)
    with K.at(T(0, CY - .985, 0)):
        glyphs(K, .60, .075, u - .005, .03, 6)
    tally(K, "stele+glyphs")
    if guns:
        with K.on("aim_horz_main"):                                # turning ring in the neck, with an arm to each gun
            with K.at(T(-.01, .16, 0)):
                for s in (1, -1):
                    K.tube([(s * .82, -.06, 1.25), (s * 1.02, -.10, 1.235), (s * 1.17, -.12, 1.25)], [.13, .085, .075], "dark", 10, 6)
                    K.ring((s * 1.03, -.10, 1.235), .092, .022, "trim", (1, 0, 0), 14, 6)
        with K.on("aim_vert_main"):
            for x in (-1.22, 1.22):
                gun(K, x)
        with K.on("eldar_starcannon"):
            for x in (-1.22, 1.22):
                muzzle(K, x)
    tally(K, "guns")

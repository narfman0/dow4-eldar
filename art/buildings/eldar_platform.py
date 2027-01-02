"""The grav platform of the Eldar turrets: platform(K, dy, gun). Hull with two prongs, a leaning bone wing plate, two thrusters,
the gun above. dy moves everything (the lance version stands .73 further back). Front = -y. The whole platform turns."""
from eldar_more import *

YAW, PITCH = "eldar support platform", "aim_main_vertical"


def curve(P):
    """Function through (key, value) pairs with falling or rising keys, straight between them, a little rounded."""
    P = sorted(P)

    def f(y):
        def g(y):
            if y <= P[0][0]:
                return P[0][1]
            for (a, u), (b, v) in zip(P, P[1:]):
                if y <= b:
                    return u + (v - u) * (y - a) / (b - a)
            return P[-1][1]
        return (g(y - .025) + 2 * g(y) + g(y + .025)) / 4
    return f


XO = curve([(.33, .55), (.20, .92), (.15, .935), (-.10, .905), (-.35, .845), (-.62, .745), (-.88, .60), (-1.10, .43), (-1.25, .29), (-1.36, .165)])
XI = curve([(.40, .27), (-.13, .27), (-.25, .15), (-1.40, .148)])
ZC = curve([(.4, .855), (-.3, .855), (-.9, .80), (-1.36, .705)])
ZB = curve([(.4, .535), (-.5, .54), (-1.0, .575), (-1.36, .66)])


def ztop(x, y):
    return ZC(y) - .25 * max(0, (x - XI(y)) / .76) ** 1.7


def diamond(K, c, nrm, w, l, up=(0, 0, 1), h=.5, mat="gem"):
    """Faceted red lozenge in a gold frame."""
    c = Vector(c)
    with K.at(aim(c, c + Vector(nrm), up), scale(w, l, w)):
        K.revolve([(1.22, -.3), (1.20, .08, "trim"), (1.02, .16, "trim"), (.96, .06, mat), (.45, h, mat), (.03, h * 1.12, mat)], "trim", 4)


def prong(K, s):
    """One half of the hull, s = side."""
    P = lambda x, y, z: (s * x, y, z)
    ys = [.31, .24, .17, .08, -.08, -.17, -.25, -.40, -.60, -.80, -1.0, -1.14, -1.25, -1.33, -1.355]
    fs = [0, .10, .25, .42, .60, .78, .92, 1]
    L = []
    for y in ys:                                                   # the bone body
        a, b, zb = XI(y), XO(y), ZB(y)
        x = [a + .008 + (b - a - .012) * f for f in fs]
        L.append([P(a, y, zb), P(a, y, ztop(a, y) - .018)] + [P(q, y, ztop(q, y)) for q in x] + [P(b, y, ztop(b, y) - .02), P(b - .015, y, zb + .012), P(max(b - .06, a + .004), y, zb)])
    K.loft(L, "bone")
    L = []                                                         # black keel
    for y in ys[1:-2]:
        a, b, zb = XI(y), XO(y), ZB(y)
        i, o = a + (b - a) * .10, b - (b - a) * .14
        L.append([P(i, y, zb + .02), P(o, y, zb + .02), P(o - .03, y, zb - .035), P(i + .03, y, zb - .035)])
    K.loft(L, "dark")
    for y0, y1, c1 in ((.265, -.115, 0), (-.135, -.52, 0), (-.54, -1.02, .10)):    # three black plates on the back, over the outer edge
        N, L = 6, []
        for i in range(-1, N + 2):
            y = y0 + (y1 - y0) * min(max(i / N, 0), 1)
            up = -.012 if i in (-1, N + 1) else .014
            a, b = XI(y), XO(y)
            i0 = a + (.155 if y > -.13 else .155 - .07 * min(1, (-.13 - y) / .14))
            row, low = [], []
            for f in (0, .03, .2, .4, .6, .8, .95):
                yy = y + c1 * (1 - f) * max(0, (y0 - y) / (y0 - y1)) * 1.0
                x = i0 + (b - i0) * f
                row.append(P(x, yy, ztop(x, y) + (up if f else -.012)))
            e = .012 if up > 0 else -.010
            low = [P(b + e, y, ztop(b, y) - .012), P(b + e - .006, y, ZB(y) + .045), P(b - .03, y, ZB(y) + .045), P(b - .05, y, ztop(b, y) - .03)]
            L.append(row + low + [P(i0 + (b - i0) * .5, y, ztop(i0 + (b - i0) * .5, y) - .03)])
        K.loft(L, "dark")
    for y, f in ((.06, .72), (-.30, .70), (-.72, .60)):            # ports and ribs on the plates
        x = XI(y) + (XO(y) - XI(y)) * f
        n = Vector((s * .30, 0, 1))
        with K.at(aim(P(x, y, ztop(x, y) + .008), Vector(P(x, y, ztop(x, y))) + n)):
            K.revolve([(.058, -.01), (.055, .014, "trim"), (.044, .018, "trim"), (.040, .006, "dark"), (.02, .012, "dark"), (.002, .014, "dark")], "trim", 12)
    for y in (.17, -.05, -.22, -.42, -.64, -.84):
        a = XI(y) + (.19 if y > -.13 else .11)
        q = [Vector(P(a + (XO(y) - a) * f, y - .02 * f, ztop(a + (XO(y) - a) * f, y) + .013)) for f in (.02, .35, .68, .96)]
        K.tube(q, [.004, .011, .011, .004], "dark", 5, 6)
    gem(K, P(XI(-1.13) + .095, -1.13, ztop(.25, -1.13) - .004), (s * .15, -.15, 1), .034, (s * -.2, -1, 0), 1.7, 10, low=True)
    for y0, y1 in ((-.32, -.60), (-.64, -.92)):                     # slits in the inner wall
        y = (y0 + y1) / 2
        z = (ZC(y) + ZB(y)) / 2
        K.box(P(XI(y) + .002, y, z), (.024, y0 - y1, .085), "dark", .008, rx(5))
    K.box(P(.267, 0, .70), (.026, .20, .13), "dark", .008)


D = Vector((0, .636, .772))                                        # up the wing plate; its face looks to -y and up
NRM = Vector((0, -.772, .636))
FOOT = Vector((0, .20, .84))


def plane(s):
    return lambda u, w, v: tuple(Vector((s * u, 0, 0)) + FOOT + D * v + NRM * w)


def wings(K):
    """Broad band below, two posts above it that sweep outwards; the one at +x is notched, as on the old one."""
    pos = plane(1)
    L = []
    for v, hw, th, bow in ((-.05, .50, .03, .05), (-.035, .545, .06, .07), (.03, .56, .075, .085), (.13, .55, .078, .08), (.24, .535, .086, .062), (.33, .520, .090, .050), (.385, .512, .090, .044), (.402, .505, .080, .040), (.408, .49, .04, .03)):
        sec = []
        for k in range(24):
            q = 2 * pi * k / 24
            u = hw * spow(cos(q), .55)
            sec.append(pos(u, bow * (1 - (u / .56) ** 2) + th * spow(sin(q), .45), v))
        L.append(sec)
    K.loft(L, "bone")
    for v, m in ((.215, "trim"), (.175, "dark")):                                 # line across the band
        K.tube([pos(u, .072 + .065 * (1 - (u / .56) ** 2) + (.010 if v > .2 else .004), v + .03 * (1 - (u / .56) ** 2)) for u in (-.50, -.3, 0, .3, .50)], [.004, .011, .011, .011, .004], m, 6, 12)
    for i in range(5):
        u = -.24 + .12 * i
        a = Vector(pos(u, .077 + .085 * (1 - (u / .56) ** 2), .08))
        with K.at(aim(a, a + NRM, D)):
            bead(K, 0, 0, .075, .036, -.01, .02, "trim" if i == 2 else "dark", .012, .008)
    IN = {-1: [(.145, .22), (.145, .50), (.145, .78), (.145, 1.00), (.150, 1.15), (.30, 1.215), (.675, 1.232)],
          1: [(.145, .22), (.145, .50), (.150, .70), (.255, .86), (.280, 1.03), (.36, 1.195), (.675, 1.232)]}
    OU = [(.535, .14), (.495, .40), (.445, .62), (.400, .82), (.395, .96), (.455, 1.07), (.675, 1.175)]
    WI = [.085, .078, .068, .058, .050, .040, .010]
    for s in (-1, 1):
        B = Blade(K, IN[s], OU, WI, plane(s))
        over = (0, 1, 1, .62)
        B.skin("bone", N=20, n=14, p=.62)
        B.skin("dark", -.02, .10, .72, .10, .62, 10, 8, .7, 0, (.3, .3))          # dark lining of the slot
        for i, u in enumerate((.20, .275, .35) if s < 0 else (.345,)):            # the ovals near the top
            c = Vector(plane(s)(u, .040, 1.00 + (.02 if s > 0 else 0)))
            with K.at(aim(c, c + NRM, D), scale(1.12, 2.3, 1.12)):
                K.revolve([(.031, -.02), (.031, .013, "bone"), (.024, .020, "bone"), (.019, .008, "dark"), (.010, .012, "dark"), (.002, .013, "dark")], "bone", 12)
        ribbon(K, [(.30, .55), (.45, .55), (.60, .52)], .018, .010, "trim", B.on_side(1, over), 9)
        B.gem(.20, .55, .036, 1, over, 1.6, 10, low=True)
        for t in (.80, .85, .90):                                                 # dark bars on the swept tip
            B.skin("dark", .12, .92, 1.05, t, t + .014, 1, 8, .62, .004)


def thruster(K, s):
    a, b = Vector((s * .66, .76, .90)), Vector((s * 1.055, 1.03, .555))
    with K.at(aim(a, b, (0, 0, 1))):
        L = (b - a).length
        with K.at(rz(0)):                                          # ribbed cowl
            K.plate(rect(.40, .42), [(.03, -.075, "dark"), (0, -.05, "dark"), (0, .02, "dark"), (.02, .035, "dark"), (.05, .04, "dark")], .06, 3)
            K.plate(rect(.35, .37), [(.02, -.060, "dark"), (0, -.085, "dark"), (.012, -.097, "dark"), (.03, -.097, "dark"), (.036, -.082, "dark")], .05, 3)
            for i in range(8):
                K.box((0, -.133 + .038 * i, -.092), (.265, .021, .028), "dark", .007)
        K.revolve([(.13, .03), (.145, .06, "bone"), (.160, .12, "bone"), (.165, .22, "bone"), (.150, .32, "bone"), (.125, .37, "bone"), (.122, .375, "trim"), (.122, .395, "trim"), (.098, .40, "dark"),
                   (.105, .42, "dark"), (.105, L - .03, "dark"), (.095, L - .012, "dark"), (.075, L - .012, "dark"), (.065, L - .05, "dark")], "bone", 14)
        for k in range(5):
            with K.at(rz(72 * k + 90)):
                diamond(K, (.163, 0, .20), (1, 0, .06), .046, .092, (0, 0, 1))
        K.ring((0, 0, L - .055), .106, .010, "trim", n=14, ns=6)
    for p, q, w, h in (((.26, .40, .69), (.86, .80, .69), .15, .06), ((.30, .52, .63), (.74, .86, .635), .11, .05)):   # arms
        p, q = Vector((s * p[0], p[1], p[2])), Vector((s * q[0], q[1], q[2]))
        with K.at(aim(p, q, (0, 0, 1))):
            K.box((0, 0, (q - p).length / 2), (w, h, (q - p).length), "bone", .016)
            for i in range(4):
                K.box((0, h / 2, .13 + .10 * i), (w * .62, .016, .045), "dark", .005)
    K.tube([(s * .24, .62, .80), (s * .42, .66, .84), (s * .56, .72, .87), (s * .66, .76, .90)], [.05, .04, .045, .07], "dark", 8, 9)


def engine(K):
    """Behind the wings: black drum with bone hexagon frames, slabs beside it, the gun's post."""
    K.prism([(-.30, .20), (.30, .20), (.34, .55), (.22, .86), (-.22, .86), (-.34, .55)], .56, .74, "dark", .025)
    K.box((0, .19, .775), (.60, .13, .14), "bone", .03)
    K.box((0, .125, .755), (.40, .03, .085), "dark", .008)
    with K.at(T(0, .62, .92), ry(90)):
        K.revolve([(.13, -.25), (.145, -.23, "dark"), (.145, .23, "dark"), (.13, .25, "dark")], "dark", 12)
        for z in (-.245, -.02, .205):
            K.revolve([(.145, z), (.185, z + .004, "bone"), (.19, z + .018, "bone"), (.19, z + .034, "bone"), (.18, z + .046, "bone"), (.14, z + .046, "bone")], "bone", 6, start=30)
        for s in (-1, 1):
            K.revolve([(.095, s * .20), (.095, s * .262, "trim"), (.075, s * .275, "trim"), (.06, s * .262, "gem"), (.03, s * .285, "gem"), (.003, s * .29, "gem")], "trim", 12)
    for s in (-1, 1):
        K.box((s * .33, .58, .86), (.05, .34, .30), "dark", .018, ry(s * 18))
        K.box((s * .345, .58, 1.005), (.06, .36, .035), "bone", .012, ry(s * 18))
    K.cyl((0, .43, .80), (0, .43, 1.20), .085, "dark", .062, 12, .02)
    for z in (1.02, 1.08, 1.14):
        K.ring((0, .43, z), .068, .016, "dark", n=12, ns=6)


def cradle(K, y, z):
    """Fork that carries the gun, on the pitch bone; y, z = its pivot."""
    K.cyl((-.10, y, z), (.10, y, z), .055, "trim", n=12, bevel=.012)
    for s in (-1, 1):
        K.box((s * .085, y - .02, z + .10), (.035, .12, .24), "bone", .014, rx(-14))
        K.cyl((s * .095, y, z), (s * .125, y, z), .045, "dark", n=10, bevel=.01)


def hull(K):
    for s in (-1, 1):
        prong(K, s)
        thruster(K, s)
    wings(K)
    engine(K)


def shuriken(K):
    """Shuriken cannon; local z = forwards from the tail, y = up."""
    a, b = Vector((0, 1.095, 1.420)), Vector((0, -1.40, 1.705))
    with K.at(aim(a, b)):
        K.revolve([(.085, .03), (.10, .0, "dark"), (.128, .0, "bone"), (.135, .03, "bone"), (.122, .08, "bone"), (.102, .13, "bone"), (.112, .20, "bone"), (.142, .30, "bone"), (.150, .40, "bone"), (.128, .50, "bone"),
                   (.105, .53, "dark"), (.105, .56, "dark"), (.150, .59, "bone"), (.166, .67, "bone"), (.163, .78, "bone"), (.135, .90, "bone"), (.090, .985, "bone"), (.078, .99, "trim"), (.078, 1.015, "trim"), (.058, 1.02, "dark"), (.058, 1.10, "dark")], "dark", 14, .94, 1.0)
        for k in range(5):                                         # crown of lozenges at the tail
            with K.at(rz(90 + 42 * (k - 2))):
                diamond(K, (.138, 0, .335), (1, 0, -.22), .040, .085, (0, 0, 1))
        for s in (-1, 1):                                          # ports on the flanks
            for z, y, r in ((.64, .05, .020), (.71, .055, .022), (.79, .05, .020), (.67, -.03, .016), (.735, -.035, .016)):
                x = .94 * sqrt(max(.160 ** 2 - y * y, .001))
                gem(K, (s * x, y, z), (s, y * 4, 0), r, (0, 0, 1), 1.5, 8, low=True)
        diamond(K, (0, .160, .74), (0, 1, 0), .042, .075, (0, 0, 1))
        secs = [(1.05, .06, .062), (1.07, .100, .085), (1.15, .188, .108), (1.21, .192, .112), (1.32, .142, .106), (1.45, .082, .098), (1.55, .052, .100), (1.57, .040, .080)]
        K.loft([[(w * spow(cos(q), 1.25), h * spow(sin(q), 1.1), z) for q in (2 * pi * k / 14 for k in range(14))] for z, w, h in secs], "bone")     # arrow head
        for x, z in ((-.082, 1.20), (0, 1.215), (.082, 1.20)):
            diamond(K, (x, .114 - abs(x) * .20, z), (x * 6, 1, .05), .034, .076, (0, 0, 1))
        for s in (-1, 1):
            gem(K, (s * .135, -.050, 1.30), (s * .55, -1, 0), .022, (0, 0, 1), 1.6, 8, low=True)
            K.tube([(s * .19, .005, 1.24), (s * .135, .005, 1.41), (s * .065, .005, 1.56)], [.014, .012, .008], "dark", 6, 5)
        K.box((0, .150, 1.58), (.055, .090, .12), "bone", .016)     # rear sight
        K.cyl((-.034, .165, 1.58), (.034, .165, 1.58), .019, "dark", n=8, bevel=.004)
        K.box((0, .084, 2.00), (.044, .060, .96), "dark", .012)     # barrels: dark core between bone rails, a second one below
        for s in (-1, 1):
            K.box((s * .033, .074, 2.01), (.022, .040, 1.00), "bone", .007)
        K.cyl((0, -.012, 1.48), (0, -.012, 2.43), .024, "bone", n=8, bevel=.006)
        K.cyl((0, -.012, 2.42), (0, -.012, 2.44), .014, "gem", n=8, bevel=.002)
        for z in (1.72, 1.96, 2.20):
            K.box((0, .036, z), (.080, .095, .030), "trim", .008)
        K.box((0, .030, 2.40), (.070, .100, .060), "bone", .012)
        with K.at(T(0, 0, 0), ry(-90)):                             # foresight: a fin at the muzzle
            K.prism([(2.32, .10), (2.51, .05), (2.515, .10), (2.475, .215), (2.445, .215)], -.018, .018, "bone", .006)
        K.box((0, .078, 2.48), (.085, .045, .055), "bone", .012)
        H = [(0, .10, .47), (0, .270, .50), (0, .318, .68), (0, .270, .86), (0, .06, 1.03)]     # carrying hoop
        K.tube(H, .027, "dark", 8, 20)
        for t in (.18, .32, .46, .60, .74):
            p, q = spline(H, t), spline(H, t + .03)
            K.cyl(p, q, .034, "dark", n=8, bevel=.005)
        K.tube([(.03, -.10, .84), (.03, -.165, .93), (.03, -.17, 1.06), (.03, -.10, 1.16)], .020, "dark", 7, 10)
        K.tube([(-.03, -.10, .88), (-.03, -.150, .97), (-.03, -.145, 1.06), (-.03, -.09, 1.13)], .013, "trim", 6, 8)
        K.box((0, -.15, .60), (.07, .10, .20), "dark", .02)


def brightlance(K):
    """Bright lance, the big sister of the ones on the listening post; local z = forwards from the tail, y = up."""
    a, b = Vector((0, 1.80, 1.425)), Vector((0, -1.69, 2.02))
    with K.at(aim(a, b)):
        with K.at(T(0, .005, .0), rx(-14)):                         # bright tail block with cooling fins
            K.box((0, 0, .06), (.135, .150, .19), "glass", .02)
            for i in range(4):
                K.box((0, 0, -.015 + .048 * i), (.165, .180, .020), "dark", .007)
        K.revolve([(.07, .13), (.10, .16, "bone"), (.125, .26, "bone"), (.130, .40, "bone"), (.105, .50, "bone"), (.085, .515, "dark"), (.085, .555, "dark"), (.115, .565, "trim"), (.115, .60, "trim"), (.108, .605, "bone"),
                   (.142, .70, "bone"), (.146, .83, "bone"), (.118, .94, "bone"), (.082, 1.00, "bone"), (.075, 1.005, "trim"), (.075, 1.04, "trim"), (.054, 1.045, "dark"), (.054, 1.10, "dark"),
                   (.095, 1.115, "bone"), (.114, 1.20, "bone"), (.108, 1.36, "bone"), (.078, 1.80, "bone"), (.056, 2.20, "bone"), (.046, 2.45, "bone"), (.047, 2.65, "bone"), (.058, 2.95, "bone"), (.066, 3.18, "bone"), (.068, 3.24, "bone"),
                   (.074, 3.245, "trim"), (.074, 3.275, "trim"), (.056, 3.285, "dark"), (.050, 3.30, "glass"), (.034, 3.42, "glass"), (.003, 3.53, "glass")], "bone", 14)
        for k in range(3):
            with K.at(rz(90 + 120 * k)):
                K.tube([(.054, 0, 3.27), (.061, 0, 3.33), (.030, 0, 3.45)], [.021, .025, .004], "gem", 6, 4)
        for s in (-1, 1):
            for i in range(5):                                     # vents along the body
                K.tube([(s * .10, .035, .655 + i * .065), (s * .147, .055, .665 + i * .065), (s * .095, .118, .675 + i * .065)], [.009, .018, .008], "dark", 6, 4)
            gem(K, (s * .128, 0, .34), (s, 0, 0), .040, (0, 0, 1), 1.6, 10)
            K.tube([(s * .080, .060, 1.16), (s * .070, .052, 1.60), (s * .044, .034, 2.15)], [.004, .011, .004], "trim", 6, 8)
            gem(K, (s * .112, 0, 1.28), (s, 0, 0), .030, (0, 0, 1), 1.9, 10, low=True)
        K.tube([(0, .095, .20), (0, .165, .38), (0, .160, .72), (0, .09, .98)], [.022, .050, .046, .012], "bone", 8, 8, flat=.8)      # fin on the back
        for z in (.36, .50, .64):
            K.box((0, .205 - .02 * (z - .5) ** 2, z), (.030, .022, .075), "dark", .006)
        K.tube([(0, -.10, .56), (0, -.165, .78), (0, -.16, 1.05), (0, -.095, 1.26)], [.022, .042, .034, .030], "dark", 8, 10)
        K.box((0, -.120, 1.30), (.085, .040, .24), "glass", .013)    # sight under the root
        K.box((0, -.120, 1.30), (.100, .050, .10), "dark", .010)
        for t, r in ((1.38, .107), (2.45, .046), (2.55, .046)):     # fine bands on the long barrel
            K.revolve([(r - .004, t - .016), (r + .006, t - .010, "trim"), (r + .006, t + .010, "trim"), (r - .005, t + .016, "trim")], "trim", 14, caps=False)


def platform(K, lance=False):
    dy = .73 if lance else 0
    with K.on(YAW):
        with K.at(T(0, dy, 0)):
            hull(K)
    tally(K, "hull")
    y, z = (1.25, 1.46) if lance else (.43, 1.31)
    with K.on(PITCH):
        cradle(K, y, z - (.09 if lance else 0))
    if lance:
        with K.on(YAW):
            K.cyl((0, 1.20, 1.10), (0, 1.22, 1.36), .062, "dark", n=12)
    with K.on("grav_platform_brightlance" if lance else "grav_platform_shuriken_cannon"):
        (brightlance if lance else shuriken)(K)
    tally(K, "gun")

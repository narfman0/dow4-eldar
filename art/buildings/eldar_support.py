"""The Eldar support portal in the kit (tier 1 was portal.py): horn(K) is also the horn of the Vaul portal.
support(K, tier): three-pointed deck, three lobes between the points, a horn on each point."""
from eldar_more import *

CY = .57                                                           # centre of the threefold symmetry
IN = [(3.40, .30), (3.62, 1.35), (3.70, 2.55), (3.52, 3.75), (3.02, 4.80), (2.28, 5.42), (1.52, 5.60)]
OU = [(5.36, .30), (5.38, 1.25), (5.05, 2.55), (4.52, 3.80), (3.80, 4.85), (2.82, 5.52), (1.60, 5.66)]
WI = [.47, .43, .36, .29, .22, .15, .035]


def horn(K, N=26, ribs=22, fins=9, n=16, m=26, mast=True):
    """x = away from the centre (foot 3.4..5.4), z = up from .30 to 5.66, y = sideways. N, n, m = steps along and round, round parts."""
    B = Blade(K, IN, OU, WI)
    B.skin("dark", .10, 1.0, N=N, n=n, p=.85)
    over = (0, .47, 1.16, .72)
    B.skin("bone", 0, lambda t: .47 + .30 * max(0, t - .6) / .4, lambda t: 1.16 * (.55 + .45 * min(1, (t - .045) * 17)), .045, 1.0, N, n, .72, .03)
    B.skin("bone", lambda t: .70 - .05 * (t - .05) / .6, lambda t: .80 - .03 * (t - .05) / .6, lambda t: 1.08 * max(sin(pi * min(max((t - .03) / .64, 0), 1)), .02) ** .35, .05, .65, N * 3 // 4, max(8, n - 6), .8)
    B.ribs(.07, .77, ribs, "dark", 0, .62, .035, .07, .04)
    B.fins(.33, .063, fins)
    for sy in (-1, 1):
        for t, r in ((.20, .165), (.40, .152), (.585, .130), (.745, .098)):
            B.gem(t, .24, r, sy, over, 1.55, max(10, m // 2 + 1))
        with K.at(aim((4.62, sy * .28, 1.38), (4.62, sy, 1.38), (0, 0, 1))):
            boss(K, .62, m - 2, h=1.05)
    gem(K, B.at(.115, 1.0, 0) + Vector((.0, 0, 0)), (1, 0, .05), .13, (0, 0, 1), 1.5, 14, sink=.5)           # low on the back
    i, o, w = B.frame(.03)
    for f0, f1, wd, z0, z1, mt in ((-.13, 1.10, 1.45, .26, .50, "bone"), (-.07, 1.05, 1.24, .44, .70, "trim"), (-.04, 1.035, 1.14, .62, .82, "dark")):
        a, b = i.x + (o.x - i.x) * f0, i.x + (o.x - i.x) * f1
        with K.at(T((a + b) / 2, 0, 0)):
            collar(K, (b - a) / 2, w * wd, z0, z1, mt, n=m)
    if mast:
        wand(K, (2.72, 0, 5.36), (3.42, 0, 6.05), .046)


def turned(p, k):
    a = radians(120 * k)
    return Vector((p[0] * cos(a) - p[1] * sin(a), p[0] * sin(a) + p[1] * cos(a)))


def support(K, tier=1):
    R1, DZ, TOP = 5.68, .36, .395
    deck = [turned((x, R1), k) for k in range(3) for x in (.58, -.58)]
    side = R1 * .5 + .58 * sin(radians(60))

    def outline(d, r, seg=6):                                       # past 1.0 the three short tips are gone: a triangle with as many points
        if d >= .95:
            return rounded([turned((0, 2 * (side - d)), k) for k in range(3)], .30, 2 * seg + 1)
        return rounded(inset(deck, d), max(r - d * .3, .03), seg)
    steps = [(0, 0, "bone"), (0, .10, "bone"), (.05, .17, "bone"), (.17, .22, "bone"), (.20, .22, "bone"), (.225, .15, "dark"), (.285, .15, "dark"), (.31, .25, "bone"),
             (.36, .31, "bone"), (.44, DZ, "bone"), (1.00, DZ, "bone"), (1.02, .30, "dark"), (1.09, .30, "dark"), (1.11, .37, "bone"), (1.16, TOP, "bone"),
             (1.60, TOP, "bone"), (1.62, .345, "dark"), (1.655, .345, "dark"), (1.675, TOP, "bone")]
    with K.at(rz(180), T(0, CY, 0)):                                # the single horn stands at -y
        K.loft([[(p.x, p.y, z) for p in outline(d, .30)] for d, z, _ in steps], [m for _d, _z, m in steps[1:]], (False, True))
        for k in range(3):
            with K.at(rz(180 + 120 * k)):                           # +y = out over a lobe
                K.plate([(2.75, 2.2), (.60, 5.85), (-.60, 5.85), (-2.75, 2.2)],
                        [(0, 0, "bone"), (0, .08, "bone"), (.05, .15, "bone"), (.16, .20, "bone"), (.24, .215, "bone"), (.33, .19, "bone"), (.36, .09, "dark"), (.46, .085, "dark"), (.49, .125, "dark"), (.54, .13, "dark")], .22, 5)
                if tier == 1:
                    dome(K, (0, 4.42, .12), .92, .66, .36, 30)
                else:
                    pool(K, (0, 4.42, .12), 1.04, .72, .36, 34)
                for sx in (-1, 1):
                    slot(K, sx * .98, 3.55, .66, .19, .125)          # where the lobe meets the deck
                    a, b = Vector((sx * 2.05, 3.10)), Vector((sx * .98, 4.92))
                    u = (b - a).normalized()
                    with K.at(T(a.x, a.y, 0), rz(degrees(atan2(u.y, u.x)))):
                        for i in range(5):
                            pill(K, .22 + i * .15, 0, .07, .26, .13, .05, "trim" if i in (0, 4) else "bone", .03)
            with K.at(rz(120 * k)):                                 # +y = towards a horn
                with K.at(T(0, 1.05, 0)):
                    channel(K, 2.47, .34, TOP, 11)
            with K.at(rz(60 + 120 * k)):                            # script and plaques along a long side
                for i in range(7):
                    pill(K, (-.62, -.42, -.26, 0, .21, .38, .60)[i], side - .72, (.20, .09, .14, .22, .09, .14, .18)[i], .17, DZ, .04, "dark" if i % 2 else "trim", .03)
                for sx in (-1, 1):
                    pill(K, sx * 2.0, side - .72, 1.35, .26, DZ, .035, "bone", .12, .02, 3)
                    pill(K, sx * 2.0, side - .72, 1.05, .07, DZ + .03, .025, "dark", .03, .012)
            with K.at(rz(90 + 120 * k)):
                horn(K)
        K.plate([turned((0, 1.72), k) for k in range(3)], [(0, TOP - .03, "bone"), (0, TOP + .05, "bone"), (.04, TOP + .08, "bone"), (.24, TOP + .08, "bone"), (.27, TOP + .02, "dark"), (.32, TOP + .02, "dark")], .10, 5)
        gem(K, (0, 0, TOP + .05), (0, 0, 1), .30, (0, 1, 0), 1.0, 26)
        with K.at(T(0, -1.78, 0)):
            rune(K, 1.0, .05, "trim", flat(TOP), n=22)

"""The aspect portal as a function: aspect(K, tier). Tier 1 is bld_aspect_portal.py (finished, unchanged), tier 2 has its domes lit.
Threefold round z; the single horn stands at +y, the single long lobe at -y."""
from eldar_more import *

Z = .28                                                            # floor


def aspect(K, tier=1):
    # ---- platform: arm ends (with the horns) and lobes in turn --------------------------------------------------------------
    star = []
    for k in range(3):
        M = rz(120 * k)
        for x, y in ((.29, 2.94), (-.29, 2.94)):                        # arm at 90 deg + 120 k
            star.append(M @ Vector((x, y, 0)))
        a = radians(90 + 120 * k + 18)
        star.append(Vector((2.10 * cos(a), 2.10 * sin(a), 0)))
        M = rz(120 * k + 60)                                            # lobe at 150 deg + 120 k
        for x, y in ((.42, 3.42), (-.42, 3.42)):
            star.append(M @ Vector((x, y, 0)))
        a = radians(90 + 120 * k + 102)
        star.append(Vector((2.10 * cos(a), 2.10 * sin(a), 0)))
    star = [(p.x, p.y) for p in star]
    K.plate(star, [(0, 0, "bone"), (0, .09, "bone"), (.03, .13, "bone"), (.04, .135, "dark"), (.06, .155, "dark"), (.055, .165, "bone"), (.13, Z + .03, "bone"), (.165, Z + .045, "bone"), (.20, Z + .04, "bone"),
                   (.215, Z - .03, "dark"), (.245, Z - .03, "dark"), (.256, Z, "trim"), (.276, Z, "trim"), (.288, Z - .015, "dark"), (.31, Z, "dark")], .08, 4)

    for k in range(3):
        with K.at(rz(120 * k)):                                         # +y = towards a horn
            for s in (1, -1):
                with K.at(scale(s, 1, 1)):                              # bone fields left and right of the horn's foot
                    q = [(.30, 1.36), (.70, .56), (1.03, .73), (.62, 1.80), (.30, 1.80)]
                    K.plate(q, [(0, Z - .02, "bone"), (0, Z + .035, "bone"), (.02, Z + .055, "bone"), (.055, Z + .055, "bone"), (.063, Z + .038, "dark"), (.077, Z + .038, "dark"), (.085, Z + .055, "bone")], .06, 3)
                    with K.at(T(.70, 1.20, Z + .05), rz(-65)):
                        pill(K, 0, 0, .44, .085, 0, .018, "bone", .035, .008, 3)
                        pill(K, 0, 0, .34, .030, .012, .018, "dark", .012, .006)
            with K.at(T(0, .62, 0)):
                channel(K, .82, .20, Z, 7)
        with K.at(rz(120 * k + 60)):                                    # +y = out over a lobe
            (dome if tier == 1 else pool)(K, (0, 1.90, Z), .80, .46, .26, 26, 12)
            t = [(0, 2.52), (.27, 2.96), (-.27, 2.96)]                  # the sign at the tip: a triangle over three bars
            K.plate(t, [(-.012, Z - .02, "bone"), (-.012, Z + .03, "bone"), (0, Z + .045, "bone"), (.045, Z + .045, "bone"), (.055, Z + .012, "dark")], .03, 2)
            for i in range(3):
                pill(K, 0, 2.985 + .058 * i, .56 - .05 * i, .034, Z - .005, .035, "trim" if i == 1 else "bone", .012, .008)
            gem(K, (0, 2.82, Z + .015), (0, 0, 1), .052, (0, 1, 0), 1.0, low=True)
            for s in (1, -1):                                           # vents along the edge
                e0, e1 = Vector((s * .955, 2.05)), Vector((s * .495, 2.92))
                u = (e1 - e0).normalized()
                with K.at(T(e0.x, e0.y, 0), rz(degrees(atan2(u.y, u.x)))):
                    for i in range(5):
                        pill(K, .30 + i * .095, 0, .055, .085, Z + .04, .025, "trim" if i in (0, 4) else "dark", .014, .008)
            with K.at(aim((0, 3.41, .075), (0, 4, .075), (0, 0, 1))):  # slit in the front of the lobe
                K.plate(oval(.17, .032, .5, 14), [(-.02, -.02, "bone"), (-.02, .02, "bone"), (0, .02, "bone"), (.008, .008, "dark")], .02, 1)

    # the disc in the middle: the rune, or lit like the lobes' domes
    if tier == 1:
        with K.at(T(0, 0, Z)):
            K.revolve([(1.0, -.02), (1.0, .05, "bone"), (.97, .075, "bone"), (.90, .075, "bone"), (.885, .035, "dark"), (.85, .035, "dark"), (.835, .07, "trim"), (.80, .07, "trim"),
                       (.785, .045, "dark"), (.70, .06, "dark"), (.10, .10, "dark")], "bone", 36, .62, .62)
            rune(K, .56, .035, "trim", flat(.083))
            for i in range(18):
                with K.at(rz(20 * i)):
                    pill(K, .44, 0, .055, .05, .055, .02, "dark", .012, .008)
    else:
        pool(K, (0, 0, Z), .58, .58, .22, 30, 12)

    # ---- horns, x = outwards ----------------------------------------------------------------------------------------------------
    IN = [(1.40, Z), (1.46, .95), (1.40, 1.75), (1.20, 2.55), (.88, 3.20), (.52, 3.66), (.20, 3.92)]
    OU = [(2.72, Z), (2.56, 1.00), (2.30, 1.90), (1.93, 2.75), (1.45, 3.55), (.88, 4.12), (.24, 4.40)]
    WI = [.25, .235, .215, .195, .18, .16, .115]
    for k in range(3):
        with K.at(rz(90 + 120 * k)):
            B = Blade(K, IN, OU, WI)
            B.skin("dark", .08, 1.0, N=26, n=16, p=.7)
            f1 = lambda t: .37 + .10 * max(0, t - .6)
            over = (0, f1, 1.2, .55)
            B.panels("bone", 0, f1, 1.2, [.05, .27, .52, .77, .985], 5, 12)
            B.skin("bone", .60, .67, 1.08, .16, .50, 10, 8, .8, 0, (.2, .2))                          # narrow second rib, as on the support portal
            for ta, tb, tip in ((.26, .43, (2.52, 2.52)), (.46, .62, (2.10, 3.36)), (.66, .81, (1.50, 4.06))):
                thorn(K, B, ta, tb, tip, wide=.66, bite=.36)
            B.fins(.03, .055, 4, .26, .02, wide=.75, up=.8, root=.12, thick=.13)
            for side in (1, -1):
                for t, f, r in ((.335, .56, .125), (.56, .62, .115), (.79, .62, .10)):
                    B.gem(t, f, r, side, (.08, 1, 1, .7), 1.45, 14)
                B.gem(.155, .18, .055, side, over, 1.2, low=True)
                ribbon(K, [(.60, .74), (.68, .73), (.76, .70)], .022, .02, "trim", B.on_side(side, (.08, 1, 1, .7)), 9)
                c = B.at(.075, .60, side * .225)                                                       # round housing by the foot
                with K.at(aim(c, c + Vector((0, side, 0)))):
                    boss(K, .33, 22, h=1.15)
            # equipment on the inner edge: a ribbed box with a row of small gems, a bone block below, a hose above
            B.skin("dark", -.13, .06, .62, .19, .50, 8, 10, .45)
            B.ribs(.205, .485, 9, "dark", -.13, .72, .012, .035, .028)
            for i in range(5):
                t = .235 + .055 * i
                c, n_ = B.at(t, -.155, 0), B.at(t, -.4, 0) - B.at(t, 0, 0)
                gem(K, c, n_, .030, (0, 0, 1), 1.2, low=True)
            B.skin("bone", -.17, .06, .80, .075, .165, 3, 12, .45, 0, (.7, .7))
            for y in (-.075, .075):
                gem(K, B.at(.12, -.17, y), B.at(.12, -.4, 0) - B.at(.12, 0, 0), .048, (0, 0, 1), 1.6, low=True)
            a, b = B.at(.50, -.06, .05), B.at(.575, .02, .05)
            K.tube([a, a.lerp(b, .3) + Vector((-.11, 0, .02)), a.lerp(b, .75) + Vector((-.10, 0, .02)), b], .022, "trim", 7, 12)
            with K.at(T(2.04, 0, 0)):
                socket(K, .70, .30, Z, .26, 26)
            # horn's end: ribbed face over the keystone
            for i in range(4):
                K.ball((.225, 0, 4.00 + .10 * i), (.04, .10, .032), "trim" if i == 3 else "dark", 8, 5)

    # ---- keystone ------------------------------------------------------------------------------------------------------------------
    tri = lambda r: [(r * cos(radians(90 + 120 * k)), r * sin(radians(90 + 120 * k))) for k in range(3)]
    K.plate(tri(.74), [(.17, 3.52, "dark"), (.03, 3.56, "dark"), (0, 3.60, "dark"), (.01, 3.68, "dark"), (.05, 3.70, "dark"), (.06, 3.72, "trim"), (.04, 3.76, "trim"), (.05, 3.80, "trim"),
                       (.08, 3.81, "bone"), (.07, 3.88, "bone"), (.10, 3.91, "bone"), (.16, 3.91, "bone"), (.18, 3.88, "dark")], .10, 4)
    gem(K, (0, 0, 3.885), (0, 0, 1), .125, (0, 1, 0), 1.0, 16)
    K.revolve([(.03, 3.22), (.07, 3.28, "gem"), (.085, 3.35, "gem"), (.06, 3.40, "gem"), (.12, 3.41, "trim"), (.13, 3.44, "trim"), (.10, 3.47, "trim"), (.16, 3.50, "dark"), (.22, 3.54, "dark")], "dark", 16)

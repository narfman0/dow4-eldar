"""Listening post, tier 3: the decks and horns of tier 2 on a broad flared base, three pairs of horns, a keyhole stele in front
and behind, a slatted body between them, and two bright lances that turn. Front = -y."""
from eldar_post import *
from eldar_more import *

PROF = [(0, 1.965, 1.955), (.05, 1.965, 1.955), (.15, 1.90, 1.915), (.17, 1.86, 1.885), (.30, 1.72, 1.85), (.44, 1.59, 1.815), (.58, 1.50, 1.785), (.70, 1.46, 1.765)]   # z, half width, half depth


def base(K):
    """Concave sides, slanting ends, bone rims below and above, a black floor round the lower deck."""
    q = lambda hx, hy, z, r=.05: [(p.x, p.y, z) for p in rounded(rect(2 * hx, 2 * hy), r, 2)]
    L, M = [q(*PROF[0][1:], 0)], []
    for z, x, y in PROF[1:]:
        L.append(q(x, y, z)); M.append("bone" if z < .16 else "dark")
    for dx, z, m in ((-.005, .705, "trim"), (-.005, .725, "trim"), (-.04, .735, "bone"), (-.04, .80, "bone"), (.0, .84, "bone"), (.10, .84, "bone"), (.12, .775, "dark"), (.145, .775, "dark"), (.155, .80, "trim"), (.175, .80, "trim"), (.185, .78, "dark")):
        L.append(q(1.46 - dx, 1.765 - dx, z)); M.append(m)
    K.loft(L, M, (False, True))
    for d in (1, -1):                                              # ends: fields between bone bars, gems, beads
        a, b = Vector((0, -1.915, .15)), Vector((0, -1.765, .70))
        up = (b - a).normalized()
        with K.at(rz(0 if d > 0 else 180), aim(a, a + Vector((0, -up.z, up.y)), up)):
            H = (b - a).length
            if True:
                for s in (1, -1):
                    pill(K, s * .56, H * .5, .15, H + .04, -.03, .075, "bone", .03, .02)
                    for i in range(6):
                        bead(K, s * .98, .05 + i * H * .165, .075, .062, -.03, .065 if i % 2 else .05, "trim" if i % 3 == 1 else "dark", .02, .012)
                    gem(K, (s * 1.22, H * .50, .0), (0, 0, 1), .088, (0, 1, 0), 1.55, 14, sink=.6)
                    pill(K, s * 1.54, .085, .34, .10, -.03, .075, "bone", .03, .02)
                    K.plate(rect(.50, H * .66, 0, H * .5), [(0, -.02, "dark"), (0, .012, "dark"), (.02, .028, "dark"), (.045, .028, "dark"), (.055, .008, "dark")], .04, 2) if s > 0 else None
                    pill(K, s * .775, H * .5, .17, H * .74, -.03, .05, "dark", .03, .015)
                with K.at(T(0, H * .5, 0), rz(90)):
                    script(K, H * .5, .09, .004, .03, 5)
    P = [(x, z) for z, x, _ in PROF[2:]]
    for s in (1, -1):                                              # sides: grown ribs up the hollow, bone corner blocks, a slit
        for y in (-1.26, -.63, 0, .63, 1.26):
            K.tube([(s * (x - .015), y * (1 - .06 * i / 5), z) for i, (x, z) in enumerate(P)], [.035, .055, .045, .04, .045, .06], "dark", 5, 5)
        for y in (-1.66, 1.66):
            K.box((s * 1.80, y, .235), (.17, .30, .085), "bone", .02, ry(s * 42))
    for d in (1, -1):                                              # floor in front of and behind the deck
        with K.at(T(0, d * 1.47 + (.10 if d > 0 else 0), 0)):
            script(K, .95, .10, .775, .03, 8)
        for s in (1, -1):
            for i in range(4):
                bead(K, s * .98, d * (1.375 + .078 * i) + (.085 if d > 0 else 0), .075, .058, .775, .05, "trim" if i == 1 else "dark", .02, .012)


def neck(K, z):
    prof = [(1.02, z - .03)]
    for i in range(5):
        a = z + .02 + i * .085
        prof += [(1.0 - .03 * (i % 2), a), (1.0, a + .03), (1.0, a + .055), (.955, a + .07)]
    K.loft([[(x, y + CY, zz) for x, y in oval(r * .96, r * .98, .55, 20)] for r, zz in prof], "dark", (False, False))
    for a in range(4):
        d = Vector((sin(pi / 2 * a), -cos(pi / 2 * a), 0))
        gem(K, d * (.96 if a % 2 else .98) + Vector((0, CY, z + .21)), d, .095, (0, 0, 1), 1.4, 14, low=True)


def keystone(K, z, y, top, d):
    """The keyhole stone, looking to -y (d = 1) or +y (-1), a ribbed pipe left and right."""
    H = top - z
    with K.at(T(0, y, z), rz(0 if d > 0 else 180)):
        with K.at(rx(90)):
            q = [(-.27, 0), (.27, 0), (.26, H * .8), (.23, H * .95), (.14, H), (-.14, H), (-.23, H * .95), (-.26, H * .8)]
            K.plate(q, [(0, -.16, "bone"), (0, .10, "bone"), (.03, .15, "bone"), (.05, .155, "bone")], .05, 3)
            K.plate(q, [(.05, .16 * -1.2, "bone"), (0, -.15, "bone")], .05, 3, False)
            c = H * .77
            with K.at(T(0, c, 0)):
                K.revolve([(.225, .10), (.225, .175, "trim"), (.195, .19, "trim"), (.180, .16, "dark"), (.12, .163, "dark"), (.11, .175, "dark"), (.004, .185, "dark")], "trim", 22)
            K.plate(rect(.17, c - .16, 0, (c - .16) / 2 + .02), [(-.03, .14, "trim"), (-.03, .172, "trim"), (-.012, .172, "trim"), (0, .160, "dark")], .03, 2)
            for i in range(7):
                bead(K, 0, .12 + i * (c - .34) / 6.4, .12, .085, .158, .03, "dark", .02)
        for s in (1, -1):
            n = 20
            K.loft([[(s * .355 + (.105 if i % 2 else .082) * cos(a), (.105 if i % 2 else .082) * 1.3 * sin(a), -.02 + H * .93 * i / n) for a in (2 * pi * k / 7 for k in range(7))] for i in range(n + 1)], "dark")
            K.ball((s * .355, 0, H * .92), (.10, .125, .08), "trim", 10, 5, half=True)


def body(K, z, y0, y1, top):
    """Slatted machine body between the two stones."""
    w, ym, L = .60, (y0 + y1) / 2, y1 - y0
    K.box((0, ym, (z + top) / 2 - .02), (2 * w, L, top - z), "dark", .07, seg=2)
    for s in (1, -1):
        for i in range(9):
            v = z + .34 + i * (top - z - .62) / 8
            K.tube([(s * (w - .01), y0 + .10, v), (s * (w + .015), ym, v), (s * (w - .01), y1 - .10, v)], [.022, .040, .022], "dark", 6, 4)
        P = [(s * (w + .02), y0 + .02, z + .20), (s * (w + .15), ym - .2, z + .12), (s * (w + .15), ym + .2, z + .12), (s * (w + .02), y1 - .02, z + .20)]      # hose
        K.tube(P, .055, "dark", 8, 12)
        for i in range(5):
            a, b = spline(P, (i + .5) / 5.5), spline(P, (i + .9) / 5.5)
            K.cyl(a, a.lerp(b, .55), .072, "trim" if i in (0, 4) else "dark", n=8, bevel=.01)
        pill(K, s * .47, ym, .13, L - .10, top - .035, .05, "dark", .04, .02)                    # roof rails
    pill(K, 0, ym, .56, L - .06, top - .035, .035, "dark", .05, .02)
    for i in range(4):
        bead(K, 0, ym - .12 + .085 * i, .30, .045, top - .005, .03, "bone" if i in (0, 3) else "trim", .015, .01)
    with K.at(T(0, y0 + .12, 0)):
        script(K, .40, .08, top - .005, .025, 5)


def lance(K, x, z=1.35):
    """Bright lance along -y; everything on the pitch bone."""
    s = 1 if x > 0 else -1
    with K.at(T(x, 0, z), rx(90)):                                 # local z = forwards (-y), y = up
        K.revolve([(.02, -1.18), (.075, -1.15, "bone"), (.115, -1.02, "bone"), (.12, -.86, "bone"), (.10, -.76, "bone"), (.085, -.74, "dark"), (.085, -.69, "dark"), (.115, -.67, "trim"), (.115, -.62, "trim"),
                   (.105, -.60, "bone"), (.14, -.50, "bone"), (.145, -.34, "bone"), (.12, -.20, "bone"), (.09, -.12, "bone"), (.075, -.10, "trim"), (.075, -.05, "trim"), (.055, -.03, "dark"), (.055, .02, "dark"),
                   (.09, .04, "bone"), (.108, .16, "bone"), (.098, .55, "bone"), (.076, 1.15, "bone"), (.056, 1.70, "bone"), (.050, 1.95, "bone"), (.060, 2.06, "bone"), (.066, 2.12, "bone"),
                   (.072, 2.125, "trim"), (.072, 2.155, "trim"), (.055, 2.165, "dark"), (.050, 2.18, "glass"), (.034, 2.30, "glass"), (.003, 2.43, "glass")], "bone", 12)
        for k in range(3):                                         # red petals round the crystal tip
            with K.at(rz(90 + 120 * k)):
                K.tube([(.052, 0, 2.15), (.060, 0, 2.21), (.030, 0, 2.33)], [.020, .024, .004], "gem", 6, 4)
        with K.at(T(0, .02, -1.17), rx(-20)):                      # bright tail block with fins
            K.box((0, 0, -.06), (.15, .17, .17), "glass", .02)
            for i in range(3):
                K.box((0, 0, -.115 + .055 * i), (.175, .195, .022), "dark", .008)
        K.tube([(0, .10, -.98), (0, .165, -.74), (0, .16, -.42), (0, .09, -.14)], [.025, .055, .05, .012], "bone", 8, 6, flat=.8)
        K.tube([(s * .02, -.10, -.62), (s * .02, -.165, -.36), (s * .02, -.15, -.02), (s * .02, -.10, .14)], [.022, .045, .032, .03], "dark", 7, 7)
        K.box((s * .02, -.115, .10), (.09, .035, .20), "glass", .012)                             # the bright sight under the root
        for i in range(5):
            K.tube([(s * .10, .035, -.60 + i * .08), (s * .146, .06, -.585 + i * .08), (s * .10, .12, -.57 + i * .08)], [.010, .020, .008], "dark", 6, 4)
        gem(K, (s * .138, -.02, -.36), (s, 0, 0), .045, (0, 0, 1), 1.6, 12)


def post_3(K):
    z, u = 1.0, 1.72
    base(K)
    tally(K, "base")
    deck(K, 1.34, 1.36, z)
    studs(K, z, 1.34, 1.36)
    neck(K, z)
    deck(K, 1.20, 1.24, u, .30, .42)
    studs(K, u, 1.20, 1.24)
    tally(K, "decks+neck")
    yf, yr = -.52, .80
    teeth = ((.10, .28, 1.54, .30), (.32, .50, 1.72, .545), (.54, .74, 1.88, .80))
    gems = ((.28, .72, .105), (.50, .66, .11), (.72, .60, .11))
    horn_pair(K, u, 4.78, yf, RI, RO, RW, teeth, gems, .72, 2, False, sides=(1,))
    horn_pair(K, u, 4.78, yr, RI, RO, RW, teeth, gems, .72, 2, False)
    tally(K, "horns")
    for y in (yf, yr):
        for s in (1, -1):
            with K.at(T(s * .65, y, 0)):
                socket(K, .24, .22, u, .20, 18)
    horn_pair(K, 2.45, 4.52, (yf + yr) / 2, teeth=((.40, .64, 1.50, .74),), gems=((.44, .62, .105), (.72, .60, .10)), foot_=False, sides=(1,))
    tally(K, "sockets+middle horns")
    keystone(K, u, yf, 3.74, 1)
    keystone(K, u, yr, 3.74, -1)
    body(K, u, yf + .08, yr - .08, 3.22)
    tally(K, "stones+body")
    with K.on("aim_horz_main"):
        with K.at(T(-.01, .16, 0)):
            for s in (1, -1):
                K.tube([(s * .82, -.06, 1.25), (s * 1.02, -.10, 1.27), (s * 1.17, -.12, 1.32)], [.13, .085, .075], "dark", 10, 6)
                K.ring((s * 1.03, -.10, 1.275), .092, .022, "trim", (1, 0, 0), 14, 6)
    with K.on("aim_vert_main"):
        for x in (-1.21, 1.21):
            lance(K, x)
    tally(K, "guns")

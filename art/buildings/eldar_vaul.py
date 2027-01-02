"""The Vaul portal: a square pale landing deck with a horn on a pad at each corner, a lobe on each side, and the great prime
horn on its own foot behind, joined to the deck by two rails. The horns are its own: eldar_vaul_horn.py."""
from eldar_vaul_horn import *

CX, CYD = -.20, -4.12                                              # middle of the deck
HX, HY = 4.34, 5.19


def rim(K, q, z, m="pale", r=.16, deep=.0, fill="pale", w=.34, seg=3):
    """Pad: dark foot, pale rounded wall, a groove, a slightly sunk field. z = its top."""
    K.plate(q, [(.04, .06, "dark"), (0, .10, "dark"), (0, z * .40, "dark"), (-.02, z * .44, m), (-.02, z * .72, m), (.03, z - .05, m), (.09, z, m), (w * .72, z, m), (w * .72 + .02, z - .05, "dark"), (w, z - .05, "dark"), (w + .02, z - .015 - deep, fill), (w + .06, z - .003 - deep, fill)], r, seg)


def pslot(K, x, y, w, d, z, h=.035):
    pill(K, x, y, w, d, z, h, "pale", d * .45, h * .5, 3)
    pill(K, x, y, w * .76, d * .3, z + h * .8, h * .7, "dark", d * .12, h * .3, 2)


def deck(K):
    z = .54
    with K.at(T(CX, CYD, 0)):
        rim(K, rect(2 * HX, 2 * HY), z, r=.25, deep=.07, fill="pale", w=.60, seg=4)
        K.plate(rect(2 * HX - 1.24, 2 * HY - 1.24), [(0, z - .09, "pale"), (0, z - .02, "pale"), (.03, z, "pale"), (.05, z, "pale"), (.12, z - .045, "pale"), (.15, z - .055, "pale")], .10, 2)
        for i in range(3):                                         # six great plates, hairline seams between
            for j in (-1, 1):
                x, y = (i - 1) * 2.24, j * 1.985
                K.plate(rect(2.222, 3.90, x, y), [(0, z - .09, "pale"), (0, z - .020, "pale"), (.012, z - .012, "pale")], .03, 1)
                if i != 1:
                    pslot(K, x, y + j * 1.25, 1.1, .20, z - .014)
        K.box((0, 0, z - .045), (2 * HX - 1.56, .085, .075), "dark", 0)    # the dark centre line; it crosses the bar in the hexagon
        hexa = ngon(6, 1.42, 0, 1.10, .92)                         # raised hexagon ring, four pale fields and the dark cross in it
        K.plate(hexa, [(-.05, z - .04, "dark"), (-.05, z + .010, "dark"), (0, z + .02, "pale"), (.03, z + .060, "pale"), (.25, z + .060, "pale"), (.28, z + .012, "dark"), (.33, z + .012, "dark")], .06, 2)
        for sx in (1, -1):
            for sy in (1, -1):
                with K.at(scale(sx, sy, 1)):
                    K.plate([(.06, .06), (.93, .06), (.52, .70), (.06, .70)], [(0, z, "pale"), (0, z + .030, "pale"), (.03, z + .045, "pale")], .05, 2)
        for s in (1, -1):                                          # script and slits in the outer band
            for x in (-2.55, 2.55):
                pslot(K, x, s * (HY - .30), 1.35, .24, z)
            if s < 0:                                              # behind, the rails come in
                with K.at(T(0, s * (HY - .30), 0)):
                    glyphs(K, 1.5, .18, z, .04, 7)
            for y in (-3.0, 3.0):
                with K.at(T(s * (HX - .30), y, 0), rz(90)):
                    pslot(K, 0, 0, 1.45, .24, z)
            for y in (-1.55, 1.55):
                with K.at(T(s * (HX - .30), y, 0), rz(90)):
                    glyphs(K, .95, .17, z, .04, 5)
            for x in (-3.55, 3.55):                                # corner studs
                with K.at(T(x + (x > 0) * .30 - (x < 0) * .30, s * (HY - .49), z)):
                    K.revolve([(.13, -.03), (.13, .03, "trim"), (.10, .05, "trim"), (.085, .03, "dark"), (.03, .045, "dark")], "trim", 12)
    for s in (1, -1):                                              # lobes left and right
        with K.at(T(CX, -4.0, 0), rz(-90 * s)):                    # +y = outwards
            rim(K, [(-1.52, HY - 1.25), (-.62, 6.52), (.62, 6.52), (1.52, HY - 1.25)][::-1], .44, w=.24)
            with K.at(T(0, 5.38, .43), scale(.44, .60, 1)):         # dark dished disc, no light in it, as on the old one
                K.revolve([(1.0, -.04), (1.0, .05, "dark"), (.92, .085, "dark"), (.84, .085, "dark"), (.78, .03, "steel"), (.62, .03, "steel"), (.58, .07, "dark"), (.42, .12, "dark"), (.20, .145, "dark"), (.03, .15, "dark")], "dark", 24)
            for t in (1, -1):
                with K.at(T(t * .92, 4.66, 0), rz(-t * 66)):
                    for i in range(4):
                        bead(K, (i - 1.5) * .12, 0, .075, .17, .42, .035, "trim" if i in (0, 3) else "dark")


def corners(K):
    for sx in (1, -1):
        with K.at(T(CX, 0, 0), scale(sx, 1, 1)):                   # built on the right, mirrored to the left
            for up, y0, y1, link in ((1, .71, 2.81, [(3.35, .55), (5.10, .75), (5.05, 2.62), (3.55, 2.36), (3.05, 1.60)]),
                                     (-1, -11.17, -9.02, [(3.35, -8.90), (3.05, -9.95), (3.55, -10.68), (4.30, -11.02), (5.10, -11.0), (5.10, -9.05)])):
                rim(K, link, .42, r=.10, w=.22, seg=2)
                rim(K, rect(2.06, y1 - y0, 6.06, (y0 + y1) / 2), .50, r=.14, w=.22, deep=.0)
                with K.at(T(4.22, (y0 + y1) / 2 - up * .12, 0), rz(up * -8)):
                    for i in range(3):
                        bead(K, 0, (i - 1) * .22, .62, .09, .41, .035, "trim" if i == 1 else "dark", .03)
                a = degrees(atan2(1.65 if up > 0 else -1.75, 2.0))
                with K.at(T(6.02, (y0 + y1) / 2 - .02, .47), rz(a), T(-.18, 0, 0), scale(.655)):
                    vaul_horn(K, 14, 14)


def prime(K):
    x = .13
    with K.at(T(x, 0, 0)):
        rim(K, [(-2.0, 10.74), (2.0, 10.74), (2.0, 11.46), (.98, 12.72), (-.98, 12.72), (-2.0, 11.46)], .34, r=.12, w=.24)
        rim(K, [(-.98, 11.9), (.98, 11.9), (.98, 15.62), (.56, 16.07), (-.56, 16.07), (-.98, 15.62)], .40, r=.14, w=.22)
        for s in (1, -1):
            with K.at(T(s * 1.42, 11.32, 0), rz(s * -48)):
                for i in range(3):
                    bead(K, 0, (i - 1) * .15, .42, .07, .335, .035, "trim" if i == 1 else "dark", .02)
        with K.at(T(0, 13.86, .36), rz(90)):
            vaul_horn(K, 22, 22)
        K.box((0, 11.05, .42), (1.35, .80, .34), "dark", .07)       # black coupling at the prime's end, the pale one at the deck
        for i in range(4):
            K.box((0, 10.78 + .18 * i, .575), (1.0, .09, .06), "dark", .015)
        for s in (1, -1):
            K.box((s * .56, 11.05, .55), (.10, .70, .12), "trim", .02)
        K.plate(rect(1.75, .62, -.02, .86), [(0, .10, "pale"), (0, .50, "pale"), (.05, .60, "pale"), (.12, .60, "pale"), (.135, .57, "dark"), (.16, .57, "dark"), (.175, .60, "pale")], .08, 3)
        for i in range(5):
            bead(K, -.42 + .20 * i, .86, .12, .16, .595, .035, "trim" if i == 2 else "dark")
        for s in (1, -1):                                          # rails: tubes with sleeves, on low saddles
            K.cyl((s * .36, 1.05, .36), (s * .36, 10.8, .36), .095, "pale", n=12)
            for y in (1.28, 3.7, 6.1, 8.5, 10.55):
                K.cyl((s * .36, y - .13, .36), (s * .36, y + .13, .36), .135, "dark", n=12, bevel=.02)
                K.ring((s * .36, y, .36), .135, .022, "trim", (0, 1, 0), 12, 6)
        for y in (3.7, 6.1, 8.5):
            K.box((0, y, .20), (1.15, .30, .24), "dark", .05)
            K.box((0, y, .335), (.34, .20, .06), "pale", .02)
            gem(K, (0, y, .365), (0, 0, 1), .055, (0, 1, 0), 1.2, 10, low=True)


def vaul(K):
    deck(K)
    tally(K, "deck")
    corners(K)
    tally(K, "corners")
    prime(K)
    tally(K, "prime")

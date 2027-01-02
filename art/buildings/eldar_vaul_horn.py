"""The horn of the Vaul portal only: a flat black slab that keeps its thickness, cream inlays on both flanks with red gems, round black
housings at the foot, round bites near the top and a squared bone head that overhangs like a hammer. Not eldar_support.horn.
Drawn in metres of the great horn: u = 12.06 (inner foot) .. 15.68 (outer foot), v = .39 (foot) .. 9.34 (top), w = sideways."""
from eldar_more import *

U0, V0 = 13.87, .39
INNER = [(12.06, .39), (12.10, 1.70), (12.16, 2.80), (12.12, 4.20), (11.84, 5.90), (11.44, 7.25), (10.95, 8.20), (10.55, 8.66)]
EDGE = [(12.60, .39), (12.62, 1.86), (12.54, 3.84), (12.28, 5.50), (11.87, 6.74), (11.27, 7.66), (10.92, 8.16), (10.76, 8.60)]   # where the thick slab begins
BACK = [(13.58, 6.74), (13.80, 6.32), (14.38, 5.22), (14.96, 3.85), (15.38, 2.10), (15.68, .39)]


def curve(P, n):
    return [tuple(spline(P, i / n)) for i in range(n + 1)]


def bite(a, b, depth, n):
    """Round bite between two corners of the outline, walked downwards along the back."""
    a, b = Vector(a), Vector(b)
    c = (b - a).length
    e = (b - a) / c
    q = Vector((e.y, -e.x))
    R = (c * c / 4 + depth * depth) / (2 * depth)
    C, th = (a + b) / 2 + q * (depth - R), math.acos((R - depth) / R)
    return [tuple(C + (q * cos(f) + e * sin(f)) * R) for f in (th * (2 * i / n - 1) for i in range(n + 1))]


def loc(P):
    """To the horn's own frame, counter-clockwise (all outlines here are written clockwise)."""
    return [(u - U0, v - V0) for u, v in P][::-1]


def slab(K, P, steps, mat):
    """Flat body over any smooth outline: steps = (inset, w)."""
    P = loc(P)
    K.loft([[(p.x, p.y, w) for p in inset(P, d)] for d, w in steps], mat)


def both(e, w):
    """Rounded edge on both sides: e = its width, w = half thickness."""
    return [(e, -w), (e * .28, -w + e * .28), (0, -w + e), (0, w - e), (e * .28, w - e * .28), (e, w)]


def vaul_horn(K, ribs=20, n=20):
    """x = away from the deck, y = sideways, z = up from the pad; 8.95 tall. ribs = small ribs up the inner face, n = steps round."""
    with K.at(rx(90)):                                             # local x = u, y = v, z = w
        top = [(10.80, 9.16), (11.44, 9.20)]
        outer = bite((11.55, 9.10), (12.62, 8.36), .72, 14) + bite((12.90, 8.14), (13.14, 7.52), .36, 9) + bite((13.30, 7.42), (13.54, 6.84), .32, 9) + curve(BACK, 14)
        slab(K, curve(EDGE, 18) + top + outer, both(.09, .33), "dark")
        slab(K, curve(INNER, 20) + [(u + .22, v) for u, v in curve(EDGE, 20)[::-1]], both(.05, .235), "dark")
        slab(K, [(12.02, .39), (12.05, 1.62), (12.16, 1.72), (12.70, 1.72), (12.70, .39)], both(.05, .30), "dark")                  # black foot of the inner face

        head = curve([(9.70, 9.16), (10.00, 9.05), (10.36, 8.80), (10.70, 8.45), (10.98, 7.98)], 8)[::-1]
        head += [(9.70, 9.26), (9.70, 9.31), (11.30, 9.31)] + curve([(11.28, 9.24), (11.13, 8.92), (11.04, 8.62), (11.04, 8.30), (11.13, 7.98)], 8)
        slab(K, head, both(.05, .365), "bone")
        rim = curve([(10.02, 8.97), (10.33, 8.745), (10.65, 8.395), (10.93, 7.93)], 8)[::-1]                                        # the black strip runs on under the head
        slab(K, rim + [(u + .16, v + .14) for u, v in rim[::-1]], both(.02, .255), "dark")
        slab(K, [(9.66, 9.21), (9.66, 9.34), (11.35, 9.34), (11.35, 9.21)], both(.03, .395), "bone")                                 # its flat top

        bx = lambda u, v, du, dv, w, m, b=.03, r=None: K.box((u - U0, v - V0, 0), (du, dv, 2 * w), m, b, r)
        bx(9.99, 9.00, .46, .34, .22, "steel", .04)                # lamp and hook under the overhang
        bx(9.755, 9.00, .06, .20, .13, "bone", .015)
        bx(10.40, 8.62, .34, .30, .20, "steel", .04)
        K.tube([(u - U0, v - V0, 0) for u, v in ((9.82, 8.88), (9.76, 8.60), (9.92, 8.38), (10.20, 8.38), (10.42, 8.56))], .045, "steel", 6, 10)

        bx(12.16, 3.56, .42, 1.16, .28, "steel", .05)              # housing with its window, a smaller one below
        bx(11.945, 3.58, .07, .84, .19, "steel", .025)
        bx(11.915, 3.58, .05, .56, .09, "dark", .0)
        bx(12.20, 2.80, .30, .26, .26, "steel", .04)
        for i in range(5):
            bx(12.20, 1.90 + .15 * i, .22, .065, .245, "bone", .012)
        for i in range(ribs):                                      # small black ribs, a red light between two
            t = .445 + .515 * i / (ribs - 1)
            p, d = spline(INNER, t), spline(INNER, t + .01) - spline(INNER, t - .01)
            a = rz(degrees(atan2(d.y, d.x)) - 90)
            bx(p.x, p.y, .11, 1.9 / ribs, .21, "dark", 0, a)
            if i < ribs - 1:
                q = spline(INNER, t + .2575 / (ribs - 1))
                bx(q.x, q.y, .10, 1.25 / ribs, .045, "gem", 0, a)

        arc = [(14.03 + .90 * cos(radians(a)), 2.37 + 1.10 * sin(radians(a))) for a in (118, 136, 154, 172, 190, 204)]
        cream = curve([(12.70, 1.86), (12.66, 3.10), (12.60, 4.10), (12.33, 5.60), (11.94, 6.76), (11.38, 7.60), (11.24, 7.80)], 16)
        cream += [(11.96 + .95 * cos(radians(a)), 8.63 + .95 * sin(radians(a))) for a in (238, 252, 266, 280, 294, 304)]
        cream += curve([(12.66, 7.40), (12.98, 6.42), (13.36, 5.15), (13.62, 3.80)], 8) + arc
        for s in (1, -1):
            with K.at(scale(1, 1, s)):
                slab(K, cream, [(0, .27), (0, .345), (.02, .375), (.07, .392)], "bone")
                for u, v, r, w in ((10.62, 8.97, .165, .365), (12.10, 6.90, .19, .39), (12.92, 4.35, .19, .39)):
                    gem(K, (u - U0, v - V0, w - .01), (0, 0, 1), r, (0, 1, 0), 1.35, n // 2 + 3, low=True)
                for v, w in ((5.52, .34), (5.40, .20), (5.28, .30)):                                                                 # script on the cream
                    bead(K, 12.86 - U0, v - V0, w, .035, .385, .022, "dark", .01, .008)
                with K.at(T(14.03 - U0, 2.37 - V0, .33), scale(.80, 1.0, 1)):                                                       # great round housing
                    K.revolve([(1.05, -.06), (1.05, .035), (1.01, .065), (.95, .065), (.92, .015), (.88, .10), (.78, .175), (.60, .235), (.36, .270), (.16, .280), (.03, .282)], "dark", n + 4)
                for u, v, du, a in ((14.12, 5.02, .62, 24), (14.52, 3.90, .56, 16)):                                                # seams of the back
                    K.box((u - U0, v - V0, .33), (du, .055, .05), "dark", .012, rz(-a))
    p = spline(BACK, .86)
    gem(K, (p.x - U0 - .01, 0, p.y - V0), (1, 0, .14), .17, (0, 0, 1), 1.35, n // 2 + 3, low=True)
    with K.at(T(14.90 - U0, 0, 0)):                                # half round housing on the pad, right through the slab
        K.revolve([(1.0, -.03), (1.0, .06), (.965, .20), (.86, .36), (.68, .49), (.42, .58), (.18, .615), (.03, .62)], "dark", n + 4, .75, .80)

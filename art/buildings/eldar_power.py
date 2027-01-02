"""The two power buildings: generator(K) = three upright prongs on a tripod round a magenta crystal, power_node(K) = three great
curved arms on a square base round a violet one. Both stay under 15,000 triangles: rows use the lean parts below."""
from eldar_more import *

GR = [90, 210, 330]                                                # directions of the arms
NR = [270, 45, 135]


def veins(bright, sx=5.0, sz=.7, lo=.56, hi=.70):
    """extra= for mat(): bright streaks along the height of a crystal."""
    def f(n, l, col):
        co, mp, no, r, mx = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeMapping"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeMapRange"), n.new("ShaderNodeMix")
        mp.inputs["Scale"].default_value = (sx, sx, sz)
        no.inputs["Scale"].default_value, no.inputs["Detail"].default_value, no.inputs["Distortion"].default_value = 1.6, 5, 1.2
        r.inputs[1].default_value, r.inputs[2].default_value = lo, hi
        mx.data_type = "RGBA"
        l.new(co.outputs["Object"], mp.inputs["Vector"]); l.new(mp.outputs["Vector"], no.inputs["Vector"])
        l.new(no.outputs[0], r.inputs[0]); l.new(r.outputs[0], mx.inputs[0]); l.new(col, mx.inputs[6])
        mx.inputs[7].default_value = srgb(bright)
        return mx.outputs[2]
    return f


def crystal(K, z0, zw, z1, r, mat="crystal", n=6):
    """Cut double pyramid with flat facets: points at z0 and z1, girdle at zw."""
    a, b = zw - z0, z1 - zw
    ring = lambda q, z, o: [(q * cos(2 * pi * (k + o) / n), q * sin(2 * pi * (k + o) / n), z) for k in range(n)]
    R = [ring(.02, z0, 0), ring(r * .55, z0 + a * .46, 0), ring(r, zw - a * .07, .5), ring(r * .98, zw + b * .05, .5), ring(r * .56, zw + b * .47, 0), ring(.012, z1, 0)]
    V, F = [p for q in R for p in q], [tuple(range(n))[::-1], tuple(range(5 * n, 6 * n))]
    for i, turn in enumerate((0, 1, 0, -1, 0)):
        for k in range(n):
            j = (k + 1) % n
            A, B, C, D = i * n + k, i * n + j, (i + 1) * n + j, (i + 1) * n + k
            if turn == 0:
                F.append((A, B, C, D))
            elif turn > 0:                                         # next ring stands half a step on
                F += [(A, B, D), (B, C, D)]
            else:
                F += [(A, B, C), (A, C, D)]
    K.emit(V, F, mat, smooth=False)


def boss_low(K, r, n=16, face="dark", h=1.0):
    """Round housing for the arms: black dome in a bone line."""
    K.revolve([(r, -.2 * r), (r, .16 * r * h, "dark"), (.90 * r, .24 * r * h, "dark"), (.86 * r, .18 * r * h, "bone"), (.76 * r, .22 * r * h, "bone"), (.72 * r, .16 * r * h, face),
               (.55 * r, .33 * r * h, face), (.28 * r, .42 * r * h, face), (.03 * r, .45 * r * h, face)], "dark", n)


def block(K, c, size, mat, rot=None, b=.02):
    K.box(c, size, mat, b, rot)


def drop(K, c, nrm, r, up, mat="gem", long=1.9):
    """Small upright drop without a bezel, 50 triangles."""
    c = Vector(c)
    with K.at(aim(c, c + Vector(nrm), up), scale(r, r * long, r)):
        K.revolve([(1.25, -.4), (1.22, .12, "trim"), (.96, .20, "trim"), (.62, .58, mat), (.05, .74, mat)], "trim", 7)


def bgem(K, B, t, f, r, side, over, long=1.45, n=8):
    """Blade.gem() with a 70-triangle gem."""
    w = B.half(t, f, *over)
    c, e = B.at(t, f, side * w), .04
    up, nrm = B.at(min(t + e, 1), f, side * w) - B.at(max(t - e, 0), f, side * w), B.at(t, f, side * (w + .1)) - B.at(t, f, side * w)
    with K.at(aim(c, c + nrm, up), scale(r, r * long, r)):
        K.revolve([(1.32, -.6), (1.30, .15, "trim"), (1.0, .22, "trim"), (.64, .54, "gem"), (.06, .66, "gem")], "trim", n)


# ---- generator --------------------------------------------------------------------------------------------------------------
def prong(K):
    """x = outwards, z = up: black slab with teeth, bone frame inside it, a column of machines in the frame."""
    IN = [(.46, .98), (.86, 1.46), (1.00, 2.10), (1.02, 2.95), (.98, 3.75), (.84, 4.20), (.82, 4.72), (.81, 5.10), (.82, 5.42)]
    OU = [(.74, .84), (1.10, 1.08), (1.38, 1.92), (1.42, 2.82), (1.43, 3.70), (1.44, 4.18), (1.45, 4.70), (1.46, 5.12), (1.46, 5.54)]
    WI = [.15, .15, .145, .14, .135, .13, .125, .120, .115]
    B = Blade(K, IN, OU, WI)
    B.skin("dark", t1=.985, N=24, n=14, p=.5)
    for ta, tb, tip in ((.14, .245, (1.60, 1.86)), (.585, .69, (1.61, 4.66)), (.705, .80, (1.615, 5.05)), (.815, .90, (1.61, 5.38))):
        thorn(K, B, ta, tb, tip, wide=.88, bite=.80, N=5, n=9)
    for t in (.305, .462):                                         # the two seams
        B.skin("steel", .02, 1.0, 1.05, t, t + .012, 1, 12, .5, .012)
        B.skin("dark", .02, 1.0, 1.10, t + .012, t + .026, 1, 12, .5, .02)
    B.skin("dark", -.03, 1.0, 1.12, .955, 1.0, 2, 12, .5, .012)     # flat black cap
    for t in (.918, .934):
        B.skin("steel", -.01, 1.0, 1.07, t, t + .009, 1, 12, .5, .010)
    over = (0, 1, 1, .5)
    for s in (1, -1):
        for t, f in ((.680, .50), (.760, .48), (.840, .46)):
            bgem(K, B, t, f, .066, s, over)
    L = Blade(K, [(.30, 1.34), (.52, 1.47), (.70, 1.66), (.80, 1.95), (.82, 2.36)], [(.46, 1.02), (.92, 1.24), (1.14, 1.60), (1.15, 1.98), (1.10, 2.44)], [.17, .175, .17, .165, .16])
    L.skin("bone", N=12, n=12, p=.42)                              # sweep of the frame
    for s in (1, -1):                                              # signs cut into it
        for t, w in ((.52, .15), (.60, .11), (.68, .15)):
            c = L.at(t, .52, s * .172)
            with K.at(aim(c, c + Vector((0, s, 0)), (0, 0, 1))):
                bead(K, 0, 0, w, .030, -.012, .022, "dark", .01, .008)
        L.gem(.30, .46, .042, s, (0, 1, 1, .42), 1.7, 10, low=True)
    block(K, (1.03, 0, 3.20), (.13, .30, 1.72), "bone", b=.03)
    block(K, (.965, 0, 4.09), (.29, .325, .17), "bone", b=.035)
    for z, h, x, w in ((2.55, .30, .90, .22), (2.84, .22, .885, .24), (3.08, .20, .885, .24), (3.33, .24, .90, .21), (3.62, .22, .92, .17)):
        block(K, (x, 0, z), (.17, w, h - .035), "steel", b=.022)
    block(K, (.94, 0, 3.10), (.12, .15, 1.60), "dark", b=.0)
    for z in (3.80, 3.88, 3.96):
        block(K, (.93, 0, z), (.12, .16, .035), "dark", b=.0)
    drop(K, (.812, 0, 3.33), (-1, 0, 0), .030, (0, 0, 1), long=1.3)
    drop(K, (.830, 0, 3.63), (-1, 0, 0), .026, (0, 0, 1), long=1.3)


def leg(K):
    K.tube([(.18, 0, .56), (.55, 0, .50), (.92, 0, .30), (1.50, 0, 0)], [.10, .125, .095, .006], "bone", 8, 9, flat=1.1)
    for a, b, r in (((.50, 0, .515), (.62, 0, .47), .137), ((.96, 0, .285), (1.05, 0, .235), .095)):
        K.cyl(a, b, r, "dark", r * .90, 8, .012)
    K.tube([(.20, 0, .62), (.55, 0, .60), (.92, 0, .385), (1.30, 0, .13)], [.05, .06, .045, .004], "dark", 6, 7)


def generator(K):
    for a in GR:
        with K.at(rz(a)):
            prong(K)
            leg(K)
    tally(K, "arms+legs")
    tri = lambda d, c=.0: [(2 * d * cos(radians(a)), 2 * d * sin(radians(a))) for a in GR]
    K.plate(tri(.50), [(.20, .44, "dark"), (.10, .47, "dark"), (.02, .60, "dark"), (.03, .63, "dark"), (.12, .68, "dark"), (.14, .69, "trim"), (.15, .72, "trim"), (.14, .74, "dark"), (.10, .80, "dark")], .10, 3, False)
    K.plate(tri(.485), [(.03, .78, "dark"), (-.03, .84, "dark"), (.005, .97, "dark"), (-.010, .985, "bone"), (.035, 1.12, "bone"), (.060, 1.125, "dark"), (.10, 1.24, "dark"), (.082, 1.25, "bone"),
                        (.13, 1.39, "bone"), (.16, 1.41, "bone"), (.18, 1.36, "dark"), (.20, 1.38, "dark"), (.225, 1.58, "dark"), (.25, 1.60, "trim"), (.27, 1.59, "trim"), (.29, 1.52, "dark")], .06, 3)
    for a in GR:
        with K.at(rz(a + 180)):                                    # x = out of a face of the hub
            n = Vector((1, 0, .36)).normalized()
            c = Vector((.425, 0, 1.13))
            with K.at(aim(c, c + n, (0, 0, 1)), scale(1, 1.22, 1)):
                boss_low(K, .185, 18, h=1.3)
            for s in (1, -1):
                with K.at(aim((.468, s * .34, 1.052), Vector((.468, s * .34, 1.052)) + n, (0, 0, 1))):
                    script(K, .20, .065, -.004, .02, 3)
            for y in (-.17, 0, .17):
                drop(K, (.298, y, 1.475), (1, 0, .12), .040, (0, 0, 1))
    tally(K, "hub")
    K.revolve([(.095, -.21), (.10, -.19, "dark"), (.10, .10, "dark"), (.125, .12, "trim"), (.125, .16, "trim"), (.10, .18, "dark"), (.10, .46, "dark")], "dark", 8)
    K.revolve([(.15, 1.50), (.15, 1.62, "dark"), (.115, 1.66, "dark"), (.105, 1.90, "dark"), (.13, 1.92, "trim"), (.13, 1.97, "trim"), (.145, 2.0, "dark"), (.15, 2.20, "dark"), (.10, 2.27, "dark"), (.05, 2.24, "dark")], "dark", 12)
    for k in range(4):
        with K.at(rz(45 + 90 * k)):
            drop(K, (.140, 0, 2.10), (1, 0, 0), .048, (0, 0, 1), long=1.6)
        with K.at(rz(90 * k)):                                     # claws that hold the light under the crystal
            K.tube([(.10, 0, 2.16), (.17, 0, 2.38), (.25, 0, 2.62), (.285, 0, 2.86)], [.040, .032, .034, .006], "dark", 6, 7)
            K.cyl((.236, 0, 2.60), (.262, 0, 2.70), .042, "trim", n=8, bevel=.008)
    tally(K, "post")
    K.mover("crystal", (0, 0, 3.19), turns=1, seconds=24)
    with K.on("crystal"):
        crystal(K, 2.34, 3.17, 4.32, .345)


# ---- power node --------------------------------------------------------------------------------------------------------------
def great_arm(K):
    """x = outwards from the middle, z = up."""
    IN = [(1.95, -.08), (1.05, .86), (1.55, 1.75), (2.42, 3.0), (2.50, 4.4), (2.36, 5.75), (1.90, 6.95), (1.16, 7.98), (.28, 8.75)]
    OU = [(2.80, -.08), (3.14, 1.00), (3.98, 1.95), (3.84, 3.1), (3.46, 4.4), (3.12, 5.7), (2.52, 7.15), (1.66, 8.24), (.34, 8.79)]
    B = Blade(K, IN, OU, [.27, .30, .28, .25, .23, .21, .175, .135, .02])
    B.skin("dark", N=20, n=12, p=.55)
    over = (0, 1, 1, .55)
    for ta, tb, tip in ((.28, .455, (4.28, 3.92)), (.48, .61, (3.90, 5.24)), (.635, .74, (3.40, 6.48)), (.765, .855, (2.68, 7.72)), (.88, .945, (1.62, 8.58))):
        thorn(K, B, ta, tb, tip, wide=.90, bite=.74, N=5, n=8, sink=.38)
    for t in (.255, .288, .321):                                   # three bone bars on the shoulder
        B.skin("bone", .70, 1.0, 1.10, t, t + .016, 1, 8, .6, .03)
    K.plate(rect(.98, .60, 2.36, 0), [(0, -.09, "dark"), (0, .10, "dark"), (.02, .12, "dark"), (-.01, .13, "bone"), (-.01, .25, "bone"), (.04, .28, "bone")], .08, 1)       # shoe
    f1 = lambda t: .30 + .18 * max(0, t - .70)
    B.skin("bone", -.03, f1, 1.16, .645, .955, 9, 8, .5)            # bone edge of the upper arch, ribs inside it
    for i in range(10):
        t = .67 + .027 * i
        c, e = B.at(t, -.035, 0), B.at(t + .02, 0, 0) - B.at(t - .02, 0, 0)
        K.box(c, (.10, B.frame(t)[2] * 1.5, .085), "steel", 0, ry(-degrees(atan2(e.z, e.x)) + 90))
    B.skin("bone", -.02, .20, 1.13, .37, .635, 6, 8, .45)           # upright strip
    block(K, (2.36, 0, 5.72), (.46, .50, .20), "bone", ry(-8), .05)
    for z, h, x, w in ((3.34, .46, 2.34, .36), (3.84, .42, 2.37, .40), (4.32, .40, 2.38, .40), (4.80, .44, 2.36, .32), (5.24, .30, 2.36, .26)):   # machines
        block(K, (x, 0, z), (.32, w, h - .06), "steel", b=.035)
    block(K, (2.44, 0, 4.35), (.24, .24, 2.6), "dark", b=.0)
    drop(K, (2.195, 0, 4.82), (-1, 0, 0), .05, (0, 0, 1), long=1.3)
    drop(K, (2.225, 0, 5.24), (-1, 0, 0), .04, (0, 0, 1), long=1.3)
    with K.at(rx(90)):                                             # bone shelf over the hose
        K.prism([(1.34, 1.42), (2.55, 1.42), (2.95, 1.75), (2.92, 2.95), (2.18, 2.98), (1.96, 2.12), (1.38, 2.02)], -.335, .335, "bone", .05)
    for c, w, l, ang in (((1.66, 0, 2.085), .44, .36, -8), ((2.055, 0, 2.56), .42, .52, -76)):                                  # dark fields on its steps
        with K.at(T(*c), ry(ang)):
            K.plate(rect(l, w), [(-.03, -.04, "bone"), (-.03, .015, "bone"), (0, .02, "bone"), (.015, -.0, "dark")], .03, 1)
            for i in range(3):
                block(K, ((i - 1) * l * .27, 0, .005), (l * .15, w * .72, .03), "steel", b=0)
    for s in (1, -1):
        with K.at(aim((3.02, s * .27, 2.14), (3.02, s, 2.14), (0, 0, 1))):
            boss_low(K, .56, 16, h=1.05)
        for t, f, r in ((.385, .76, .130), (.535, .70, .125), (.68, .70, .115), (.80, .66, .105)):
            bgem(K, B, t, f, r, s, over)
        with K.at(aim((1.86, s * .335, 1.66), (1.86, s, 1.66), (0, 0, 1))):
            for x in (-.17, 0, .17):
                block(K, (x, 0, .005), (.12, .10, .04), "trim" if x == 0 else "dark", b=0)
        drop(K, (2.44, s * .285, .56), (0, s, .1), .085, (0, 0, 1), "dark", 2.0)
    P = [(1.40, 0, 1.86), (1.08, 0, 1.78), (.86, 0, 1.44), (.55, 0, 1.30)]                                                       # hose to the drum
    K.tube(P, .085, "steel", 7, 9)
    for t in (.22, .62):
        p, q = spline(P, t), spline(P, min(t + .07, 1))
        K.cyl(p, q, .110, "dark", n=8, bevel=.012)


def power_node(K):
    CY0 = -.08
    with K.at(T(0, CY0, 0)):
        for a in NR:
            with K.at(rz(a)):
                great_arm(K)
        tally(K, "arms")
        h, c = 2.12, .42                                           # square base, the two front corners cut
        q = [(h, -h + c), (h, h), (-h, h), (-h, -h + c), (-h + c, -h), (h - c, -h)]
        K.plate(q, [(.04, -.02, "bone"), (0, .02, "bone"), (.03, .16, "bone"), (.05, .17, "dark"), (.085, .17, "dark"), (.33, .64, "dark"), (.35, .655, "trim"), (.36, .68, "trim"), (.37, .69, "bone"),
                    (.42, .80, "bone"), (.47, .83, "bone"), (.66, .83, "bone"), (.68, .80, "dark"), (.71, .78, "dark"), (.725, .80, "trim"), (.755, .80, "trim"), (.77, .765, "dark")], .10, 3)
        for k in range(4):                                         # sides: a black drop between two sunk fields
            with K.at(rz(90 * k)):
                n = Vector((0, -.88, .46)).normalized()
                p = Vector((0, -1.955, .42))
                drop(K, p, n, .105, (0, 0, 1), "dark", 1.9)
                for s in (1, -1):
                    with K.at(aim(p + Vector((s * .78, 0, 0)), p + Vector((s * .78, 0, 0)) + n, (0, 0, 1))):
                        K.plate(rect(.92, .27), [(0, -.02, "dark"), (0, .022, "dark"), (.02, .034, "dark"), (.05, .034, "dark"), (.062, .012, "dark")], .06, 1)
                if k != 2:
                    for s in (1, -1):
                        with K.at(T(s * .88, -1.54, 0)):
                            bead(K, 0, 0, .50, .06, .825, .02, "dark")
        K.revolve([(.17, -1.18), (.17, -.10, "dark")], "dark", 8)                                                                # the root in the ground
        K.revolve([(.70, .74), (.70, .82, "trim"), (.66, .85, "trim"), (.62, .85, "dark"), (.60, 1.0, "dark"), (.57, 1.02, "dark"), (.57, 1.50, "dark"), (.61, 1.53, "bone"), (.63, 1.60, "bone"),
                   (.61, 1.74, "bone"), (.54, 1.79, "bone"), (.42, 1.79, "bone"), (.40, 1.74, "dark"), (.24, 1.77, "dark"), (.21, 1.90, "dark"), (.17, 1.95, "dark"), (.17, 2.36, "dark"), (.205, 2.38, "trim"),
                   (.205, 2.46, "trim"), (.19, 2.49, "dark"), (.225, 2.80, "dark"), (.16, 2.92, "dark"), (.05, 2.86, "dark")], "dark", 14)
        for k in range(8):
            with K.at(rz(45 * k + 22.5)):
                block(K, (.315, 0, 1.78), (.13, .035, .05), "steel", b=0)
        for k in range(4):
            with K.at(rz(90 * k)):
                drop(K, (.205, 0, 2.66), (1, 0, 0), .075, (0, 0, 1), "dark", 1.7)
            with K.at(rz(45 + 90 * k)):                            # steel claws under the crystal
                K.tube([(.15, 0, 2.74), (.25, 0, 3.10), (.40, 0, 3.50), (.50, 0, 3.96)], [.060, .050, .055, .010], "steel", 6, 5)
                K.cyl((.385, 0, 3.46), (.43, 0, 3.62), .068, "trim", n=8, bevel=.01)
        tally(K, "base+post")
        K.mover("jewel", (0, CY0, 4.69), turns=1, seconds=24)
        with K.on("jewel"):
            crystal(K, 2.96, 4.66, 6.58, .585)

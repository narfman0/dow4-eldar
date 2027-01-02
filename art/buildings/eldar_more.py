"""Parts the later Eldar recipes share, on top of common_eldar.py."""
from common_eldar import *


def pool_mat(K, name="pool", base=(176, 20, 18), low=(66, 4, 9), high=(206, 52, 40), glow=.36, scale=2.4):
    """Clouded red glass of the second tier's lit domes."""
    K.mat(name, base, low, high, .24, bump=.05, scale=scale, glow=glow, dirt=.35, wear=.2)


def pool(K, c, rx, ry, h, n=30, claws=12, mat="pool"):
    """Lit dome of the second tier: bone rim, black bed, gold bezel, a large oval cabochon held by claws."""
    with K.at(T(*c)):
        K.revolve([(1.16, -.02), (1.14, .20 * h, "bone"), (1.06, .28 * h, "bone"), (1.02, .12 * h, "dark"), (.985, .12 * h, "dark"), (.965, .26 * h, "dark"),
                   (.90, .34 * h, "dark"), (.885, .27 * h, "trim"), (.865, .40 * h, "trim"), (.835, .40 * h, "trim"), (.82, .30 * h, mat),
                   (.76, .50 * h, mat), (.62, .68 * h, mat), (.42, .79 * h, mat), (.20, .85 * h, mat), (.03, .87 * h, mat)], "bone", n, rx, ry)
        for i in range(claws):
            a = 2 * pi * (i + .5) / claws
            e = Vector((rx * cos(a), ry * sin(a), 0))
            K.tube([e * .985 + Vector((0, 0, .16 * h)), e * .90 + Vector((0, 0, .46 * h)), e * .80 + Vector((0, 0, .54 * h)), e * .69 + Vector((0, 0, .63 * h))],
                   [min(rx, ry) * k for k in (.050, .046, .034, .006)], "dark", 6, 5)


def bead(K, x, y, w, d, z, h, mat, r=.02, b=.012):
    """pill() with single-chamfered corners: 38 triangles, for rows."""
    pill(K, x, y, w, d, z, h, mat, r, b, 1)


def script(K, w, d, z, h, n=7, x=0.0, y=0.0):
    """glyphs() of beads."""
    rel = [K.rng.choice((.9, .55, .7, 1.1)) for _ in range(n)]
    s, u = sum(rel) + .25 * (n - 1), -.5
    for i, a in enumerate(rel):
        bead(K, x + (u + a / s / 2) * w, y, a / s * w, d, z, h, "dark" if i % 2 else "trim", d * .2, h * .35)
        u += (a + .25) / s

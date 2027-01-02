"""What the Eldar buildings do: wraithbone that grows, spirit stones that circle while it works, webway light in place of a door.
common_eldar.py hands this Kit to every recipe; the recipes themselves are as they were."""
from stagekit import *


def lin(P, z):
    """P = [(r, z)] upwards."""
    for (a, u), (b, v) in zip(P, P[1:]):
        if z <= v:
            return a + (b - a) * max(z - u, 0) / (v - u)
    return P[-1][0]


class Kit(StageKit):
    LIT = frozenset(("gem", "pool", "crystal", "web"))
    STYLE = "grow"

    def prepare(self):
        import common_eldar as E
        self.E = E
        self.mat("web", (132, 112, 250), (62, 34, 190), (222, 214, 255), .3, bump=0, scale=1.3 * 12 / self.size.length, glow=.85, dirt=0, wear=0)
        getattr(self, self.model[4:], self.other)()

    # ---- parts -----------------------------------------------------------------------------------------------------------------------
    def stones(self, name, c, r, s, n, clip, home=None, axis=(0, 0, 1), bob=.25, seconds=16):
        """n spirit stones on a circle round c; they rise out of `home` at the beginning of `clip`, circle, and go back at its end."""
        from eldar_power import crystal
        up = aim(c, Vector(c) + Vector(axis), (0, 0, 1) if abs(axis[2]) < .9 else (0, 1, 0))
        home = Vector(home or c)
        with self.at(up):
            with self.stowed(name, home):
                pass
            back = up.inverted() @ home
            with self.on(self.spin(name, name + "_ring", (0, 0, 0), (0, 0, 1), 1, seconds)):
                for i in range(n):
                    a = 2 * pi * i / n
                    with self.at(T(r * cos(a), r * sin(a), 0), rz(degrees(a)) @ (rx(90) if abs(axis[2]) < .9 else Matrix()), scale(s)):
                        crystal(self, -.62, .02, .80, .24, "web", 6)
                        self.ring((0, 0, .0), .30, .055, "trim", (0, 0, 1), 10, 5)
                        for k in (0, 180):
                            with self.at(rz(k)):
                                self.tube([(.30, 0, -.02), (.44, 0, .22), (.34, 0, .62)], [.07, .06, .01], "bone", 6, 5)
            z = dict(size=0, at=back)
            self.show(clip, name, (0, z), (.5, dict(size=.6, at=back * .4)), (1, {}), (11.3, {}), (12, z))

    def veil(self, c, loop, zs, name="veil", home=None, t=.55):
        """Light that climbs from the floor while the door opens: loop(z) = points of its edge, seen from c."""
        with self.at(T(*c)):
            with self.stowed(name, home or Vector(c) - Vector((0, 0, .06))):
                self.loft([[(x, y, z) for x, y in loop(z)] for z in zs], "web", caps=(False, True))
            self.show("door", name, (0, dict(size=0)), (.04, dict(size=(.9, .9, 0))), (t * .25, dict(size=(.94, .94, .25))), (t, {}))

    def three(self, R, z0, z1, c, start, bulge, n=8, k=12):
        """The veil between three horns: R = their inner edge [(r, z)]."""
        def loop(z):
            r, out = lin(R, z + c[2]), []
            C = [Vector((r * cos(radians(start + 120 * i)), r * sin(radians(start + 120 * i)))) for i in range(3)]
            for i in range(3):
                a, b = C[i], C[(i + 1) % 3]
                o = (a + b).normalized()
                for j in range(n):
                    u = j / n
                    out.append(tuple(a.lerp(b, u) + o * bulge * r * sin(pi * u) + o * .03 * r * sin(9 * u + z * 2.2)))
            return out
        self.veil(c, loop, [z0 - c[2] + (z1 - z0) * i / k for i in range(k + 1)])

    def lamps(self, pts, s):
        """Drops of webway light that come with the progress."""
        self.progress(pts, (0, -.35, 1), lambda K: K.revolve([(1.3 * s, -.5 * s), (1.3 * s, .12 * s, "trim"), (1.02 * s, .22 * s, "trim"), (.96 * s, .2 * s, "web"), (.62 * s, .62 * s, "web"), (.06 * s, .8 * s, "web")], "trim", 12))

    # ---- building by building --------------------------------------------------------------------------------------------------------
    def aspect_portal(self):
        R = [(1.52, .28), (1.56, .95), (1.48, 1.75), (1.26, 2.55), (.94, 3.20), (.55, 3.62)]
        self.three(R, .30, 3.55, (0, 0, .30), -30, .34)
        self.stones("runes", (0, 0, 2.6), 2.75, .55, 6, "make", (0, 0, 3.7))
        self.stones("seek", (0, 0, 1.5), .75, .5, 3, "study", (0, 0, .25), seconds=24)
        self.lamps([(x, -3.02 + .20 * abs(x), .34) for x in (-.44, -.22, 0, .22, .44)], .085)
    aspect_portal_2 = aspect_portal

    def support_portal(self):
        self.place(rz(180))                                        # one horn stood in the way out; now it is an arch of two
        R = [(3.50, .36), (3.74, 1.35), (3.82, 2.55), (3.62, 3.75), (3.10, 4.80), (2.35, 5.40), (1.7, 5.56)]
        self.three(R, .40, 5.5, (0, .57, .40), -30, .22, 9, 14)
        self.stones("runes", (0, .57, 4.4), 4.9, .85, 6, "make", (0, .57, .25))
        self.stones("seek", (0, .57, 2.2), 1.5, .8, 3, "study", (0, .57, .25), seconds=24)
        self.lamps([(x, -4.62, .24) for x in (-.56, -.28, 0, .28, .56)], .11)
    support_portal_2 = support_portal

    def vaul_portal(self):
        P = [(3.1, 0), (3.35, 1.4), (3.05, 3.2), (2.2, 5.2), (1.1, 6.9), (.25, 8.0)]
        n = 20
        self.veil((-.2, -3.9, .48), lambda z: [((lin(P, z) * (1 + .05 * sin(3 * a + z))) * cos(a + .12 * z), (lin(P, z) * (1 + .05 * sin(3 * a + z))) * sin(a + .12 * z)) for a in (2 * pi * i / n for i in range(n))], [8.0 * i / 13 for i in range(14)])
        self.stones("runes", (-.2, -4.1, 5.2), 4.6, 1.2, 6, "make", (-.2, -4.1, .25))
        self.stones("seek", (-.2, -4.1, 2.6), 1.7, 1.1, 3, "study", (-.2, -4.1, .25), seconds=24)
        self.lamps([(-.2 + x, -9.0, .52) for x in (-1.6, -.8, 0, .8, 1.6)], .2)

    def hq(self):
        self.place(T(0, -2.4, 0) @ rz(90))                         # its front looked sideways to the way out; the passage now ends where the units are first seen
        y = -3.50
        n = 18
        with self.at(T(0, y, 0), rx(90)):                          # x across, y up, z out to the front
            with self.stowed("veil", (0, y + .3, -.1)):
                arch = [(.66 * spow(cos(a), .8), 1.0 + 1.06 * spow(sin(a), .9)) for a in (2 * pi * i / n for i in range(n))]
                self.loft([[(x * .97, h, -.05) for x, h in arch], [(x, h, 0) for x, h in arch], [(x * .72, 1 + (h - 1) * .72, .09) for x, h in arch], [(x * .2, 1 + (h - 1) * .2, .13) for x, h in arch]], "web")
            self.show("door", "veil", (0, dict(size=0)), (.04, dict(size=(.15, 0, 1))), (.12, dict(size=(.12, 1, 1))), (.5, {}))
        self.stones("runes", (0, -4.45, 3.35), 1.25, .55, 6, "make", (0, -3.5, 3.2), axis=(0, -1, 0))
        self.stones("seek", (0, -4.35, 3.35), .75, .5, 3, "study", (0, -3.5, 3.2), axis=(0, -1, 0), seconds=24)
        self.lamps([(x, -3.98 + abs(x) * .42, .02) for x in (-1.5, -1.2, -.9, .9, 1.2)], .09)

    def eye(self, c, r, s):
        """The webway opens under the arch: a disc of light in the plane of the arch."""
        for clip, name in (("make", "eye"), ("study", "eye2")):
            with self.at(T(*c), ry(90)):
                with self.stowed(name, Vector(c) - Vector((0, 0, c[2] - .2))):
                    self.revolve([(.03, -.16), (.5, -.13, "web"), (.9, -.05, "web"), (1.0, 0, "web"), (.9, .05, "web"), (.5, .13, "web"), (.03, .16, "web")], "web", 26, r, r * .8)
                k = 1 if clip == "make" else .55
                self.show(clip, name, (0, dict(size=0)), (.8, dict(size=(.1, k, 1), turn=0)), (1.8, dict(size=k)), (11, dict(size=k)), (12, dict(size=0)))

    def webway_gate(self):
        self.eye((-.135, -.72, 2.72), 1.75, 1)
        self.stones("seek", (-.135, -.3, .95), .0001, .01, 1, "study", (-.135, -.3, .2)) if False else None
    webway_portal = webway_gate

    def soul_shrine(self):
        self.stones("seek", (-.115, 0, 3.6), 1.75, .6, 5, "study", (-.115, 0, 3.6))

    def other(self):
        c, r = (self.lo + self.hi) / 2, max(self.size.x, self.size.y) / 2
        if self.size.length < 5:
            self.stones("seek", (c.x, c.y, self.hi.z + .1), r * .8, .26, 3, "study", (c.x, c.y, (self.lo.z * .4 + self.hi.z * .6)))
        else:
            self.stones("seek", (c.x, c.y, self.lo.z + self.size.z * .62), r * .95, .07 * self.size.length, 3, "study", (c.x, c.y, self.lo.z + self.size.z * .15))

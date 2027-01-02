"""Power generator: three prongs on a tripod round a turning magenta crystal; see eldar_power.py."""
from eldar_power import *
K = Kit("eldar", "bld_generator")
mats(K, 2.0)
K.mat("steel", (92, 88, 90), (62, 59, 63), (142, 138, 138), .42, .35, bump=.25, scale=2.4)
K.mat("crystal", (166, 16, 132), (104, 6, 90), (238, 120, 220), .14, bump=.05, scale=2.2, glow=.42, dirt=.2, wear=.3, extra=veins((222, 80, 198), 10, .6, .54, .78))
generator(K)
K.finish(tris=(2000, 15000))

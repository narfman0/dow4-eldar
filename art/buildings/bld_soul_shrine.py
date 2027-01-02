"""Soul shrine; see eldar_shrine.py."""
from eldar_shrine import *
K = Kit("eldar", "bld_soul_shrine")
mats(K, 1.4)
K.mat("crystal", (150, 18, 152), (84, 8, 96), (232, 124, 226), .14, bump=.05, scale=4, glow=.6, dirt=.2, wear=.3, extra=veins((226, 88, 220), 14, 2.4, .54, .74))
shrine(K)
K.finish(tris=(2000, 45000))

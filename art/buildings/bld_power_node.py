"""Power node: three great arms on a square base round a turning violet crystal; see eldar_power.py."""
from eldar_power import *
K = Kit("eldar", "bld_power_node")
mats(K, 1.2)
K.mat("steel", (92, 88, 90), (62, 59, 63), (142, 138, 138), .42, .35, bump=.25, scale=1.6)
K.mat("crystal", (88, 30, 156), (40, 8, 88), (206, 150, 246), .14, bump=.05, scale=1.3, glow=.45, dirt=.2, wear=.3, extra=veins((176, 100, 236), 5.5, .32, .50, .74))
power_node(K)
K.finish(tris=(2000, 15000))

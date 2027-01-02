"""Vaul portal; see eldar_vaul.py."""
from eldar_vaul import *
K = Kit("eldar", "bld_vaul_portal")
mats(K, .8)
K.mat("pale", (174, 170, 164), (140, 137, 131), (210, 207, 200), .55, bump=.3, scale=.7)
K.mat("steel", (124, 122, 126), (82, 80, 84), (174, 172, 174), .42, .35, bump=.25, scale=1.2)
vaul(K)
K.finish(tris=(2000, 45000))

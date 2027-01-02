"""Heavy grav platform: the same model as bld_platform_lance; see eldar_platform.py."""
from eldar_platform import *
K = Kit("eldar", "bld_platform_heavy")
mats(K, 2.6, "glass")
platform(K, lance=True)
K.finish(tris=(2000, 25000))

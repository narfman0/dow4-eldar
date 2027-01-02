"""Grav platform with the shuriken cannon; see eldar_platform.py."""
from eldar_platform import *
K = Kit("eldar", "bld_platform")
mats(K, 2.6)
platform(K)
K.finish(tris=(2000, 25000))

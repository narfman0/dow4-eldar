"""Aspect portal, tier 2: tier 1 with the four domes lit; see eldar_aspect.py."""
from eldar_aspect import *
K = Kit("eldar", "bld_aspect_portal_2")
mats(K, 1.3)
pool_mat(K, scale=3.6)
aspect(K, 2)
K.finish(tris=(2000, 45000))

"""Support portal, tier 2: tier 1 with the three domes lit; see eldar_support.py."""
from eldar_support import *
K = Kit("eldar", "bld_support_portal_2")
mats(K)
pool_mat(K)
support(K, 2)
K.finish(tris=(2000, 45000))

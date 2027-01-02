"""Support portal, tier 1; see eldar_support.py (the first version was portal.py)."""
from eldar_support import *
K = Kit("eldar", "bld_support_portal")
mats(K, 1.0)
support(K, 1)
K.finish(tris=(2000, 45000))

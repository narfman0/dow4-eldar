"""Listening post, tier 3: see eldar_post3.py."""
from eldar_post3 import *
K = Kit("eldar", "bld_listening_post_3")
mats(K, 1.6, "glass")
post_3(K)
K.finish(tris=(2000, 40000))

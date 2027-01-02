"""Listening post, tier 1: see eldar_post.py."""
from eldar_post import *
K = Kit("eldar", "bld_listening_post")
mats(K, 1.6, "glass")
post(K)
K.finish()

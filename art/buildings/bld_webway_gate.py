"""Webway gate; see eldar_gate.py."""
from eldar_gate import *
K = Kit("eldar", "bld_webway_gate")
mats(K, 1.4)
gate(K)
K.finish(tris=(2000, 45000))

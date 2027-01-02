"""Webway portal: the same model as bld_webway_gate; see eldar_gate.py."""
from eldar_gate import *
K = Kit("eldar", "bld_webway_portal")
mats(K, 1.4)
gate(K)
K.finish(tris=(2000, 45000))

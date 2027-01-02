"""Listening post, tier 2: tier 1's parts plus a second deck, rear horns, stele and two turning guns; see eldar_post.py."""
from eldar_post import *
K = Kit("eldar", "bld_listening_post_2")
for b in ("eldar_starcannon", "aim_vert_main", "aim_horz_main"):
    print("OLD parent", b, K.arm.data.bones[b].parent.name if K.arm.data.bones[b].parent else None)
mats(K, 1.6, "glass")
post_2(K)
K.finish()

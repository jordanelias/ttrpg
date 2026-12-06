import sys; sys.path.insert(0, "/tmp/claude-0/s/820534643000/scratchpad/g1"); sys.path.insert(0,"/home/user/ttrpg")
import b_forms as B, a_custody as A
for name, mk, ex in (("free", A.free_world, None), ("held", A.held_world, None), ("held+charge", A.held_world, B.charge)):
    print("==", name); B.detail(mk, ex)

#!/usr/bin/env python3
import json
A = json.load(open("/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/r3_members.json"))
B = {r["m"]: r for r in json.load(open("/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/r3_joint_mc.json"))}
lines = []
lines.append("| m | s_S (exact) | r_old = s_S/(2·0.6152250) | r_new = s_S/(2·0.1249981) | Phi(m) (exact) | extra in-S divisors | s^joint (MC) | R^joint = s^joint/(2Phi) (MC) |")
lines.append("|---|---|---|---|---|---|---|---|")
for r in A:
    m = r["m"]; b = B[m]
    extra = [p for p in r["B"] if p not in (3,5,17,257)]
    ex = ",".join(str(p) for p in extra) if extra else "—"
    lines.append(f"| {m} | {r['sS']:.6f} | {r['r_old']:.4f} | {r['r_new']:.4f} | {r['phi']:.6f} | {ex} | {b['sjoint']:.4f} | {b['Rjoint']:.4f} |")
open("/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/table.md","w").write("\n".join(lines))
print("rows:", len(A))
# summary stats needed for the writeup
import statistics
phis = [r["phi"] for r in A]
print("Phi min/max:", min(phis), max(phis))
rj = [B[r["m"]]["Rjoint"] for r in A]
print("Rjoint min/med/max:", min(rj), statistics.median(rj), max(rj))
rat = [B[r["m"]]["ratio"] for r in A]
print("ratio min/med/mean/max:", min(rat), statistics.median(rat), sum(rat)/len(rat), max(rat))

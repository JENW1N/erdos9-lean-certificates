#!/usr/bin/env python3
"""Mine codex rollouts for Erdos251: patch history to Erdos251.md, build evidence, dedupe replays."""
import json, glob, hashlib, re, sys
from collections import defaultdict

files = sorted(glob.glob("/Users/john/.codex/sessions/2026/07/*/rollout-*.jsonl"))

md_patches = []      # (ts, session, action, content_hash, content_len)
builds = []          # (ts, session, cmd, exit_code)
seen = set()

def walk(obj, found):
    """Recursively find dicts of interest."""
    pass

for f in files:
    sess = f.split("/")[-1][:40]
    try:
        fh = open(f, "r", errors="replace")
    except OSError:
        continue
    for line in fh:
        if "Erdos251" not in line and "lake" not in line:
            continue
        try:
            ev = json.loads(line)
        except Exception:
            continue
        ts = ev.get("timestamp", "")
        p = ev.get("payload", ev)
        typ = p.get("type", "")
        # patch events
        if typ in ("patch_apply_begin", "patch_apply_end") or "changes" in p:
            changes = p.get("changes") or {}
            for path, ch in (changes.items() if isinstance(changes, dict) else []):
                if "Erdos251.md" in path:
                    body = json.dumps(ch, sort_keys=True)
                    h = hashlib.sha256(body.encode()).hexdigest()[:16]
                    key = (h, path)
                    kind = list(ch.keys()) if isinstance(ch, dict) else "?"
                    md_patches.append((ts, sess, path, str(kind), h, len(body), key in seen))
                    seen.add(key)
        # exec events with lake build
        if typ in ("exec_command_begin", "exec_command_end") or "command" in p:
            cmd = p.get("command")
            if isinstance(cmd, list):
                cmd = " ".join(cmd)
            if cmd and ("lake" in cmd and ("build" in cmd or "env lean" in cmd)):
                ec = p.get("exit_code", p.get("exitCode", None))
                if typ == "exec_command_end" or ec is not None:
                    builds.append((ts, sess, cmd[:120], ec))
    fh.close()

print("=== Erdos251.md patch events (last 25, deduped flag at end) ===")
for row in md_patches[-25:]:
    print(row[0], row[1][:34], row[3], "hash=" + row[4], "len=%d" % row[5], "DUP" if row[6] else "")
print("total md patch records:", len(md_patches), " unique hashes:", len(set(r[4] for r in md_patches)))

print("\n=== lake build/elaboration exec-end events (last 30) ===")
for row in builds[-30:]:
    print(row[0], row[1][:34], "exit=%s" % row[3], row[2])
print("total build records:", len(builds))

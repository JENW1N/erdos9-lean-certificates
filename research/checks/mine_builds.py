#!/usr/bin/env python3
"""Mine lean/lake exec events from codex rollouts."""
import json, re, sys, os, glob

ROOT = "/Users/john/.codex/sessions/2026/07"
OUT = "/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/lean_execs.jsonl"

# regex to pull cmd strings out of the JS exec scripts
CMD_RE = re.compile(r'cmd\s*:\s*(?:"((?:[^"\\]|\\.)*)"|`([^`]*)`)')
LEANISH = re.compile(r'\b(lake\s+(env|build|exe|update)|lake\b|lean\b|#print axioms|NewAxiomAudit)')

def leanish(s):
    return ('lake' in s or re.search(r'\blean\b', s)) and ('Erdos' in s or 'erdos' in s or 'lake build' in s or 'lake env' in s)

rows = []
files = sys.argv[1:]
for path in files:
    sid = os.path.basename(path)[len('rollout-'):len('rollout-')+19]  # timestamp part
    calls = {}   # call_id -> (ts, input)
    try:
        fh = open(path)
    except OSError:
        continue
    for line in fh:
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get('type') != 'response_item':
            continue
        p = d.get('payload', {})
        pt = p.get('type')
        if pt == 'custom_tool_call' and p.get('name') == 'exec':
            inp = p.get('input', '')
            if 'lake' in inp or re.search(r"\blean\b", inp):
                calls[p.get('call_id')] = (d.get('timestamp'), inp)
        elif pt == 'custom_tool_call_output':
            cid = p.get('call_id')
            if cid in calls:
                ts, inp = calls.pop(cid)
                out = p.get('output', '')
                if isinstance(out, dict):
                    out = json.dumps(out)
                # extract cmd strings
                cmds = []
                for m in CMD_RE.finditer(inp):
                    cmds.append(m.group(1) or m.group(2))
                # keep only lake/lean-relevant
                kc = [c for c in cmds if c and ('lake' in c or re.search(r'\blean\b', c))]
                if not kc and 'lake' not in inp:
                    continue
                rows.append({
                    'ts': ts, 'session': sid, 'file': path,
                    'cmds': kc if kc else ['<script>'],
                    'input_head': inp[:600],
                    'output': out[:4000],
                })
    fh.close()

rows.sort(key=lambda r: r['ts'] or '')
with open(OUT, 'w') as f:
    for r in rows:
        f.write(json.dumps(r) + '\n')
print(f"{len(rows)} lean/lake exec events -> {OUT}")

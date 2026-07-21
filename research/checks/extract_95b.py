import json, glob, os, re
base = "/Users/john/.claude/projects/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c"
out = "/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/vault_recovered"
# Find where section 95 was APPENDED to MATH_NOTES (Bash heredoc or Edit), in main session jsonl
fp = base + ".jsonl"
best = None
with open(fp) as f:
    for line in f:
        if "## 95" not in line: continue
        try: obj = json.loads(line)
        except Exception: continue
        def walk(o, path=""):
            global best
            if isinstance(o, dict):
                if o.get("type")=="tool_use":
                    inp = json.dumps(o.get("input",{}))
                    if "## 95" in inp:
                        best = (obj.get("timestamp"), o.get("name"), o.get("input"))
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(obj)
if best:
    ts, name, inp = best
    print("FOUND tool_use:", name, ts)
    content = inp.get("content") or inp.get("new_string") or inp.get("command") or ""
    with open(out+"/MATH_NOTES_s95_append.txt","w") as g: g.write(content)
    print(len(content))
else:
    print("no tool_use append found; will need tool_result search")

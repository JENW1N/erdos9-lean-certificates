import json, sys, os, glob

base = "/Users/john/.claude/projects/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c"
outdir = "/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad/vault_recovered"
os.makedirs(outdir, exist_ok=True)

targets = ["FABLE_CENSUS_VERDICT.md","FABLE_CENSUS_CAVEAT.md","FABLE_CENSUS_R1.md","FABLE_CENSUS_R2.md","FABLE_CENSUS_R3.md"]

files = glob.glob(base+"/subagents/**/*.jsonl", recursive=True) + glob.glob(base+".jsonl") + glob.glob(base+"/*.jsonl")
found = {}
for fp in files:
    try:
        with open(fp) as f:
            for line in f:
                if "FABLE_CENSUS" not in line and "MATH_NOTES" not in line: continue
                try: obj = json.loads(line)
                except Exception: continue
                # walk for tool_use blocks
                def walk(o):
                    if isinstance(o, dict):
                        if o.get("type")=="tool_use" and o.get("name") in ("Write","Edit"):
                            inp = o.get("input",{})
                            path = inp.get("file_path","")
                            bn = os.path.basename(path)
                            if bn in targets or "MATH_NOTES" in bn:
                                ts = obj.get("timestamp","")
                                key = (bn, o.get("name"), ts, fp)
                                found[key] = inp
                        for v in o.values(): walk(v)
                    elif isinstance(o, list):
                        for v in o: walk(v)
                walk(obj)
    except Exception as e:
        pass

for (bn, op, ts, fp), inp in sorted(found.items(), key=lambda k: k[0][2]):
    print(op, bn, ts, os.path.basename(fp), len(inp.get("content", inp.get("new_string",""))))
    if op == "Write":
        safe = bn+"."+ts.replace(":","-")+".txt"
        with open(os.path.join(outdir,safe),"w") as g:
            g.write(inp["content"])
print("DONE", len(found))

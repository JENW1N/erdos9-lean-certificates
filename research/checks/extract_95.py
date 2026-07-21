import json, glob, os
base = "/Users/john/.claude/projects/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c"
files = glob.glob(base+"/subagents/**/*.jsonl", recursive=True) + [base+".jsonl"]
hits = []
for fp in files:
    try:
        with open(fp) as f:
            for line in f:
                if "## 95" in line or "\\u00a795" in line or "§95" in line:
                    hits.append((fp, line[:200]))
                    break
    except Exception: pass
for fp, preview in hits: print(os.path.basename(fp))

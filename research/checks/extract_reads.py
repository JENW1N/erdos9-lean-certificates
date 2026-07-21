#!/usr/bin/env python3
"""Extract Read tool results (file contents) from an agent transcript jsonl.
Reconstructs the files that agent read, into scratchpad/recovered/."""
import json, os, re, sys

jsonl = sys.argv[1]
outdir = sys.argv[2]
os.makedirs(outdir, exist_ok=True)

# map tool_use_id -> file_path (+offset) from assistant tool_use blocks
pending = {}
# file_path -> {offset: text}
chunks = {}

with open(jsonl) as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg = rec.get("message") or {}
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use" and block.get("name") == "Read":
                inp = block.get("input") or {}
                fp = inp.get("file_path")
                off = inp.get("offset", 1) or 1
                pending[block.get("id")] = (fp, off)
            elif block.get("type") == "tool_result":
                tid = block.get("tool_use_id")
                if tid not in pending:
                    continue
                fp, off = pending[tid]
                cont = block.get("content")
                text = ""
                if isinstance(cont, str):
                    text = cont
                elif isinstance(cont, list):
                    for c in cont:
                        if isinstance(c, dict) and c.get("type") == "text":
                            text += c.get("text", "")
                if not text or text.startswith("<tool_use_error>"):
                    continue
                chunks.setdefault(fp, {})[off] = text

lineno_re = re.compile(r"^\s*(\d+)\t(.*)$")

for fp, parts in chunks.items():
    # merge parts by line number
    lines = {}
    for off, text in parts.items():
        for raw in text.split("\n"):
            m = lineno_re.match(raw)
            if m:
                lines[int(m.group(1))] = m.group(2)
    if not lines:
        continue
    maxln = max(lines)
    out = []
    missing = []
    for i in range(1, maxln + 1):
        if i in lines:
            out.append(lines[i])
        else:
            out.append("<<<MISSING LINE %d>>>" % i)
            missing.append(i)
    base = os.path.basename(fp)
    dest = os.path.join(outdir, base)
    with open(dest, "w") as g:
        g.write("\n".join(out))
    print(f"{base}: {maxln} lines, {len(missing)} missing",
          ("ranges: " + str(missing[:10]) if missing else ""))

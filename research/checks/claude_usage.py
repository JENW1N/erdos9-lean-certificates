#!/usr/bin/env python3
import os, json, glob, time, datetime, sys

ROOT = os.path.expanduser("~/.claude/projects")
# Month window: this month (local time)
now = datetime.datetime.now()
month_start = datetime.datetime(now.year, now.month, 1)
month_start_ts = month_start.timestamp()

# rough per-M-token USD rates (API-equivalent; approximate)
RATES = {
    # model substring -> (input, output, cache_write, cache_read) per 1M tokens
    "opus":   (15.0, 75.0, 18.75, 1.50),
    "sonnet": (3.0, 15.0, 3.75, 0.30),
    "haiku":  (0.80, 4.0, 1.0, 0.08),
    "fable":  (3.0, 15.0, 3.75, 0.30),  # unknown; treat ~sonnet tier
}

def rate_for(model):
    m = (model or "").lower()
    for k, v in RATES.items():
        if k in m:
            return k, v
    return "other", (3.0, 15.0, 3.75, 0.30)

agg = {}   # model_tier -> dict of token sums
files = glob.glob(os.path.join(ROOT, "**", "*.jsonl"), recursive=True)
n_files = 0
n_lines = 0
for f in files:
    try:
        if os.path.getmtime(f) < month_start_ts:
            continue
    except OSError:
        continue
    n_files += 1
    try:
        with open(f, "r", errors="ignore") as fh:
            for line in fh:
                n_lines += 1
                line = line.strip()
                if not line or '"usage"' not in line:
                    continue
                try:
                    obj = json.loads(line)
                except Exception:
                    continue
                msg = obj.get("message") or {}
                usage = msg.get("usage") or obj.get("usage")
                if not isinstance(usage, dict):
                    continue
                model = msg.get("model") or obj.get("model") or "unknown"
                # only count assistant generations (have output tokens)
                tier, _ = rate_for(model)
                d = agg.setdefault(tier, dict(inp=0, out=0, cw=0, cr=0, msgs=0, models=set()))
                d["inp"] += usage.get("input_tokens", 0) or 0
                d["out"] += usage.get("output_tokens", 0) or 0
                d["cw"]  += usage.get("cache_creation_input_tokens", 0) or 0
                d["cr"]  += usage.get("cache_read_input_tokens", 0) or 0
                d["msgs"] += 1
                d["models"].add(model)
    except OSError:
        continue

def fmt(n):
    return f"{n:,}"

print(f"Claude Code — usage since {month_start.date()} (this month)")
print(f"session files touched this month: {n_files}   lines scanned: {fmt(n_lines)}")
print("=" * 78)
grand_cost = 0.0
grand_tok = 0
for tier in sorted(agg):
    d = agg[tier]
    _, (ri, ro, rcw, rcr) = rate_for(tier)
    cost = (d["inp"]/1e6*ri + d["out"]/1e6*ro + d["cw"]/1e6*rcw + d["cr"]/1e6*rcr)
    grand_cost += cost
    tot = d["inp"] + d["out"] + d["cw"] + d["cr"]
    grand_tok += tot
    print(f"[{tier}]  models: {', '.join(sorted(d['models']))}")
    print(f"    input={fmt(d['inp'])}  output={fmt(d['out'])}  "
          f"cache_write={fmt(d['cw'])}  cache_read={fmt(d['cr'])}")
    print(f"    total tokens={fmt(tot)}   gen-messages={fmt(d['msgs'])}")
    print(f"    ~API-equivalent cost: ${cost:,.2f}")
    print("-" * 78)
print(f"GRAND TOTAL tokens: {fmt(grand_tok)}")
print(f"GRAND TOTAL ~API-equivalent value: ${grand_cost:,.2f}")
print("(NOTE: this is the API-equivalent dollar VALUE of the tokens, not")
print(" necessarily what you paid — on a Pro/Max subscription you pay a flat fee.)")

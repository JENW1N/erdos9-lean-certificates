#!/usr/bin/env python3
import os, json, glob, datetime

BASE = os.path.expanduser("~/.codex/sessions/2026/07")
files = glob.glob(os.path.join(BASE, "**", "rollout-*.jsonl"), recursive=True)

sum_in = sum_cached = sum_out = sum_reason = sum_total = 0
n_files = 0
models = {}

for f in files:
    n_files += 1
    best = None  # cumulative total_token_usage with max total_tokens
    model_seen = None
    try:
        with open(f, "r", errors="ignore") as fh:
            for line in fh:
                if '"token_count"' not in line and '"model"' not in line:
                    continue
                try:
                    obj = json.loads(line)
                except Exception:
                    continue
                # capture model name if present anywhere shallow
                if model_seen is None:
                    m = obj.get("model")
                    if isinstance(m, str) and "gpt" in m.lower():
                        model_seen = m
                    else:
                        pl = obj.get("payload") or {}
                        m2 = pl.get("model") if isinstance(pl, dict) else None
                        if isinstance(m2, str) and "gpt" in m2.lower():
                            model_seen = m2
                pl = obj.get("payload") or {}
                if not isinstance(pl, dict) or pl.get("type") != "token_count":
                    continue
                info = pl.get("info") or {}
                tot = info.get("total_token_usage") or {}
                t = tot.get("total_tokens", 0) or 0
                if best is None or t > best.get("total_tokens", 0):
                    best = tot
    except OSError:
        continue
    if best:
        sum_in     += best.get("input_tokens", 0) or 0
        sum_cached += best.get("cached_input_tokens", 0) or 0
        sum_out    += best.get("output_tokens", 0) or 0
        sum_reason += best.get("reasoning_output_tokens", 0) or 0
        sum_total  += best.get("total_tokens", 0) or 0
    if model_seen:
        models[model_seen] = models.get(model_seen, 0) + 1

def fmt(n): return f"{n:,}"

# non-cached input = input - cached (cached billed cheaper)
noncached_in = max(0, sum_in - sum_cached)

# rough GPT-5.x-tier API rates per 1M (APPROXIMATE, uncertain):
R_IN, R_CACHED, R_OUT = 1.25, 0.125, 10.0   # output rate also covers reasoning tokens
cost = noncached_in/1e6*R_IN + sum_cached/1e6*R_CACHED + (sum_out+sum_reason)/1e6*R_OUT

print(f"Codex — usage this month ({BASE})")
print(f"session rollouts: {fmt(n_files)}")
print("=" * 70)
print(f"input_tokens (total):   {fmt(sum_in)}")
print(f"  of which cached:      {fmt(sum_cached)}")
print(f"  non-cached input:     {fmt(noncached_in)}")
print(f"output_tokens:          {fmt(sum_out)}")
print(f"reasoning_tokens:       {fmt(sum_reason)}")
print(f"TOTAL tokens:           {fmt(sum_total)}")
print("-" * 70)
if models:
    print("models seen (session count): " + ", ".join(f"{k}×{v}" for k,v in sorted(models.items(), key=lambda x:-x[1])))
print(f"~API-equivalent cost (rough GPT-5-tier rates): ${cost:,.2f}")
print("(Codex here runs on a ChatGPT 'pro' plan = FLAT subscription; the $ above")
print(" is API-equivalent VALUE, not what was paid.)")

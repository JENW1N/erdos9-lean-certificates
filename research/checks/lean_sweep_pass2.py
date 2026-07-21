#!/usr/bin/env python3
"""Pass 2 of the public-repo Lean sweep: rebuild files that failed pass 1 with
'unknown module prefix' by first compiling their local imports (transitively)
into an olean cache dir added to LEAN_PATH. Self-sequences: waits for pass 1."""
import os, re, subprocess, sys, time

SCRATCH = "/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad"
LEAN_DIR = "/Users/john/Documents/Erdos Problems Attempt/lean"
REPO = os.path.join(SCRATCH, "erdos9-lean-repo")
RESULTS1 = os.path.join(SCRATCH, "sweep_results.txt")
RESULTS2 = os.path.join(SCRATCH, "sweep_pass2_results.txt")
OLEAN_OUT = os.path.join(SCRATCH, "olean_cache")
os.makedirs(OLEAN_OUT, exist_ok=True)

TOTAL = len([f for f in os.listdir(REPO) if f.endswith(".lean")])

# --- wait for pass 1 (poll; give up after 45 min) ---
for _ in range(270):
    try:
        with open(RESULTS1) as fh:
            n = sum(1 for _ in fh)
    except FileNotFoundError:
        n = 0
    if n >= TOTAL:
        break
    time.sleep(10)
else:
    print(f"pass 1 incomplete after wait ({n}/{TOTAL}); proceeding with what exists")

with open(RESULTS1) as fh:
    lines = [l.strip() for l in fh if l.strip()]
status = {}
for l in lines:
    m = re.match(r"(.+\.lean): exit=(\d+)", l)
    if m:
        status[m.group(1)] = int(m.group(2))

local_modules = {f[:-5] for f in os.listdir(REPO) if f.endswith(".lean")}

def local_imports(fname):
    deps = []
    with open(os.path.join(REPO, fname), errors="ignore") as fh:
        for line in fh:
            line = line.strip()
            if line.startswith("import "):
                mod = line.split()[1].split(".")[0]
                if mod in local_modules:
                    deps.append(mod)
            elif line and not line.startswith("--") and not line.startswith("/-"):
                break
    return deps

def run_lean(args_file, out_olean=None):
    """Build one file inside lake env with our olean cache on LEAN_PATH."""
    inner = 'export LEAN_PATH="$LEAN_PATH:%s"; lean %s "%s"' % (
        OLEAN_OUT,
        ('-o "%s"' % out_olean) if out_olean else "",
        args_file,
    )
    r = subprocess.run(["lake", "env", "sh", "-c", inner], cwd=LEAN_DIR,
                       capture_output=True, text=True, timeout=900)
    return r.returncode, (r.stdout + r.stderr)

# candidates: pass-1 failures whose log shows unknown module prefix
retry = []
for f, code in status.items():
    if code == 0:
        continue
    log = os.path.join(SCRATCH, "sweep_" + f[:-5] + ".log")
    try:
        with open(log, errors="ignore") as fh:
            txt = fh.read()
    except FileNotFoundError:
        txt = ""
    if "unknown module prefix" in txt:
        retry.append(f)

print(f"pass1: {sum(1 for c in status.values() if c == 0)}/{len(status)} clean; "
      f"{len(retry)} unknown-module retries; "
      f"{sum(1 for f, c in status.items() if c != 0 and f not in retry)} hard failures")

# transitive dep closure of the retry set
needed = set()
frontier = set()
for f in retry:
    frontier.update(local_imports(f))
while frontier:
    mod = frontier.pop()
    if mod in needed:
        continue
    needed.add(mod)
    frontier.update(d for d in local_imports(mod + ".lean") if d not in needed)

# fixed-point build of dep modules (sources taken from the REPO copies)
built, failed_mods = set(), {}
for rnd in range(6):
    progress = False
    for mod in sorted(needed - built):
        if any(d not in built for d in local_imports(mod + ".lean")):
            continue  # wait for deps first
        code, out = run_lean(os.path.join(REPO, mod + ".lean"),
                             os.path.join(OLEAN_OUT, mod + ".olean"))
        if code == 0:
            built.add(mod)
            failed_mods.pop(mod, None)
            progress = True
        else:
            failed_mods[mod] = out[-1500:]
    if built >= needed or not progress:
        break

print(f"dep modules built: {len(built)}/{len(needed)}; failing: {sorted(failed_mods)}")

# rebuild the retry files against the cache
with open(RESULTS2, "w") as out:
    out.write(f"# dep modules: {len(built)}/{len(needed)} built; "
              f"failing deps: {sorted(failed_mods)}\n")
    for f in sorted(retry):
        code, txt = run_lean(os.path.join(REPO, f))
        out.write(f"{f}: exit={code}\n")
        if code != 0:
            with open(os.path.join(SCRATCH, "sweep2_" + f[:-5] + ".log"), "w") as lf:
                lf.write(txt)
    # carry over hard failures for the final tally
    for f, c in sorted(status.items()):
        if c != 0 and f not in retry:
            out.write(f"{f}: exit={c} (hard, pass1)\n")

print("PASS2 DONE")
with open(RESULTS2) as fh:
    body = fh.read()
print(body)
clean2 = body.count("exit=0")
print(f"pass2 clean among retries: {clean2}/{len(retry)}")

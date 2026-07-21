#!/usr/bin/env python3
"""Pass 3a: build the intra-repo dependency chain in topological levels.
Key fix vs pass 2: lake env lean REQUIRES the input file inside the package
root, so we build the WORKSPACE copies by basename (byte-identity with the
repo copies was verified with cmp before this script ran), emitting oleans
into the scratch cache so importers resolve via LEAN_PATH."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

SCRATCH = "/private/tmp/claude-501/-Users-john-arc/b3ba2db7-c59e-4af1-861e-81f8e4888f7c/scratchpad"
LEAN_DIR = "/Users/john/Documents/Erdos Problems Attempt/lean"
CACHE = os.path.join(SCRATCH, "olean_cache")
os.makedirs(CACHE, exist_ok=True)
RESULTS = os.path.join(SCRATCH, "sweep_pass3_results.txt")

LEVELS = [
    ["ObstructionCertificate", "StandaloneErdos10Core"],
    ["StandaloneExceptionCriterion", "StandaloneSyndeticCriterion"],
    ["StandaloneObstructionCriterion"],
    ["StandalonePeriodicCoverCriterion"],
    ["StandalonePeriodicCoverChecker"],
    ["StandaloneReducedCells"],
    ["StandaloneFiniteExceptionChecker"],
    ["StandaloneFiniteRepresentationChecker",
     "GeneratedFiniteExceptionN9", "GeneratedFiniteExceptionK1N905",
     "GeneratedDirectFiniteExceptionK2N906",
     "AuditReducedLevel3Pipeline", "GeneratedMixedRowSelfTest",
     "GenericObstructionCertificate"],
    ["GeneratedIntervalWitnessK3_2_2050", "GeneratedIntervalWitnessK3_2050_4098",
     "GeneratedIntervalWitnessK3_4098_6146", "GeneratedIntervalWitnessK3_6146_8192",
     "GeneratedIntervalWitnessK3_8192_10240", "GeneratedIntervalWitnessK3_10240_12288",
     "GeneratedIntervalWitnessK3_12288_14336", "GeneratedIntervalWitnessK3_14336_16384"],
    ["GeneratedIntervalWitnessK3_2_8192", "GeneratedIntervalWitnessK3_8192_16384"],
    ["GeneratedIntervalWitnessK3_2_16384"],
]

def build(mod):
    inner = ('export LEAN_PATH="$LEAN_PATH:%s"; lean -o "%s/%s.olean" "%s.lean"'
             % (CACHE, CACHE, mod, mod))
    r = subprocess.run(["lake", "env", "sh", "-c", inner], cwd=LEAN_DIR,
                       capture_output=True, text=True, timeout=1500)
    with open(os.path.join(SCRATCH, "sweep3_%s.log" % mod), "w") as fh:
        fh.write(r.stdout + r.stderr)
    return mod, r.returncode

results = {}
with open(RESULTS, "w") as out:
    for level in LEVELS:
        # skip levels whose deps failed? deps failing means importers will fail
        # anyway; still attempt so each file gets an honest recorded exit.
        with ThreadPoolExecutor(max_workers=6) as ex:
            for mod, code in ex.map(build, level):
                results[mod] = code
                out.write("%s.lean: exit=%d\n" % (mod, code))
                out.flush()
                print("%s: exit=%d" % (mod, code), flush=True)
print("PASS3A DONE: %d/%d clean" %
      (sum(1 for c in results.values() if c == 0), len(results)))

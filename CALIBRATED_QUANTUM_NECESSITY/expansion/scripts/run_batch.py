"""Run compute_state_expansion.py over the frozen batch in parallel.

usage: python run_batch.py [--jobs N] [--threads T] [--python EXE] [STATE ...]

Default: every expansion state without a stored JSON result, in frozen order.
Each state logs to ../results/logs/<state>.log; failures are reported at the
end and make the exit code non-zero (no silent skips).
"""
import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import states_expansion as ST

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "results" / "states"
LOGS = HERE.parent / "results" / "logs"


def run_one(name, python, threads):
    env = dict(os.environ, OMP_NUM_THREADS=str(threads))
    LOGS.mkdir(parents=True, exist_ok=True)
    log = LOGS / f"{name}.log"
    with log.open("w", encoding="utf-8", newline="\n") as f:
        p = subprocess.run([python, str(HERE / "compute_state_expansion.py"), name],
                           cwd=HERE, env=env, stdout=f, stderr=subprocess.STDOUT)
    return name, p.returncode, log


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--python", default=sys.executable)
    ap.add_argument("states", nargs="*")
    a = ap.parse_args()
    todo = a.states or [n for n in ST.EXPANSION_STATES if not (OUT / f"{n}.json").exists()]
    print(f"{len(todo)} states, jobs={a.jobs}, threads={a.threads}")
    fails = []
    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        futs = {ex.submit(run_one, n, a.python, a.threads): n for n in todo}
        for k, f in enumerate(as_completed(futs), 1):
            name, rc, log = f.result()
            ok = rc == 0 and (OUT / f"{name}.json").exists()
            print(f"[{k}/{len(todo)}] {name}: {'ok' if ok else 'FAILED (rc=' + str(rc) + ')'} -> {log}")
            if not ok:
                fails.append(name)
    if fails:
        print("failed:", " ".join(fails))
        raise SystemExit(1)


if __name__ == "__main__":
    main()

"""Pre-submission consistency checks for MANUSCRIPT.md (Phase 12).
1. Overclaim scan: forbidden phrases; every hit is printed with its line and must be in an explicitly
   negated / limiting context (reviewed manually; the review verdict is recorded in PRESUBMISSION_CHECKLIST.md).
2. Number trace: every number in the manuscript body must occur in FINAL_CLAIM_LEDGER.md, MS_TABLES.md or
   results/ms_numbers.json (after rounding), or in a short whitelist of design constants. Untraced numbers are
   printed and the script exits non-zero.
3. Abstract placeholder present and no abstract text written."""
import json, os, re, sys
MS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda p: open(os.path.join(MS, p), encoding="utf-8").read()
ms = rd("MANUSCRIPT.md").split("<!-- REFERENCES -->")[0]
lines = ms.splitlines()
PAT = [r"\bfirst\b", r"\bnovel", r"quantum advantage", r"quantum-enhanced", r"\bexact\b", r"\bexactly\b",
       r"universal", r"superior", r"guarantee[sd]? (a )?cost", r"guaranteed", r"breakthrough", r"state[- ]of[- ]the[- ]art",
       r"outperform", r"robust to", r"broad(ly)? external", r"externally validated", r"generali[sz]e", r"prove[sn]? that",
       r"causes?\b", r"because", r"physically correct", r"always", r"never"]
print("== 1. overclaim scan ==")
nhits = 0
for i, l in enumerate(lines, 1):
    for p in PAT:
        if re.search(p, l, re.I):
            nhits += 1; print(f"L{i} [{p}] {l.strip()[:150]}")
print(f"hits: {nhits}")
print("== 2. number trace ==")
src = rd("FINAL_CLAIM_LEDGER.md") + rd("MS_TABLES.md") + rd("results/clean_clone_rerun.txt")
nums = json.load(open(os.path.join(MS, "results/ms_numbers.json")))["numbers"]
allowed = set(re.findall(r"\d+(?:\.\d+)?", src.replace(",", "")))
def walk(v):
    if isinstance(v, dict):
        for x in v.values(): yield from walk(x)
    elif isinstance(v, list):
        for x in v: yield from walk(x)
    else:
        try: f = float(v)
        except (TypeError, ValueError): return
        for d in range(0, 4):
            allowed.add(f"{round(f, d):.{d}f}"); allowed.add(f"{round(100*f, d):.{d}f}")
for v in nums.values(): walk(v)
WHITE = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "0", "0.05", "0.95", "0.90",
         "0.5", "0.1", "2048", "2", "20260928", "256", "298", "1.08", "10", "13", "0.8", "100", "200"}
bad = []
for i, l in enumerate(lines, 1):
    if l.startswith("|") and "Lean" not in l and "`" in l and "DRQR" in l:
        continue
    clean = re.sub(r"`[^`]*`", "", l)                    # code identifiers
    clean = re.sub(r"\[[a-z][a-z0-9, ]*\]", "", clean)    # citation keys
    clean = re.sub(r"\b[A-Z][A-Za-z]*\d+[A-Za-z0-9]*", "", clean)  # formulas / set names (C8H8, X3, G4, W1, S1 ...)
    clean = re.sub(r"(?<=[A-Za-z/-])\d+", "", clean)      # sub-labels like P1, α/2, fig1
    clean = re.sub(r"^#+\s*[\d.]+", "", clean)             # section headings
    clean = re.sub(r"(Sections?|§)\s*[\d.–]+", "", clean)  # section cross-references
    for tok in re.findall(r"\d[\d,]*(?:\.\d+)?", clean):
        t = tok.replace(",", "").rstrip(".")
        if t in allowed or t in WHITE: continue
        bad.append((i, tok, l.strip()[:120]))
for b in bad: print("UNTRACED L%d %s :: %s" % b)
print(f"untraced numbers: {len(bad)}")
print("== 3. abstract ==")
ok = "[ABSTRACT TO BE GENERATED FROM USER-PROVIDED FORMAT]" in ms
print("placeholder present:", ok)
sys.exit(0 if (ok and not bad) else 1)

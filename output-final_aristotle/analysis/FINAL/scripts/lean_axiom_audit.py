"""List every theorem/lemma of RequestProject/*.lean with its fully qualified name and write a Lean file that prints
the axioms of each (FINAL_LEAN_AUDIT.md). usage (from the project root):
    python3 analysis/FINAL/scripts/lean_axiom_audit.py && lake env lean analysis/FINAL/results/AxiomAudit.lean
"""
import re, glob, os

names, mods = [], []
for f in sorted(glob.glob("RequestProject/*.lean")):
    mod = "RequestProject." + os.path.basename(f)[:-5]
    mods.append(mod)
    ns = []
    for line in open(f):
        m = re.match(r"^namespace\s+(\S+)", line)
        if m:
            ns.append(m.group(1)); continue
        m = re.match(r"^end\s+(\S+)", line)
        if m and ns and ns[-1] == m.group(1):
            ns.pop(); continue
        m = re.match(r"^(?:private\s+)?(?:theorem|lemma)\s+(\S+)", line)
        if m and not line.startswith("private"):
            names.append((mod, ".".join(ns + [m.group(1)])))
out = ["import " + m for m in mods] + [""] + [f"#print axioms {n}" for _, n in names]
open("analysis/FINAL/results/AxiomAudit.lean", "w").write("\n".join(out) + "\n")
open("analysis/FINAL/results/lean_theorem_list.csv", "w").write("module,theorem\n" + "".join(f"{a},{b}\n" for a, b in names))
print(len(names), "theorems")

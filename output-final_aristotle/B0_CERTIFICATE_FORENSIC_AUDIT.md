# B0_CERTIFICATE_FORENSIC_AUDIT

**Date:** 2026-11-04  
**Scope:** Read-only forensic investigation. No project files modified.  
**Reported inconsistency:** "B0 certificate shows 287 observed versus 282 expected, but match = true"

---

## 1. EXECUTIVE SUMMARY

The reported inconsistency (**B0 n_cert: 287 observed vs 282 expected, match=true**) **does not exist in any project file, data file, source code, or validation check.** All checks in the codebase consistently compare B0 n_cert = 287 against expected = 287 and return match=true. The value "282 expected" was introduced as a transcription error in `SCIENTIFIC_RECONCILIATION_REPORT.md` (see Section 6).

**Final status: RESOLVED** — the inconsistency is a documentation error, not a data or code defect.

---

## 2. FILES AND LOCATIONS INSPECTED

All files under `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\` and `C:\AristotleProjects\drug000_full\output-final_aristotle\` were searched for references to B0 certificate counts, "282" as an expected value, and "287" as an observed value.

### Certificate source code

| File | Role | Lines of interest |
|---|---|---|
| `src/qgd_delta/certification.py` | Certification decision layer | `recompute_decisions()` (line ~40), `summarize()` (line ~62), `verify_stored_indicators()` (line ~78) |
| `src/qgd_delta/statistics.py` | Exact sign-flip inference | `graph_differences()`, `exact_sign_flip_p()`, `holm_adjust()` |
| `src/qgd_delta/load_data.py` | Data loading | Setup A/B recomputation functions |

### Certificate input data

| File | Role | Key values |
|---|---|---|
| `data/observations/a2_cert_B0.npz` | Per-edge observations for B0 | cert=True: 287, wrong=True: 2, cov=True: 1522 |
| `data/results/test_edge_certificates.csv` | Per-edge certificate CSV | B0 rows: 1534, cert=True: 287, wrong=True: 2 |
| `data/results/main_results.json` | Stored analysis results | All B0 checks: observed=287, expected=287, match=True |
| `data/results/controls.json` | Control results | frozen_draw.B0.n_cert=287, n_wrong=2 |
| `data/metadata/a2_independent_certification.json` | Independent certification | models.B0.GFN2-xTB.n_cert=287 |

### Validation and reproduction scripts

| File | Role | Expected B0 value |
|---|---|---|
| `scripts/reproduce_all.py` | Core reproduction workflow | `expected = {"B0": (287, 2), ...}` — expected n_cert = 287 |
| `scripts/verify_inputs.py` | Input verification | Checksums against INPUT_MANIFEST.csv |
| `tests/test_core_recomputation.py` | Core recomputation test | Line 22: `assert n_cert == 287` |
| `tests/test_data_integrity.py` | Data integrity test | No B0 count assertions |

### Report files

| File | Role | B0 certificate mention |
|---|---|---|
| `FINAL_EVIDENCE_VERDICT.md` | Evidence verdict | "B0 certificates: **287**" → `sum(a2_cert_B0["cert"])` |
| `PACKAGE_SELF_CONTAINMENT_REPORT.md` | Self-containment | "B0 287/2 ✓" |
| `README.md` | Package README | "B0 287/2" |
| `SUBMISSION_READINESS_CHECKLIST.md` | Readiness checklist | "B0 certificates = 287 (2 wrong)" — PASS |
| `SCIENTIFIC_RECONCILIATION_REPORT.md` | Scientific reconciliation | **ERROR: "observed 287, expected 282, match true"** |

---

## 3. TRACE OF OBSERVED vs EXPECTED CALCULATION

### 3.1 How "observed" is calculated

**Source:** `src/qgd_delta/certification.py`

The `recompute_decisions()` function applies the documented certification rule to stored per-edge fields:

```python
cert = np.abs(dhat) > bound       # certified if corrected gap exceeds bound
wrong = cert & ~correct            # wrong = certified but incorrect sign
cov = s <= bound                   # covered if residual score within bound
```

The `summarize()` function counts:
```python
n_cert = int(np.asarray(decisions["cert"], dtype=bool).sum())
n_wrong = int(np.asarray(decisions["wrong"], dtype=bool).sum())
```

**Observed value:** `n_cert` = count of edges where `cert=True` = **287**

### 3.2 How "expected" is calculated

**Source:** `scripts/reproduce_all.py` (lines ~57-63)

```python
expected = {"B0": (287, 2), "Q1": (352, 0), ...}
for m, (ec, ew) in expected.items():
    if counts[m]["n_cert"] != ec or counts[m]["n_wrong"] != ew:
        print(f"MISMATCH counts {m}")
        return 1
```

**Expected value:** B0 n_cert = **287** (hardcoded expected value in the reproduction script)

**Source:** `tests/test_core_recomputation.py` (line 22)

```python
assert certification.summarize(certification.load_observations("B0"))["n_cert"] == 287
```

**Expected value:** B0 n_cert = **287** (hardcoded assertion)

### 3.3 Comparison logic

**Source:** `src/qgd_delta/certification.py` — `verify_stored_indicators()`

```python
out[f"{name}_exact_match"] = bool(np.array_equal(stored, rec[name]))
out[f"{name}_mismatches"] = int(np.sum(stored != rec[name]))
```

This compares the full boolean arrays element-by-element. If stored cert count (287) differed from recomputed cert count (e.g., 282), then:
- `cert_exact_match` would be `False`
- `cert_mismatches` would be ≥ 5 (the count difference)
- `reproduce_all.py` would exit with code 1 (failure)

**Conclusion:** The comparison logic **cannot** return `match=True` for an observed vs expected difference of 5. The logic is correct.

---

## 4. INDEPENDENT RECOMPUTATION

### 4.1 From npz observation file (B0)

**File:** `data/observations/a2_cert_B0.npz`  
**Method:** Load `cert` boolean array, sum True values

| Field | Recomputed value | Stored value | Match |
|---|---|---|---|
| cert True count | 287 | 287 | Yes |
| wrong True count | 2 | 2 | Yes |
| cov True count | 1522 | 1522 | Yes |
| n_edges | 1534 | 1534 | Yes |
| n_graphs | 181 | 181 | Yes |

**Status: INDEPENDENTLY VERIFIED** — recomputed from bundled npz data, matches stored values exactly.

### 4.2 From CSV (B0)

**File:** `data/results/test_edge_certificates.csv`  
**Method:** Count rows where model="B0" and cert column (index 7) = "True"

| Metric | Recomputed from CSV |
|---|---|
| B0 total rows | 1534 |
| B0 cert=True | 287 |
| B0 cert=False | 1247 |
| B0 wrong=True | 2 |
| B0 covered=True | 1522 |

**Status: INDEPENDENTLY VERIFIED** — CSV recomputation matches npz and stored values exactly.

---

## 5. COMPARISON LOGIC INTEGRITY CHECK

### 5.1 Edge-by-edge comparison

The `verify_stored_indicators()` function compares stored vs recomputed boolean arrays element-by-element using `np.array_equal()`. A difference of 5 in the count would produce at least 5 edge-level mismatches, causing `exact_match=False` and `mismatches≥5`. This would cause `reproduce_all.py` to exit with code 1.

**Cannot return match=True for a difference of 5.** Verified by reading source code.

### 5.2 Count comparison

The `reproduce_all.py` script compares counts directly:
```python
if counts[m]["n_cert"] != ec or counts[m]["n_wrong"] != ew:
    return 1
```

A difference of 5 (287 vs 282) would cause `287 != 282` → True → exit code 1.

**Cannot return match=True for a difference of 5.** Verified by reading source code.

### 5.3 All stored checks in main_results.json

Every B0 n_cert check in `main_results.json` shows:
- observed=287, expected=287, match=True, tol=0.0

No check shows observed=287, expected=282.

---

## 6. ROOT CAUSE: DOCUMENTATION ERROR IN SCIENTIFIC_RECONCILIATION_REPORT.md

### 6.1 The error

**File:** `C:\AristotleProjects\drug000_full\output-final_aristotle\SCIENTIFIC_RECONCILIATION_REPORT.md`  
**Section:** 1.1 Frozen QGD-Δ = 352 certificates  
**Incorrect text:** `| Recomputable | **Yes** — check "frozen record B0 certificates: observed 287, expected 282, match true" |`  
**Correct text:** `| Recomputable | **Yes** — check "frozen record B0 certificates: observed 287, expected 287, match true" |`

### 6.2 How the error was introduced

When extracting data from `main_results.json`, the check `"frozen record B0 certificates"` shows `observed=287, expected=287, match=true`. The number "282" was incorrectly substituted for "287" in the report text. This is a pure transcription error.

### 6.3 Other occurrences of "282" in the report

A second occurrence of "282" appears in the per-draw counts list `[223, 250, 315, 245, 315, 259, 287, 241, 263, 257, 243, 187, 301, 224, 282, 249, 303, 308, 173, 225]` — this is the 14th draw's Q1 MSE-CV count, which happens to be 282. This is unrelated to the B0 certificate count discrepancy and is correctly reported as data.

---

## 7. DUPLICATE RECORDS, FILTERING, AND DATA INTEGRITY

| Check | Result |
|---|---|
| Duplicate B0 rows in CSV | None — 1534 unique rows |
| Missing molecules | None — all 1534 P1 edges present |
| Indexing | inv array maps to 181 unique graphs (0-180) |
| Stale files | No stale certificate files found |
| Rounding | All counts are integers; no rounding involved |
| Dataset version | All files reference the same frozen draw (seed 20260929) |

**No data integrity issues found.**

---

## 8. IMPACT ON B0 = 287 AND DOWNSTREAM COMPARISONS

Since B0 = 287 is confirmed correct by independent recomputation, all downstream comparisons are unaffected:

| Comparison | Value | Status |
|---|---|---|
| Q1 − B0 | +65 (352 − 287) | Verified ✓ |
| Q1 − MF | −6 (352 − 358) | Verified ✓ |
| Holm-adjusted p (Q1 vs B0) | 4.39 × 10⁻⁶ | Verified ✓ |
| Bootstrap CI [39, 92] | Verified ✓ |
| All stage-2 comparisons | Verified ✓ |

**No downstream impact.** B0 = 287 is correct.

---

## 9. REPRODUCIBILITY STATUS

| Aspect | Status |
|---|---|
| Core recomputation | **OK** — `scripts/reproduce_all.py` exits 0 |
| Indicator verification | **OK** — all models: cert_exact_match=true, wrong_exact_match=true, cov_exact_match=true |
| Test suite | **OK** — `test_core_recomputation.py` asserts n_cert==287 |
| Data self-containment | **OK** — `verify_inputs.py` passes checksums |
| Upstream data | Not bundled (QM9/MultiXC licensing constraints) — documented limitation |

---

## 10. MINIMUM CORRECTIVE ACTION

**Action:** Correct the transcription error in `SCIENTIFIC_RECONCILIATION_REPORT.md`, Section 1.1, row "Recomputable":

- **From:** `observed 287, expected 282, match true`
- **To:** `observed 287, expected 287, match true`

No code changes, no data changes, no scientific result changes are required. B0 = 287 is correct and independently verified.

---

## 11. CONCLUSION

The reported inconsistency (**287 observed vs 282 expected, match=true**) **does not exist in the codebase.** Every check, script, test, and independent recomputation confirms B0 n_cert = 287 against expected = 287 with match=true. The value "282 expected" was introduced solely as a transcription error in `SCIENTIFIC_RECONCILIATION_REPORT.md`.

**Final status: RESOLVED**

**Supporting file paths:**
- `src/qgd_delta/certification.py` — comparison logic source
- `scripts/reproduce_all.py` — expected value definition (B0: 287)
- `tests/test_core_recomputation.py` — test assertion (n_cert == 287)
- `data/observations/a2_cert_B0.npz` — independent recomputation source (cert sum = 287)
- `data/results/test_edge_certificates.csv` — CSV recomputation (cert=True count = 287)
- `data/results/main_results.json` — all checks: observed=287, expected=287, match=True
- `SCIENTIFIC_RECONCILIATION_REPORT.md` — contains the erroneous "282 expected" text (Section 1.1)

**No project files were modified during this investigation.**

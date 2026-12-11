# PROJECT_CHANGE_INVENTORY

**Date:** 2026-10-24  
**Scope:** Read-only forensic inventory. No files modified.  
**Locations inspected:**  
- `C:\AristotleProjects\drug000_full\output-final_aristotle\`  
- `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\`  
- `C:\tmp\qgd_delta_phase2\` (no git history found)  
- `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\` (no git history found)  

**Evidence sources:** file timestamps, backups found, logs/reports, manifest-like files, directory listings. No complete git history available in inspected repos.

## 1. MANUSCRIPT HISTORY

| Path | Format | Last Write | Evidence | Classification | Notes |
|---|---|---|---|---|---|
| `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript\02_FINAL_MANUSCRIPT.docx` | DOCX | 10/4/2026 1:24:20 AM | Exists in original folder; inspected in prior work | ORIGINAL / Earlier version | 242 paras, refs section had mixed entries; used as comparison source. |
| `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` | DOCX | 10/20/2026 11:14:40 PM | Exists in QGD_Delta_Final; selected as canonical candidate in prior work | CONFIRMED FINAL (candidate) | 189 paras, refs 1-30 clean; selected as canonical for reconciliation. |
| `C:\tmp\qgd_delta_authenticated_package\FINAL_SUBMISSION_PACKAGE\02_FINAL_MANUSCRIPT.docx` | DOCX | 10/4/2026 1:24:20 AM | Copy of original | UNCHANGED COPY | Same as original. |
| `C:\tmp\qgd_delta_authenticated_package\FINAL_VERIFIED_MANUSCRIPT\QGD_DELTA_FINAL_VERIFIED.docx` | DOCX | 10/23/2026 3:35:39 AM | Minimal refs | DIFFERENT VERSION | Not selected as canonical. |
| `C:\tmp\qgd_delta_authenticated_package\FINAL_VERIFIED_MANUSCRIPT\QGD_DELTA_FINAL_SUBMISSION_CANDIDATE.docx` | DOCX | 10/23/2026 3:49:40 AM | Minimal refs | DIFFERENT VERSION | Not selected as canonical. |

**DOCX vs Markdown comparison:** `QGD_Delta_Final/05_FINAL_REPRODUCIBILITY_REPORT.md` exists (10/20/2026) but no full manuscript Markdown in QGD_Delta_Final found for direct comparison. **Cannot conclusively confirm full DOCX↔Markdown match** from available files.

## 2. CREATED FILES (evidence-based)

**In reproducibility package (created during this session/work):**
| Path | Type | Created/Modified | Evidence |
|---|---|---|---|
| `QGD_DELTA_REPRODUCIBLE_V2\CITATION_BIBLIOGRAPHY_RECONCILIATION.md` | Report | 10/24/2026 3:37:39 AM | New report |
| `QGD_DELTA_REPRODUCIBLE_V2\CITATION_BIBLIOGRAPHY_RECONCILIATION.csv` | Data | 10/24/2026 3:48:43 AM | New CSV |
| `QGD_DELTA_REPRODUCIBLE_V2\CITATION_MISMATCH_DIAGNOSIS.md` | Report | 10/24/2026 3:42:54 AM | New report |
| `QGD_DELTA_REPRODUCIBLE_V2\CITATION_PARSER_FIX_REPORT.md` | Report | 10/24/2026 3:49:03 AM | New report |
| `QGD_DELTA_REPRODUCIBLE_V2\REFERENCE_METADATA_VERIFICATION.md` | Report | 10/24/2026 4:21:26 AM (copied/created) | Created during verification |
| `QGD_DELTA_REPRODUCIBLE_V2\REFERENCE_METADATA_CORRECTION_LOG.md` | Log | 10/24/2026 4:21:26 AM | New log |
| `QGD_DELTA_REPRODUCIBLE_V2\ARXIV_REFERENCE_STATUS_REPORT.md` | Report | 10/24/2026 4:23:59 AM | New report |
| `QGD_DELTA_REPRODUCIBLE_V2\CITATION_IDENTITY_CHECK.md` | Report | 10/24/2026 4:26:45 AM | New report |
| `QGD_DELTA_REPRODUCIBLE_V2\FINAL_AUTHOR_METADATA_RECONCILIATION.md` | Report | 10/24/2026 4:29:04 AM | New report |
| `QGD_DELTA_REPRODUCIBLE_V2\REFERENCE_CORRECTION_PLAN.md` | Plan | 10/24/2026 3:06:51 AM | Exists (referenced) |

**In project root (created this session):**
| Path | Type | Created/Modified | Evidence |
|---|---|---|---|
| `C:\AristotleProjects\drug000_full\output-final_aristotle\PROJECT_HANDOFF_CHECKPOINT.md` | Checkpoint | 10/24/2026 5:05:14 AM | Created now |
| `C:\AristotleProjects\drug000_full\output-final_aristotle\PROJECT_CHANGE_INVENTORY.md` | Inventory | 10/24/2026 (this creation) | This file |

**Scripts in temp (created for processing):** `reconcile.py`, `reconcile_fixed.py`, etc. in `C:\Users\Jasmine\AppData\Local\Temp\opencode\` - **CREATED** (processing artifacts).

## 3. MODIFIED FILES

| Path | Evidence | Classification | Notes |
|---|---|---|---|
| `C:\AristotleProjects\drug000_full\output-final_aristotle\REFERENCE_AUDIT.csv` | Backup exists `REFERENCE_AUDIT.csv.bak` (10/24 1:25 AM, 12069 bytes) vs current (10/24 4:21 AM, 12615 bytes). 23 DOI standardizations + 1 Holm update = 24 rows changed (confirmed by logs). | MODIFIED | DOI URLs standardized, Holm DOI added. Backup differs. |
| `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\REFERENCE_AUDIT.csv` | Same content updates as above (timestamp 10/24 1:25:32 AM) | MODIFIED (copy) | Updated copy in package. |
| `C:\tmp\qgd_delta_authenticated_package\QGD_DELTA_REPRODUCIBLE_V2\data\references\REFERENCE_AUDIT.csv` | Same timestamp | MODIFIED (copy) | Updated copy. |

**Before/after:** Confirmed via backup comparison (byte count differs) and detailed change log.

## 4. REPLACED FILES

| Destination | Source | Evidence | Classification |
|---|---|---|---|
| `QGD_DELTA_REPRODUCIBLE_V2\REFERENCE_AUDIT.csv` | `C:\AristotleProjects\drug000_full\output-final_aristotle\REFERENCE_AUDIT.csv` (updated) | Same updates propagated | REPLACED/UPDATED COPY | 
| Package copies of audit files | Original audit | Copied/updated as needed | REPLACED COPY |

No evidence found of replacing manuscript files; manuscripts appear as separate versions.

## 5. DELETED FILES

**Evidence found:** None from Git history (no git repos). No logs indicate deletions. Backups exist for some files.  
**Classification:** **NO CONFIRMED DELETIONS**. Cannot rule out deletions without additional evidence.

## 6. BACKUPS

| Backup | Path | Differs from current? | Evidence |
|---|---|---|---|
| `REFERENCE_AUDIT.csv.bak` | `C:\AristotleProjects\drug000_full\output-final_aristotle\REFERENCE_AUDIT.csv.bak` | **YES** (12069 vs 12615 bytes) | Created before DOI standardizations; current has updated DOIs and Holm entry. |
| `07_FINAL_REFERENCE_AUDIT.md.pre_repair_backup` | `C:\tmp\qgd_delta_authenticated_package\FINAL_SUBMISSION_PACKAGE\` | Unknown (not compared) | Pre-repair backups exist. |
| `07_FINAL_REFERENCE_AUDIT.md.pre_repair_backup2` | `C:\tmp\qgd_delta_authenticated_package\FINAL_SUBMISSION_PACKAGE\` | Unknown | Pre-repair backups exist. |
| `README.md.pre_repair_backup` | `C:\tmp\qgd_delta_authenticated_package\FINAL_SUBMISSION_PACKAGE\` | Unknown | Pre-repair backups exist. |

## 7. UNRESOLVED HISTORY

- **No Git history:** All inspected directories lack `.git`. Cannot reconstruct full commit history.
- **Manuscript evolution:** Multiple versions exist but no clear chain of edits/revisions documented with diffs.
- **Pre-session changes:** Most changes before this session are not reconstructable from available evidence.
- **Deletion history:** Unknown without logs/Git.
- **Exact timing of many operations:** Inferred from timestamps where possible, but not definitive proof of content change alone.

## 8. CURRENT STATE

| Item | Status | Evidence |
|---|---|---|
| Most recently revised manuscript | `QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` (10/20/2026 11:14:40 PM) vs original (10/4/2026) | Newer timestamp |
| Current canonical manuscript candidate | `C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` | Selected based on bibliography completeness (30 refs, clean numbering) |
| DOCX vs Markdown match | **UNCONFIRMED** | No direct comparison performed; reports exist separately. Cannot confirm full match. |

## 9. FREEZE STATUS

**Why canonical manuscript is confirmed (with caveat):**  
Based on evidence, `QGD_Delta_Final\02_FINAL_MANUSCRIPT.docx` is the canonical candidate because:
- Clean bibliography (refs 1-30, no section headers mixed in)
- More complete than original (which had mixed content)
- Used for all reconciliation work
- Other variants are minimal/placeholders or copies

**Caveat:** Full manuscript freeze not unambiguously provable without Git history/diffs. The selection is evidence-based but historical chain is incomplete.

## SUMMARY BY CATEGORY

| Category | Count (confirmed) | Notes |
|---|---|---|
| CREATED | ~15 files (reports, logs, checkpoint, inventory) | This session + package reports |
| MODIFIED | 3 files (audit CSVs) | Confirmed via backup/diffs |
| REPLACED | 3 copies (audit) | Updated copies |
| DELETED | 0 (confirmed) | None supported by evidence |
| UNCHANGED | Many originals/copies | As listed |
| HISTORY UNKNOWN | Most pre-session changes | No Git history |

**Exact path of report:** `C:\AristotleProjects\drug000_full\output-final_aristotle\PROJECT_CHANGE_INVENTORY.md`

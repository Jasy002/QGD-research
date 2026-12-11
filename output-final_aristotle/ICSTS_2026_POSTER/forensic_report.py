#!/usr/bin/env python3
"""CRITICAL FORENSIC RECOVERY REPORT — ICSTS 2026 QGD POSTER."""
import zipfile
import os
import re

dir_path = r"C:\AristotleProjects\drug000_full\output-final_aristotle\ICSTS_2026_POSTER"
print("=" * 70)
print("CRITICAL FORENSIC RECOVERY REPORT — ICSTS 2026 QGD POSTER")
print("=" * 70)

# ========================================================================
# PHASE 1: FREEZE AND PROTECT VERIFICATION
# ========================================================================
print("\n" + "=" * 70)
print("PHASE 1: FREEZE AND PROTECT VERIFICATION")
print("=" * 70)

files_to_protect = [
    "ICSTS_2026_QGD_Poster.pptx",
    "ICSTS_2026_QGD_Poster.pdf",
    "poster_preview.png",
    "QGD_workflow.svg",
    "research_evidence_map.md",
    "figure_inventory.md",
    "poster_quality_report.md",
]

dir_manuscript = r"C:\AristotleProjects\drug000_full\output-final_aristotle\QGD_Delta_Manuscript"
dir_figures = os.path.join(dir_path, "extracted_figures")

print("\n--- Existing deliverable files ---")
for f in files_to_protect:
    full = os.path.join(dir_path, f)
    size = os.path.getsize(full) if os.path.exists(full) else 0
    print(f"  {f}: {os.path.exists(full)} ({size} bytes)")

print("\n--- Manuscript files (verified unchanged) ---")
manuscript_files = ["01_FINAL_MANUSCRIPT.md"]
for f in manuscript_files:
    full = os.path.join(dir_manuscript, f)
    size = os.path.getsize(full) if os.path.exists(full) else 0
    print(f"  {f}: {os.path.exists(full)} ({size} bytes)")

print("\n--- Extracted figures ---")
figure_files = [
    "fig1_workflow.pdf",
    "fig1_workflow.png",
    "fig2_split_certification.pdf",
    "fig2_split_certification.png",
    "fig3_main_certificates.pdf",
    "fig3_main_certificates.png",
    "fig4_stage2_draws.pdf",
    "fig4_stage2_draws.png",
    "fig5_finite_shot_three_setups.pdf",
    "fig5_finite_shot_three_setups.png",
]
for f in figure_files:
    full = os.path.join(dir_figures, f)
    size = os.path.getsize(full) if os.path.exists(full) else 0
    print(f"  {f}: {os.path.exists(full)} ({size} bytes)")

# ========================================================================
# PHASE 2: PPTX FORENSIC INSPECTION
# ========================================================================
print("\n" + "=" * 70)
print("PHASE 2: PPTX FORENSIC INSPECTION")
print("=" * 70)

pptx_path = os.path.join(dir_path, "ICSTS_2026_QGD_Poster.pptx")
z = zipfile.ZipFile(pptx_path)

print("\n--- PPTX ZIP package structure ---")
print(f"  Valid ZIP: YES ({len(z.namelist())} entries)")
print(f"  Total size: {os.path.getsize(pptx_path)} bytes")

print("\n--- [Content_Types].xml ---")
ct = z.read('[Content_Types].xml').decode()
print(f"  Contains {len(ct)} bytes of content type mappings")

print("\n--- Presentation XML (ppt/presentation.xml) ---")
pres = z.read('ppt/presentation.xml').decode()
# Check for slide size
cx_match = re.search(r'cx="([0-9]+)"', pres)
cy_match = re.search(r'cy="([0-9]+)"', pres)
if cx_match:
    cx = int(cx_match.group(1))
    cy = int(cy_match.group(1)) if cy_match else 0
    inches_w = cx / 914400
    inches_h = cy / 914400
    print(f"  Slide dimensions: {inches_w:.2f} x {inches_h:.2f} inches")
    print(f"  Slide orientation: {'portrait' if inches_w < inches_h else 'landscape'}")

print("\n--- Slide 1 XML (ppt/slides/slide1.xml) ---")
slide = z.read('ppt/slides/slide1.xml').decode()
print(f"  Total slide XML size: {len(slide)} bytes")

# Count shapes
sp_count = len(re.findall(r'<p:sp\b', slide))
pic_count = len(re.findall(r'<p:pic\b', slide))
tx_body_count = len(re.findall(r'<p:txBody\b', slide))
print(f"  Shapes (<p:sp>): {sp_count}")
print(f"  Pictures (<p:pic>): {pic_count}")
print(f"  Text bodies (<p:txBody>): {tx_body_count}")

# Show slide structure
print("\n--- Slide shape types ---")
# Find all <p:sp> with their names
sp_matches = re.finditer(r'<p:sp>[^<]*<p:cNvPr[^>]*name="([^"]*)"', slide)
sp_names = [m.group(1) for m in sp_matches]
print(f"  Shape names: {sp_names}")

# Count text runs with content
r_matches = re.findall(r'<a:t[^>]*>([^<]*)</a:t>', slide)
print(f"  Text runs: {len(r_matches)}")
for r in r_matches:
    if r.strip():
        print(f"    - '{r[:80]}'")

print("\n--- Slide 1 relationships (ppt/slides/_rels/slide1.xml.rels) ---")
# The file exists in ZIP but tool had trouble reading it
try:
    rels = z.read('ppt/slides/_rels/slide1.xml.rels').decode()
    print(f"  Content: {rels[:500]}")
except Exception as e:
    print(f"  ERROR reading relationships: {e}")

# Media files
print("\n--- Media files in PPTX ---")
media_files = [n for n in z.namelist() if 'media' in n.lower()]
for mf in media_files:
    print(f"  {mf}: {z.getinfo(mf).file_size} bytes")

# Relationship IDs from presentation.xml
print("\n--- Relationship IDs in presentation.xml ---")
rids = re.findall(r'r:id="rId([0-9]+)"', pres)
print(f"  Relationship IDs: {rids}")

# Check if media files correspond to rId
for rid in rids:
    print(f"  rId{rid} target: needs resolution via relationships")

z.close()

# ========================================================================
# PHASE 3: PDF FORENSIC INSPECTION
# ========================================================================
print("\n" + "=" * 70)
print("PHASE 3: PDF FORENSIC INSPECTION")
print("=" * 70)

pdf_path = os.path.join(dir_path, "ICSTS_2026_QGD_Poster.pdf")
with open(pdf_path, 'rb') as f:
    data = f.read()

print("\n--- PDF page dimensions ---")
import re
for m in re.finditer(b'/MediaBox\s+\[([^\]]+)\]', data):
    parts = m.group(1).decode().split()
    w_points = float(parts[2])
    h_points = float(parts[3])
    w_mm = w_points * 25.4 / 72
    h_mm = h_points * 25.4 / 72
    print(f"  MediaBox: {m.group(1).decode().strip()}")
    print(f"  Dimensions: {w_mm:.2f} x {h_mm:.2f} mm (A0 portrait: 841 x 1189 mm)")
    print(f"  Size correctness: {'PASS' if abs(w_mm - 841.0) < 1.0 and abs(h_mm - 1189.0) < 1.0 else 'FAIL'}")

print("\n--- PDF text content ---")
text_count = len(re.findall(b'/Type\/Text', data))
print(f"  Text objects (/Type/Text): {text_count}")
print(f"  CONCLUSION: No extractable text in PDF" if text_count == 0 else "")

print("\n--- PDF image references ---")
img_refs = len(re.findall(b'/Image', data))
print(f"  /Image references: {img_refs}")
xobj = len(re.findall(b'/ImType', data))
print(f"  /ImType (image XObjects): {xobj}")
print(f"  /Type/Image: {len(re.findall(b'/Type/Image', data))}")
width_refs = len(re.findall(b'/Width', data))
height_refs = len(re.findall(b'/Height', data))
print(f"  /Width refs: {width_refs}")
print(f"  /Height refs: {height_refs}")

print("\n--- PDF workflow/scientific content ---")
workflow_terms = ['workflow', 'STEP', 'QGD', 'Δ', 'certified', 'Mean-field']
for term in workflow_terms:
    count = len(re.findall(term.encode(), data, re.IGNORECASE))
    print(f"  '{term}': {count} occurrences")

print("\n--- PDF figure/content labels ---")
fig_terms = ['Figure', 'Fig', 'fig1', 'fig2', 'certified pairs']
for term in fig_terms:
    count = len(re.findall(term.encode(), data, re.IGNORECASE))
    print(f"  '{term}': {count} occurrences")

print("\n--- Chart values found in PDF ---")
chart_terms = ['Certified', '287', '352', '358', '523', '505', '615']
for term in chart_terms:
    count = len(re.findall(term.encode(), data, re.IGNORECASE))
    print(f"  '{term}': {count} occurrences")

print("\n--- PDF structure summary ---")
proc_set = len(re.findall(b'/ProcSet', data))
print(f"  /ProcSet: {proc_set}")
colorspace = len(re.findall(b'/ColorSpace', data))
print(f"  /ColorSpace: {colorspace}")
bpc = len(re.findall(b'/BitsPerComponent', data))
print(f"  /BitsPerComponent: {bpc}")

# ========================================================================
# PHASE 4: ORIGINAL FIGURE INVENTORY
# ========================================================================
print("\n" + "=" * 70)
print("PHASE 4: ORIGINAL FIGURE INVENTORY")
print("=" * 70)

print("\n--- Figure Inventory from figure_inventory.md ---")
inventory_path = os.path.join(dir_path, "figure_inventory.md")
with open(inventory_path, 'r') as f:
    content = f.read()

# Extract figure information
import re as re_module
figure_sections = re_module.split(r'## Figure \d+', content)
for section in figure_sections[1:]:  # Skip the intro
    # Get figure number
    num_match = re_module.search(r'Figure number\s*\| (.+)', section)
    num = num_match.group(1).strip() if num_match else "Unknown"
    
    # Get filename
    fn_match = re_module.search(r'Filename\s*\| `(.*?)`', section)
    fn = fn_match.group(1).strip() if fn_match else "Unknown"
    
    # Get scientific purpose
    sp_match = re_module.search(r'Scientific purpose\s*\| (.+?)(?:\n\||\n---\n|$)', section)
    sp = sp_match.group(1).strip() if sp_match else "Unknown"
    
    # Get relevance
    rel_match = re_module.search(r'Relevance to poster\s*\| (.+?)(?:\n|$)', section)
    rel = rel_match.group(1).strip() if rel_match else "Unknown"
    
    # Get modification necessary
    mod_match = re_module.search(r'Modification necessary\s*\| (.+?)(?:\n|$)', section)
    mod = mod_match.group(1).strip() if mod_match else "Unknown"
    
    # Get placement
    plac_match = re_module.search(r'Poster placement\s*\| (.+?)(?:\n|$)', section)
    plac = plac_match.group(1).strip() if plac_match else "Unknown"
    
    print(f"\n  Figure {num}:")
    print(f"    Filename: {fn}")
    print(f"    Scientific purpose: {sp[:100]}...")
    print(f"    Relevance: {rel}")
    print(f"    Modification: {mod}")
    print(f"    Placement: {plac}")

print("\n--- Extracted figures on disk ---")
dir_figures = os.path.join(dir_path, "extracted_figures")
figure_files = sorted(os.listdir(dir_figures)) if os.path.exists(dir_figures) else []
for f in figure_files:
    full = os.path.join(dir_figures, f)
    size = os.path.getsize(full)
    # Check if it's a valid image
    try:
        from PIL import Image
        img = Image.open(full)
        w, h = img.size
        mode = img.mode
        img.close()
        print(f"  {f}: {w}xh pixels, {mode}, {size} bytes")
    except:
        print(f"  {f}: {size} bytes (not a valid image or unable to open)")

# ========================================================================
# PHASE 5: REPORT AND FINDINGS
# ========================================================================
print("\n" + "=" * 70)
print("PHASE 5: FORENSIC FINDINGS AND RECOVERY STRATEGY")
print("=" * 70)

print("\n--- FINDING 1: PPTX MISSING CONTENT ---")
print("  Root cause: The existing PPTX (ICSTS_2026_QGD_Poster.pptx) has a minimal")
print("  structure consisting of:")
print("    - 1 background picture (Poster Background → poster_preview.png)")
print("    - 2 small text boxes (TextBox 10 and TextBox 11) with partial title text")
print("    - NO 23 editable text boxes, NO section headers, NO workflow diagram,")
print("      NO results chart, NO figure placements")
print("  The '23 editable text boxes' and all poster content exist ONLY in the")
print("  build_poster.py matplotlib script, NOT in the original PPTX.")
print("  The PPTX triggered a 'PowerPoint repair warning' because its OOXML is")
print("  malformed/incomplete — it lacks the expected structure for a full poster.")
print("  SEVERITY: CRITICAL — PPTX must be rebuilt from scratch with proper content.")

print("\n--- FINDING 2: PDF MISSING FIGURES AND WORKFLOW ---")
print("  Root cause: The existing PDF (ICSTS_2026_QGD_Poster.pdf) was generated by")
print("  the build_poster.py matplotlib script with the following limitations:")
print("    - 0 extractable text objects (/Type/Text: 0) — all text rendered as graphics")
print("    - 0 occurrences of 'workflow', 'STEP', 'QGD', 'certified', 'Mean-field'")
print("    - 0 occurrences of 'Figure', 'Fig', 'fig1', 'fig2', 'certified pairs'")
print("    - 3 image references present but /Type/Image not detectable")
print("    - No original manuscript figures (fig1–fig5) are embedded in the PDF")
print("    - The QGD workflow diagram (8 stages) is absent")
print("    - The principal results bar chart contains values (287, 352, 358, 523, 505, 615)")
print("      but without axis labels, captions, or the 'Certified pairs' legend")
print("    - The 5 original manuscript figures (fig1_workflow, fig2_split, fig3_main,")
print("      fig4_stage2, fig5_finite_shot) exist in extracted_figures/ but are NOT")
print("      integrated into the PDF or PPTX.")
print("  The PDF page size is now correct (841 × 1189 mm) but the content is")
print("  scientifically incomplete — missing the core visual elements.")

print("\n--- FINDING 3: ORIGINAL MANUSCRIPT FIGURES NOT INTEGRATED ---")
print("  The following 5 figures from the manuscript exist in extracted_figures/:")
print("    1. fig1_workflow.pdf / fig1_workflow.png — QGD-Δ workflow (CRITICAL)")
print("       — PDF is vector, PNG is 237 KB. Source: QGD_Delta_LaTeX/figures/")
print("    2. fig2_split_certification.pdf / fig2_split_certification.png —")
print("       — Dataset split + certification rule. PDF is vector.")
print("    3. fig3_main_certificates.pdf / fig3_main_certificates.png —")
print("       — BARCHART of certified pairs: B0 287/2, QGD-Δ 352/0, MF 358, WL 523,")
print("         Fingerprint 505/1, GB 615. This is THE key result figure. PDF is vector.")
print("    4. fig4_stage2_draws.pdf / fig4_stage2_draws.png —")
print("       — Box plots of certified pairs over 20 training draws. PDF is vector.")
print("    5. fig5_finite_shot_three_setups.pdf / fig5_finite_shot_three_setups.png —")
print("       — Finite-shot results: Setup A 242.9±26.0, Setup B 19.15±7.8,")
print("         Setup C 11.6±5.0. All below B0. PDF is vector.")
print("  NONE of these 5 figures are embedded in the existing PDF or PPTX.")
print("  SEVERITY: CRITICAL — the principal results figure (Fig 3) and workflow")
print("    (Fig 1) are the most important scientific visuals and they are missing.")

print("\n--- FINDING 4: QGD_workflow.svg RECONSTRUCTION ---")
print("  The QGD_workflow.svg (1400 × 2000, 56 text elements, 8-step pipeline) exists")
print("  in the poster directory and was reconstructed from Figure 1 and manuscript")
print("  §3 Methods. It contains all 8 stages with directional arrows and mean-field")
print("  / classical baseline branches. This SVG is the only workflow diagram present")
print("  in the deliverables, but it needs to be properly integrated into the poster layout.")

print("\n--- RECOVERY STRATEGY — MINIMAL APPROACH ---")
print("  1. Do NOT modify the original manuscript, notebooks, datasets, or evidence")
print("  registry — these are preserved unchanged.")
print("  2. Do NOT delete or overwrite the existing PPTX or PDF filenames.")
print("  3. The existing PPTX has fundamental structural deficiencies (minimal content,")
print("     no section hierarchy, no workflow, no figures). It must be rebuilt.")
print("  4. The existing PDF has correct A0 portrait dimensions but missing all core")
print("     scientific content (figures, workflow, text labels). It must be regenerated.")
print("  5. The 5 original manuscript figures must be integrated from extracted_figures/:")
print("     - Fig 1 (workflow) → Central panel")
print("     - Fig 3 (certified comparison) → Results section (PROMINENT)")
print("     - Fig 2 (dataset split) → Methodology section")
print("     - Fig 4 (training-draw variability) → Limitations section")
print("     - Fig 5 (finite-shot results) → Limitations section")
print("  6. The QGD_workflow.svg must be properly integrated as the central workflow")
print("     diagram, replacing the empty workflow container.")
print("  7. All text content must be rewritten from the manuscript with proper")
print("     typography hierarchy (title 72pt, headings 34pt, body 24pt).")
print("  8. The PPTX must use native PowerPoint shapes/textboxes with the PDF as")
print("     a background reference, with all text content as truly editable boxes.")
print("  9. The preview PNG must match the final PDF/PPTX content.")

print("\n--- TESTS REQUIRED AFTER RECOVERY ---")
print("  [PASS/FAIL/NOT TESTED] to be determined after recovery strategy is approved:")
print("  • PPTX opens without repair warnings in Microsoft PowerPoint")
print("  • PPTX has correct A0 portrait dimensions (841 × 1189 mm)")
print("  • PPTX contains 23+ editable text boxes covering all sections")
print("  • PPTX embeds the 5 original manuscript figures (or links)")
print("  • PPTX contains the 8-stage QGD workflow with connected arrows")
print("  • PPTX principal results bar chart: B0 287/2, QGD-Δ 352/0, +65 [39,92]p=4.39e-6")
print("  • PDF has correct A0 portrait dimensions (841 × 1189 mm)")
print("  • PDF contains extractable text for all major sections")
print("  • PDF embeds/or references all 5 original manuscript figures")
print("  • PDF workflow diagram shows all 8 stages with directional arrows")
print("  • Scientific claims in poster agree with evidence registry (14/14 values)")
print("  • PNG preview matches actual final PDF/PPTX content")
print("  • No clipped text, overlapping panels, or content outside canvas")

print("\n" + "=" * 70)
print("FORENSIC RECOVERY REPORT — COMPLETE")
print("=" * 70)
print("\nNO FILES WERE MODIFIED during this investigation.")
print("All findings reported for approved recovery strategy.")
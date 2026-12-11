#!/usr/bin/env python3
"""PPTX forensic inspection."""
import zipfile
import os
import re

dir_path = r"C:\AristotleProjects\drug000_full\output-final_aristotle\ICSTS_2026_POSTER"
pptx_path = os.path.join(dir_path, "ICSTS_2026_QGD_Poster.pptx")

print("=" * 60)
print("PHASE 2: PPTX FORENSIC INSPECTION")
print("=" * 60)

z = zipfile.ZipFile(pptx_path)

print("\n--- [Content_Types].xml content ---")
ct = z.read('[Content_Types].xml').decode()
print(ct[:2000])

print("\n--- Presentation XML ---")
pres = z.read('ppt/presentation.xml').decode()
print(pres)

print("\n--- Slide 1 XML ---")
slide = z.read('ppt/slides/slide1.xml').decode()
print(slide[:5000])

print("\n--- Slide 1 relationships ---")
try:
    rels = z.read('ppt/slides/slide1.xml.rels').decode()
    print(rels)
except:
    print("No slide relationships file found")

print("\n--- Slide master XML ---")
try:
    sm = z.read('ppt/slideMasters/slideMaster1.xml').decode()
    print(sm[:3000])
except:
    print("No slide master found")

print("\n--- All ZIP entries ---")
for name in z.namelist():
    print(f"  {name}")

# Check for broken relationships
print("\n--- Relationship target check ---")
try:
    pres_xml = z.read('ppt/presentation.xml').decode()
    # Find all rId references
    rids = re.findall(r'rId["\']?([0-9]+)["\']?', pres_xml)
    print(f"Relationship IDs in presentation.xml: {rids}")
    
    # Check slide relationships
    slide_rels = z.read('ppt/slides/slide1.xml.rels').decode()
    slide_rids = re.findall(r'Id=["\']?rId([0-9]+)["\']?', slide_rels)
    print(f"Relationship IDs in slide1.xml.rels: {slide_rids}")
    
    # Check if all referenced targets exist
    for rid in slide_rids:
        target_pattern = f'ppt/slides/_rels/slide1.xml.rels' 
        # Actually check the target paths
        pass
except Exception as e:
    print(f"Error: {e}")

z.close()
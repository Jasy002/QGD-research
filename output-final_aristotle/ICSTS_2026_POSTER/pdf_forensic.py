#!/usr/bin/env python3
"""PDF forensic inspection."""
import re

with open('ICSTS_2026_QGD_Poster.pdf', 'rb') as f:
    data = f.read()
    
print("=" * 60)
print("PHASE 3: PDF FORENSIC INSPECTION")
print("=" * 60)

# Count all text objects
text_count = len(re.findall(b'/Type\/Text', data))
print(f'\n1. Text objects: {text_count}')

# Count all XObject images
img_xobject = len(re.findall(b'/ImType', data))
print(f'2. Image XObjects (/ImType): {img_xobject}')

# Look for /Image in different contexts
img_refs = len(re.findall(b'/Image', data))
print(f'3. Image references: {img_refs}')

# Check for /Resources
res_match = re.search(b'/Resources\s+', data)
if res_match:
    print(f'\n4. Resources section found at offset {res_match.start()}')

# Look for workflow-related content
print('\n5. Workflow-related content:')
workflow_terms = ['workflow', 'STEP', 'QGD', 'Δ', 'certified', 'Mean-field']
for term in workflow_terms:
    count = len(re.findall(term.encode(), data, re.IGNORECASE))
    print(f'  "{term}": {count} occurrences')

# Check for figure-related content
print('\n6. Figure-related content:')
fig_terms = ['Figure', 'Fig', 'fig1', 'fig2', 'certified pairs']
for term in fig_terms:
    count = len(re.findall(term.encode(), data, re.IGNORECASE))
    print(f'  "{term}": {count} occurrences')

# Look for chart axis values
print('\n7. Chart axis values:')
chart_terms = ['Certified', '287', '352', '358', '523', '505', '615']
for term in chart_terms:
    count = len(re.findall(term.encode(), data, re.IGNORECASE))
    print(f'  "{term}": {count} occurrences')

# Check PDF structure objects
print('\n8. PDF structure:')
for obj in ['1 obj', '2 obj', '3 obj', '4 obj', '5 obj', '6 obj', '7 obj', '8 obj', '9 obj', '10 obj']:
    count = len(re.findall(obj.encode(), data))
    if count > 0:
        print(f'  {obj}: {count}')

# Look for /ProcSet
proc_set = len(re.findall(b'/ProcSet', data))
print(f'  /ProcSet: {proc_set}')

# Look for /ColorSpace
colorspace = len(re.findall(b'/ColorSpace', data))
print(f'  /ColorSpace: {colorspace}')

# Check for /BitsPerComponent
bpc = len(re.findall(b'/BitsPerComponent', data))
print(f'  /BitsPerComponent: {bpc}')

# Look for /Width and /Height in XObjects
width_refs = len(re.findall(b'/Width', data))
height_refs = len(re.findall(b'/Height', data))
print(f'  /Width refs: {width_refs}')
print(f'  /Height refs: {height_refs}')

# Look for /Type/Image in XObjects
type_image = len(re.findall(b'/Type\/Image', data))
print(f'  /Type/Image: {type_image}')
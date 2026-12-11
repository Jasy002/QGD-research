import docx
import re

doc = docx.Document('QGD_Delta_Manuscript/02_FINAL_MANUSCRIPT.docx')

# 1. Section headings
print('=== SECTION HEADINGS ===')
section_titles = ['1. Introduction', '2. Related work', '3. Methods', '4. Results', '5. Training-draw analysis', 
                  '6. Finite-shot analysis', '7. Robustness and secondary analyses', '8. Discussion',
                  '9. Limitations', '10. Reproducibility', '11. Conclusion', '12. Data and code availability',
                  '13. References']
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    for st in section_titles:
        if text == st or text.startswith(st + ' ') or text == st + ':':
            print(f'  Para {i}: "{text}"')

# 2. Citation numbers referenced
print()
print('=== CITATION NUMBERS REFERENCED ===')
all_cite_nums = set()
for i, p in enumerate(doc.paragraphs):
    citations = re.findall(r'\[(\d+)\]', p.text)
    for c in citations:
        all_cite_nums.add(int(c))
print(f'Unique citation numbers referenced: {sorted(all_cite_nums)}')
print(f'Count: {len(all_cite_nums)}')
print(f'Reference list has 30 entries (1-30 in the manuscript)')
missing = set(range(1,31)) - all_cite_nums
extra = all_cite_nums - set(range(1,31))
if missing:
    print(f'Missing from citations: {sorted(missing)}')
if extra:
    print(f'Extra citations: {sorted(extra)}')

# 3. Figure captions
print()
print('=== FIGURE CAPTIONS ===')
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if 'Figure' in text and ('1.' in text or '2.' in text or '3.' in text or '4.' in text or '5.' in text):
        print(f'  Para {i}: {text[:120]}')

# Also check paragraphs right before/after inline shapes
print()
print('=== PARAGRAPHS AROUND INLINE SHAPES ===')
shape_paras = []
for i, shape in enumerate(doc.inline_shapes):
    # Find the paragraph containing this shape
    # inline_shapes._element gives us the XML element
    try:
        # Get the paragraph
        p_idx = None
        for pi, paragraph in enumerate(doc.paragraphs):
            # Check if shape is in this paragraph
            if shape._element in paragraph._element:
                p_idx = pi
                break
        if p_idx is not None:
            # Get this and surrounding paragraphs
            start = max(0, p_idx - 1)
            end = min(len(doc.paragraphs), p_idx + 2)
            para_texts = [doc.paragraphs[j].text.strip()[:100] for j in range(start, end)]
            shape_paras.append((i, p_idx, para_texts))
    except:
        pass

for i, p_idx, texts in shape_paras:
    print(f'  Shape {i} at para {p_idx}:')
    for t in texts:
        if t:
            print(f'    {t}')

# 4. Table captions
print()
print('=== TABLE CAPTIONS ===')
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if text.startswith('Table') or (text.startswith('Fig') and '.' in text) or text.startswith('Figure'):
        print(f'  Para {i}: {text[:120]}')

# 5. Author placeholders
print()
print('=== AUTHOR PLACEHOLDERS ===')
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if '[Author' in text or '[Affiliation' in text or '[e-mail' in text or '[Corresponding' in text:
        print(f'  Para {i}: {text[:120]}')

# 6. Check for unresolved items
print()
print('=== UNRESOLVED ITEMS ===')
# Check for "Working title", "Ranking", "Ordering"
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if 'Working title' in text or 'Ranking' in text or 'Ordering' in text:
        print(f'  Para {i}: {text[:120]}')

# Check for placeholders
for ph in ['[Author', '[Affiliation', '[e-mail', '[Repository', '[Software licence', 'no software licence']:
    found = False
    for i, p in enumerate(doc.paragraphs):
        if ph in p.text:
            found = True
            print(f'  Placeholder "{ph}" found in Para {i}: {p.text[:100]}')
    if not found:
        print(f'  Placeholder "{ph}" NOT found')

# 7. Check Greek symbols and equations
print()
print('=== GREEK SYMBOLS AND EQUATIONS ===')
greek_count = 0
math_pas = []
for i, p in enumerate(doc.paragraphs):
    text = p.text
    greek_chars = 'αβγδεζηθικλμνξοπρστυφχψΩαβγδεζηθικλμνξοπρστυφχψ'
    if any(c in text for c in greek_chars):
        greek_count += 1
        if greek_count <= 8:
            math_pas.append(f'  Para {i}: {text[:120]}')
for m in math_pas:
    print(m)
print(f'Total paragraphs with Greek letters: {greek_count}')

# 8. Check numerical results match frozen records
print()
print('=== KEY NUMERICAL CHECKS ===')
# Look for key numbers from the frozen evaluation
key_nums = {
    '287': 0, '352': 0, '65': 0, '358': 0, '523': 0, '505': 0, '615': 0,
    '0.934': 0, '0.961': 0, '0.906': 0, '10.56': 0, '11.49': 0, '2.72': 0,
    '4.39': 0, '0.0005': 0, '19.15': 0, '15.1': 0, '242.9': 0, '26.0': 0,
    '11.6': 0, '5.0': 0, '30.2': 0, '19.6': 0, '9.7': 0, '0.951': 0,
    '0.946': 0, '0.967': 0, '131': 0, '806': 0, '830': 0, '851': 0,
    '0.037': 0, '12.2': 0, '0.928': 0, '382.9': 0, '25.8': 0, '380': 0,
    '37': 0, '93': 0, '383': 0, '380': 0
}
# Actually just search for these numbers in the text
for num_str, _ in key_nums.items():
    count = 0
    for i, p in enumerate(doc.paragraphs):
        if num_str in p.text:
            count += 1
    if count > 0:
        key_nums[num_str] = count

for k, v in key_nums.items():
    if v > 0:
        print(f'  {k}: found in {v} paragraphs')

print()
print('=== VERDICT ASSESSMENT ===')
# Summarize findings
print('Based on the audit, please determine READY / NOT READY status')
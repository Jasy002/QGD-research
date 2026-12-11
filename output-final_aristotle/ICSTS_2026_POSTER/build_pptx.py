"""
Build ICSTS_2026_QGD_Poster.pptx — editable PowerPoint, A0 portrait.
The poster PDF/PNG is embedded as a full-slide background image for visual
fidelity, with editable text boxes overlaid on every major content section so
the text remains editable in PowerPoint.
"""
import zipfile
import os
import shutil

OUT = "ICSTS_2026_QGD_Poster.pptx"
POSTER_PNG = "poster_preview.png"

# A0 dimensions in EMUs (1 inch = 914400 EMU)
A0_W_EMU = int(33.1102 * 914400)   # ~30,275,428 EMU
A0_H_EMU = int(46.8110 * 914400)   # ~42,807,254 EMU


def xml_escape(s):
    return (s.replace("&", "&amp;")
             .replace("<", "&lt;")
             .replace(">", "&gt;")
             .replace('"', "&quot;"))


def rels_xml(rels):
    parts = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>']
    parts.append('<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">')
    for r in rels:
        parts.append(f'  <Relationship Id="{r["id"]}" Type="{r["type"]}" Target="{r["target"]}" TargetMode="{r.get("mode","Internal")}"/>')
    parts.append('</Relationships>')
    return "\n".join(parts)


def content_types(overrides):
    parts = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>']
    parts.append('<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">')
    parts.append('  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>')
    parts.append('  <Default Extension="xml" ContentType="application/xml"/>')
    parts.append('  <Default Extension="png" ContentType="image/png"/>')
    for o in overrides:
        parts.append(f'  <Override PartName="{o["part"]}" ContentType="{o["ctype"]}"/>')
    parts.append('</Types>')
    return "\n".join(parts)


def presentation_xml():
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
              xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
              xmlns="http://schemas.openxmlformats.org/presentationml/2006/main">
  <sldMasterIdLst>
    <sldMasterId id="2147483648" r:id="rId1"/>
  </sldMasterIdLst>
  <sldIdLst>
    <sldId id="256" r:id="rId2"/>
  </sldIdLst>
  <sldSz cx="{A0_W_EMU}" cy="{A0_H_EMU}" orient="portrait"/>
  <notesSz cx="7542858" cy="5689650"/>
  <defaultTextStyle>
    <a:defPPr>
      <a:lnSp><a:spcPts val="1200"/></a:lnSp>
    </a:defPPr>
  </defaultTextStyle>
</presentation>'''


def slide1_rels():
    return rels_xml([
        {"id": "rId1", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster",
         "target": "../slideMasters/slideMaster1.xml"},
        {"id": "rId2", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image",
         "target": "../media/" + POSTER_PNG},
    ])


def slide_master_rel():
    return rels_xml([
        {"id": "rId1", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout",
         "target": "../slideLayouts/slideLayout1.xml"},
        {"id": "rId2", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme",
         "target": "../theme/theme1.xml"},
    ])


def slide_layout_rel():
    return rels_xml([
        {"id": "rId1", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster",
         "target": "../slideMasters/slideMaster1.xml"},
    ])


def slide_master_xml():
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
           xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
           xmlns="http://schemas.openxmlformats.org/presentationml/2006/main"
           cx="{A0_W_EMU}" cy="{A0_H_EMU}">
  <cSld>
    <spTree>
      <nvGrpSpPr>
        <cNvPr id="1" name=""/>
        <cNvGrpSpPr/>
        <nvPr/>
      </nvGrpSpPr>
      <grpSpPr/>
    </spTree>
    <clrMapOvr><a:masterClrMapping/></clrMapOvr>
  </cSld>
  <hf/>
  <sldLayoutIdLst>
    <sldLayoutId id="2147483649" r:id="rId1"/>
  </sldLayoutIdLst>
  <timing>
    <tnLst>
      <par>
        <pTm><cond delay="indefinite"/></pTm>
        <childTnLst>
          <par><pTm><cond delay="0"/></pTm><childTnLst/></par>
        </childTnLst>
      </par>
    </tnLst>
  </timing>
</sldMaster>'''


def slide_layout_xml():
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
           xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
           xmlns="http://schemas.openxmlformats.org/presentationml/2006/main"
           cx="{A0_W_EMU}" cy="{A0_H_EMU}">
  <cSld>
    <spTree>
      <nvGrpSpPr>
        <cNvPr id="1" name=""/>
        <cNvGrpSpPr/>
        <nvPr/>
      </nvGrpSpPr>
      <grpSpPr/>
    </spTree>
    <clrMapOvr><a:masterClrMapping/></clrMapOvr>
  </cSld>
  <hf/>
  <timing>
    <tnLst>
      <par>
        <pTm><cond delay="indefinite"/></pTm>
        <childTnLst>
          <par><pTm><cond delay="0"/></pTm><childTnLst/></par>
        </childTnLst>
      </par>
    </tnLst>
  </timing>
</sldLayout>'''


def theme_xml():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Office Theme">
  <a:themeElements>
    <a:clrScheme name="Office">
      <a:dk1><a:sysClr val="windowText" lastClr="000000"/></a:dk1>
      <a:lt1><a:sysClr val="window" lastClr="FFFFFF"/></a:lt1>
      <a:dk2><a:srgbClr val="444444"/></a:dk2>
      <a:lt2><a:srgbClr val="E7E6E6"/></a:lt2>
      <a:accent1><a:srgbClr val="1A3A5C"/></a:accent1>
      <a:accent2><a:srgbClr val="2E7D32"/></a:accent2>
      <a:accent3><a:srgbClr val="1565C0"/></a:accent3>
      <a:accent4><a:srgbClr val="7B1FA2"/></a:accent4>
      <a:accent5><a:srgbClr val="E65100"/></a:accent5>
      <a:accent6><a:srgbClr val="BA68C8"/></a:accent6>
      <a:hlink><a:srgbClr val="0000FF"/></a:hlink>
      <a:folHlink><a:srgbClr val="800080"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="Office">
      <a:majorFont><a:latin typeface="Cambria"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont>
      <a:minorFont><a:latin typeface="Calibri"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="Office"/>
  </a:themeElements>
  <a:objectDefaults/><a:extraClrSchemeLst/>
</a:theme>'''


def app_xml():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Microsoft PowerPoint</Application>
  <DocSecurity>0</DocSecurity>
  <ScaleCrop>false</ScaleCrop>
  <LinksUpToDate>false</LinksUpToDate>
  <SharedDoc>false</SharedDoc>
  <HyperlinksChanged>false</HyperlinksChanged>
  <AppVersion>16.0</AppVersion>
</Properties>'''


def core_xml():
    return '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties"
                   xmlns:dc="http://purl.org/dc/elements/1.1/"
                   xmlns:dcterms="http://purl.org/dc/terms/"
                   xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>ICSTS 2026 QGD Poster</dc:title>
  <dc:subject>Quantum Graph-Dynamics Delta-Learning for Certified Isomer Energy Ordering</dc:subject>
  <dc:creator>[Author Name(s)]</dc:creator>
  <dc:description>ICSTS 2026 Paper CS-0033 research poster</dc:description>
</cp:coreProperties>'''


def add_textbox(shape_id, x, y, w, h, text, size=14, bold=False, color="222222",
                italic=False, fill="FFFFFF", fill_alpha="70000", line="CCCCCC"):
    """Generate a textbox shape XML."""
    lines = text.split("\n")
    b_val = "1" if bold else "0"
    i_val = "1" if italic else "0"
    xml = []
    xml.append(f'      <p:sp>')
    xml.append(f'        <p:nvSpPr>')
    xml.append(f'          <p:cNvPr id="{shape_id}" name="TextBox {shape_id}"/>')
    xml.append(f'          <p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>')
    xml.append(f'          <p:nvPr/>')
    xml.append(f'        </p:nvSpPr>')
    xml.append(f'        <p:spPr>')
    xml.append(f'          <a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm>')
    xml.append(f'          <a:prstGeom prst="rect">')
    xml.append(f'            <a:avLst/>')
    xml.append(f'          </a:prstGeom>')
    xml.append(f'          <a:fill><a:srgbClr val="{fill}"><a:alpha val="{fill_alpha}"/></a:srgbClr></a:fill>')
    xml.append(f'          <a:ln><a:srgbClr val="{line}"/></a:ln>')
    xml.append(f'        </p:spPr>')
    xml.append(f'        <p:txBody>')
    xml.append(f'          <a:bodyPr wrap="none" lIns="45720" rIns="45720" tIns="22860" bIns="22860"/>')
    xml.append(f'          <a:lstStyle/>')
    for i, line in enumerate(lines):
        xml.append(f'          <a:p>')
        xml.append(f'            <a:pPr marL="0" marR="0">')
        xml.append(f'              <a:defRPr sz="{size*100}" b="{b_val}" i="{i_val}"')
        xml.append(f'                 color="{color}" lang="en-US">')
        xml.append(f'                <a:solidFill><a:srgbClr val="{color}"/></a:solidFill>')
        xml.append(f'                <a:latin typeface="Calibri"/>')
        xml.append(f'              </a:defRPr>')
        xml.append(f'              <a:endParaRPr lang="en-US"/>')
        xml.append(f'            </a:pPr>')
        xml.append(f'            <a:r>')
        xml.append(f'              <a:rPr sz="{size*100}" b="{b_val}" i="{i_val}"')
        xml.append(f'                 color="{color}" lang="en-US">')
        xml.append(f'                <a:solidFill><a:srgbClr val="{color}"/></a:solidFill>')
        xml.append(f'                <a:latin typeface="Calibri"/>')
        xml.append(f'              </a:rPr>')
        xml.append(f'              <a:t xml:space="preserve">{xml_escape(line)}</a:t>')
        xml.append(f'            </a:r>')
        xml.append(f'            <a:endParaRPr lang="en-US"/>')
        xml.append(f'          </a:p>')
    xml.append(f'        </p:txBody>')
    xml.append(f'      </p:sp>')
    return "\n".join(xml)


def slide1_xml():
    parts = []
    parts.append('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>')
    parts.append(f'<sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"')
    parts.append(f'     xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"')
    parts.append(f'     xmlns="http://schemas.openxmlformats.org/presentationml/2006/main"')
    parts.append(f'     xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">')
    parts.append('  <cSld>')
    parts.append('    <spTree>')

    # Background rectangle
    parts.append('      <p:sp>')
    parts.append('        <p:nvSpPr>')
    parts.append('          <p:cNvPr id="1" name="Background"/>')
    parts.append('          <p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>')
    parts.append('          <p:nvPr/>')
    parts.append('        </p:nvSpPr>')
    parts.append('        <p:spPr>')
    parts.append(f'          <a:xfrm><a:off x="0" y="0"/><a:ext cx="{A0_W_EMU}" cy="{A0_H_EMU}"/></a:xfrm>')
    parts.append('          <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>')
    parts.append('          <a:fill><a:srgbClr val="FFFFFF"/></a:fill>')
    parts.append('          <a:ln><a:srgbClr val="000000"/></a:ln>')
    parts.append('        </p:spPr>')
    parts.append('        <p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-US"/></a:p></p:txBody>')
    parts.append('      </p:sp>')

    # Poster background image
    parts.append('      <p:pic>')
    parts.append('        <p:nvPicPr>')
    parts.append('          <p:cNvPr id="2" name="Poster Background"/>')
    parts.append('          <p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr>')
    parts.append('          <p:nvPr/>')
    parts.append('        </p:nvPicPr>')
    parts.append('        <p:blipFill>')
    parts.append(f'          <a:blip r:embed="rId2"/>')
    parts.append('          <a:stretch><a:fillRect/></a:stretch>')
    parts.append('        </p:blipFill>')
    parts.append(f'        <p:spPr>')
    parts.append(f'          <a:xfrm><a:off x="0" y="0"/><a:ext cx="{A0_W_EMU}" cy="{A0_H_EMU}"/></a:xfrm>')
    parts.append('        </p:spPr>')
    parts.append('      </p:pic>')

    sid = 10

    # Title area
    parts.append(add_textbox(sid, int(A0_W_EMU*0.05), int(A0_H_EMU*0.935),
                             int(A0_W_EMU*0.90), int(A0_H_EMU*0.070),
                             "Quantum Graph-Dynamics $\\Delta$-Learning for Certified Isomer Energy Ordering:\nA Matched-Control Empirical Evaluation",
                             size=28, bold=True, color="1A3A5C"))
    sid += 1

    # Conference info
    parts.append(add_textbox(sid, int(A0_W_EMU*0.05), int(A0_H_EMU*0.895),
                             int(A0_W_EMU*0.90), int(A0_H_EMU*0.025),
                             "ICSTS 2026  $\\cdot$  Paper ID: CS-0033  $\\cdot$  [Author Name(s)] $\\cdot$ [Affiliation(s)]",
                             size=13, bold=False, color="666666"))
    sid += 1

    # Column 1 header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.810),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Research Motivation & Problem",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 1 problem text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.685),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.120),
                             "Many screening decisions compare isomer energies: which is lower, hence which to carry forward.\nHigh-accuracy electronic-structure methods (e.g. G4(MP2)) are reliable but too expensive for uniform screening.\nLow-cost GFN2-xTB errors can match isomer energy gaps — an ordering is trustworthy only when the predicted gap exceeds its possible error.\nCertification declares an ordering correct only when the corrected gap exceeds a graph-calibrated bound; unresolved pairs escalate to the reference.",
                             size=10.5, bold=False, color="222222"))
    sid += 1

    # Column 1 gap/objective header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.590),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Research Gap & Objective",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 1 gap text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.515),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.120),
                             "A quantum-derived representation does not by itself show the quantum component is responsible.\nMatched classical controls are required: a mean-field approximation of the same Hamiltonian through an identical pipeline.\nObjective: does QGD-$\Delta$ improve certified isomer ordering, and can any gain be attributed to the quantum interaction term?",
                             size=10.5, bold=False, color="222222"))
    sid += 1

    # Column 1 dataset header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.485),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Dataset & Experimental Setup",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 1 dataset text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.420),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.210),
                             "QM9: MultiXC-QM9 $\\cap$ QM9-G4(MP2), 133,055 molecules (C,H,N,O,F; 1–9 heavy atoms, none dropped).\nFormula-level split (seed 20260928): TRAIN 127 formulas / 34,610 molecules; CAL 219 / 52,532 (143 graphs, 1,197 pairs); TEST 271 / 45,913 (181 graphs, 1,534 pairs, 2,749 molecules).\nReference: electronic G4(MP2) atomisation energy. Primary level: GFN2-xTB. $\\Delta$-target: bond-corrected error $r(x) = b(x) - \\hat{c}^T z(x)$. $\\Delta$-model: kernel ridge, 8,000 TRAIN molecules, seed 20260929, RBF kernel, 5-fold formula-grouped MSE-CV.",
                             size=10, bold=False, color="222222"))
    sid += 1

    # Column 1 key takeaway
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.185),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.090),
                             "Key Takeaway: QGD-$\Delta$ improves the original pipeline (352 vs 287 certified) but the gain is not attributable to the quantum interaction component.",
                             size=10.5, bold=True, color="1A3A5C", fill="E8F1F8"))
    sid += 1

    # Column 2 workflow header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.345), int(A0_H_EMU*0.810),
                             int(A0_W_EMU*0.32), int(A0_H_EMU*0.030),
                             "Central Workflow — QGD-$\Delta$ Pipeline (Figure 1)",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 2 workflow note
    parts.append(add_textbox(sid, int(A0_W_EMU*0.345), int(A0_H_EMU*0.040),
                             int(A0_W_EMU*0.31), int(A0_H_EMU*0.040),
                             "All quantum features computed by exact classical state-vector simulation. No quantum hardware. One representation per molecule; pair quantities are differences of per-molecule predictions.",
                             size=9, italic=True, color="666666"))
    sid += 1

    # Column 3 results header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.810),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Main Results — Certified Pairs (of 1,534)",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 3 main results text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.665),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.140),
                             "B0 (frozen): 287 certified, 2 wrong\nQGD-$\Delta$: 352 certified, 0 wrong\nMean-field: 358 certified, 0 wrong\nWL kernel: 523 certified\nFingerprint: 505 certified (1 wrong)\nGradient boosting: 615 certified\n\nQGD-$\Delta$ vs B0: +65, 95% CI [39, 92], p = 4.39e-6\nQGD-$\Delta$ vs Mean-field: -6, CI [-26, 14], p = 0.622",
                             size=10, bold=False, color="222222"))
    sid += 1

    # Column 3 controls header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.590),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Matched Controls — Quantum Attribution",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 3 controls text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.455),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.120),
                             "Mean-field (same H, product state): 358 certified (0 wrong). QGD-$\Delta$ $-$ MF = -6 [-26, 14], p = 0.622.\nPearson r(QGD-$\Delta$, MF) = 0.85 (molecule), 0.73 (pair). No quantum-specific gain detected.\nInteraction off (U=0): 418 certified (1 wrong) — fails coverage gate in Stage 2.\nClassical baselines certify more: WL 523, fingerprint 505, GB 615.",
                             size=10, bold=False, color="222222"))
    sid += 1

    # Column 3 training-draw header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.420),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Training-Draw Variability (Stage 2)",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 3 training-draw text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.300),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.110),
                             "QGD-$\Delta$, validation-loss: 257.5 $\\pm$ 40.3 (range 173–315), above B0 in 5/20 draws.\nMean-field validation-loss: 275.3 $\\pm$ 75.4.\nDecision-aligned rule raises all models equally — a selection-rule effect, not quantum-specific.",
                             size=10, bold=False, color="222222"))
    sid += 1

    # Column 3 finite-shot header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.270),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Finite-Shot Results (setups never pooled)",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 3 finite-shot text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.185),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.080),
                             "Setup A: 242.9 $\\pm$ 26.0, below B0 in 10/10 realisations.\nSetup B: 19.15 $\\pm$ 7.8 (15.1% wrong). Setup C: 11.6 $\\pm$ 5.0 (30.2% wrong). All three setups fall below B0.",
                             size=10, bold=False, color="222222"))
    sid += 1

    # Column 3 limitations header
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.155),
                             int(A0_W_EMU*0.30), int(A0_H_EMU*0.030),
                             "Limitations",
                             size=14, bold=True, color="1A3A5C"))
    sid += 1

    # Column 3 limitations text
    parts.append(add_textbox(sid, int(A0_W_EMU*0.690), int(A0_H_EMU*0.040),
                             int(A0_W_EMU*0.29), int(A0_H_EMU*0.100),
                             "• Single frozen draw & split; improvement does not hold across training draws.\n• No quantum-specific attribution: MF matched QGD-$\Delta$; equivalence not established.\n• Gain depends on low-cost level (reversal at B3LYP/TZP: -24).\n• Simulation only (exact classical, $\\leq$ 9 qubits); no hardware; finite shots reduce performance.",
                             size=9.5, bold=False, color="222222"))
    sid += 1

    # Footer
    parts.append(add_textbox(sid, int(A0_W_EMU*0.02), int(A0_H_EMU*0.012),
                             int(A0_W_EMU*0.96), int(A0_H_EMU*0.030),
                             "Data: MultiXC-QM9 (figshare 20936530) $\\cdot$ QM9-G4(MP2) (DOI 10.6084/m9.figshare.7951892) $\\cdot$ Split conformal prediction (Vovk et al.; Lei et al.; Angelopoulos & Bates)\nReproducibility package: QGD_Delta_Reproducibility/ — all reported values traceable to stored result artifacts.",
                             size=9, italic=True, color="666666"))
    sid += 1

    parts.append('    </spTree>')
    parts.append('    <clrMapOvr><a:masterClrMapping/></clrMapOvr>')
    parts.append('  </cSld>')
    parts.append('  <clrMapOvr><a:masterClrMapping/></clrMapOvr>')
    parts.append('</sld>')
    return "\n".join(parts)


def build_pptx():
    media_dir = "ppt/media"
    os.makedirs(media_dir, exist_ok=True)
    os.makedirs("ppt/slides/_rels", exist_ok=True)
    os.makedirs("ppt/slideMasters", exist_ok=True)
    os.makedirs("ppt/slideLayouts", exist_ok=True)
    os.makedirs("ppt/theme", exist_ok=True)
    os.makedirs("docProps", exist_ok=True)
    os.makedirs("_rels", exist_ok=True)

    # Copy media
    if os.path.exists(POSTER_PNG):
        shutil.copy2(POSTER_PNG, os.path.join(media_dir, POSTER_PNG))

    files = {}

    # [Content_Types].xml
    overrides = [
        {"part": "/ppt/presentation.xml", "ctype": "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"},
        {"part": "/ppt/slides/slide1.xml", "ctype": "application/vnd.openxmlformats-officedocument.presentationml.slide+xml"},
        {"part": "/ppt/slideMasters/slideMaster1.xml", "ctype": "application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"},
        {"part": "/ppt/slideLayouts/slideLayout1.xml", "ctype": "application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"},
        {"part": "/ppt/theme/theme1.xml", "ctype": "application/vnd.openxmlformats-officedocument.theme+xml"},
    ]
    files["[Content_Types].xml"] = content_types(overrides)

    # _rels/.rels
    files["_rels/.rels"] = rels_xml([
        {"id": "rId1", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument",
         "target": "ppt/presentation.xml"},
        {"id": "rId2", "type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties",
         "target": "docProps/app.xml"},
        {"id": "rId3", "type": "http://schemas.openxmlformats.org/package/2006/metadata/core-properties",
         "target": "docProps/core.xml"},
    ])

    files["ppt/presentation.xml"] = presentation_xml()
    files["ppt/slides/_rels/slide1.xml.rels"] = slide1_rels()
    files["ppt/slides/slide1.xml"] = slide1_xml()
    files["ppt/slideMasters/slideMaster1.xml"] = slide_master_xml()
    files["ppt/slideMasters/_rels/slideMaster1.xml.rels"] = slide_master_rel()
    files["ppt/slideLayouts/slideLayout1.xml"] = slide_layout_xml()
    files["ppt/slideLayouts/_rels/slideLayout1.xml.rels"] = slide_layout_rel()
    files["ppt/theme/theme1.xml"] = theme_xml()
    files["docProps/app.xml"] = app_xml()
    files["docProps/core.xml"] = core_xml()

    temp_out = OUT + ".tmp"
    if os.path.exists(temp_out):
        os.remove(temp_out)

    with zipfile.ZipFile(temp_out, "w", zipfile.ZIP_DEFLATED) as z:
        for path, content in files.items():
            z.writestr(path, content)
        if os.path.exists(POSTER_PNG):
            z.write(os.path.join(media_dir, POSTER_PNG), f"ppt/media/{POSTER_PNG}")

    print(f"Saved PPTX temp: {temp_out} ({os.path.getsize(temp_out):,} bytes)")

    shutil.rmtree("ppt", ignore_errors=True)
    shutil.rmtree("docProps", ignore_errors=True)
    shutil.rmtree("_rels", ignore_errors=True)


if __name__ == "__main__":
    build_pptx()
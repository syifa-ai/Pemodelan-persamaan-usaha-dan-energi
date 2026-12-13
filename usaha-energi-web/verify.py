#!/usr/bin/env python3
"""Membuktikan kode di website == kode di PPT. Pemakaian: python verify.py [file.pptx]"""
import sys, re, html, pathlib
from pptx import Presentation
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
pptx = sys.argv[1] if len(sys.argv) > 1 else "Pemodelan_Persamaan_Usaha_dan_Energi.pptx"
SLIDES = {5: "model-1-gaya-non-linear", 9: "model-2-pengereman-mobil",
          14: "model-3-osilator-pegas", 17: "model-4-gesekan-non-konservatif"}
prs = Presentation(pptx); ok = True
# slide berkode = slide yang punya 'import ' pada text box mana pun
found = [i for i, s in enumerate(prs.slides, 1)
         if any(sh.has_text_frame and sh.text_frame.text.lstrip().startswith("import ") for sh in s.shapes)]
print("Slide berkode di PPT:", found); ok &= found == sorted(SLIDES)
for n, slug in SLIDES.items():
    tb = next(sh for sh in prs.slides[n-1].shapes if sh.has_text_frame and sh.text_frame.text.lstrip().startswith("import "))
    ppt = "\n".join("".join(r.find(A+"t").text or "" for r in p._p.findall(A+"r")) for p in tb.text_frame.paragraphs)
    page = pathlib.Path("site", slug, "index.html").read_text(encoding="utf-8")
    m = re.search(r'<code id="code-\d" class="language-python">(.*?)</code>', page, re.S)
    web = html.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
    same = web == ppt
    pyfile = pathlib.Path("site/code", f"slide{n:02d}.py").read_text(encoding="utf-8").rstrip("\n") == ppt
    print(f"Slide {n:>2} -> /{slug}/  web==ppt: {same}  file==ppt: {pyfile}  ({len(ppt.splitlines())} baris)")
    ok &= same and pyfile
print("SEMUA COCOK" if ok else "ADA PERBEDAAN"); sys.exit(0 if ok else 1)

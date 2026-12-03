from pathlib import Path
from zipfile import ZipFile
from PIL import Image
from pptx import Presentation
from docx import Document
import pymupdf

pptx_path = Path('Vu_Huan_Shop_Presentation.pptx')
docx_path = Path('Loi_Thuyet_Trinh_Vu_Huan_Shop.docx')
pdf_path = Path('Vu_Huan_Shop_Preview.pdf')
deck = Presentation(pptx_path)
doc = Document(docx_path)
images = sorted(Path('presentation_preview_final').glob('Slide*.PNG'), key=lambda p: int(p.stem[5:]))
pdf = pymupdf.open(pdf_path)
markers = [p.text for p in doc.paragraphs if p.text.startswith('SLIDE ')]
script_titles = [p.text for p in doc.paragraphs if p.style.name == 'Heading 1'][1:]
deck_titles = []
for slide in deck.slides:
    texts = [s.text.strip() for s in slide.shapes if getattr(s, 'has_text_frame', False) and s.text.strip()]
    deck_titles.append(texts[1] if texts[0].startswith('ĐỒ ÁN') else texts[0])

print('slides / scripts / PNG renders / PDF pages:', len(deck.slides), len(markers), len(images), len(pdf))
print('slide titles match Word (slides 2-27):', deck_titles[1:27] == script_titles[1:27])
print('slides with speaker notes:', sum(bool(s.notes_slide.notes_text_frame.text.strip()) for s in deck.slides))
print('PNG sizes:', set(Image.open(p).size for p in images))
print('PDF aspect ratios:', set(round(p.rect.width / p.rect.height, 3) for p in pdf))
print('file sizes:', pptx_path.stat().st_size, docx_path.stat().st_size, pdf_path.stat().st_size)
print('PPTX/DOCX archive integrity:', ZipFile(pptx_path).testzip(), ZipFile(docx_path).testzip())
assert len(deck.slides) == len(markers) == len(images) == len(pdf) == 28
assert deck_titles[1:27] == script_titles[1:27]
assert all(Image.open(p).size == (1920, 1080) for p in images)
assert all(s.notes_slide.notes_text_frame.text.strip() for s in deck.slides)
assert all(abs(p.rect.width / p.rect.height - 16/9) < .002 for p in pdf)
assert ZipFile(pptx_path).testzip() is None and ZipFile(docx_path).testzip() is None

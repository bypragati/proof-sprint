"""Add the 'Make it your own' guide note to three earlier PDF-only source packs.

The first page is overlaid in place. The original page and all canvas/example
pages are retained. Original PDFs are available in Git history. Run once from
the repo root; already-updated guides are skipped. Requires Inter TTF,
ReportLab and PyMuPDF.
"""
from io import BytesIO
from pathlib import Path
import os
import fitz
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

ROOT = Path(__file__).resolve().parents[1]
FONT = Path(os.environ.get('INTER_FONT_DIR','/usr/share/fonts/truetype/artifacts/inter'))
for name,file in [('Inter','Inter_400Regular.ttf'),('InterBold','Inter_700Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))

NOTES = {
    'behavior-lens': 'Use the map to guide the discussion. Let the context shape how far you investigate.',
    'requirements-compass': 'Use the map to challenge your thinking, not to fill every quadrant.',
    'solution-field-map': 'Use the map to widen your options, not to fill every box.',
}
for slug, note in NOTES.items():
    path = ROOT / 'tools' / slug / 'canvas.pdf'
    doc = fitz.open(path)
    page = doc[0]
    if 'Make it your own.' in page.get_text():
        doc.close()
        continue
    assert page.rect == fitz.Rect(0,0,792,612)
    assert not page.get_text('blocks',clip=fitz.Rect(24,565,768,580)), slug
    buf=BytesIO()
    c=Canvas(buf,pagesize=(792,612))
    c.setFont('InterBold',9.8);c.setFillColor(HexColor('#303432'))
    c.drawString(24,37,'Make it your own.')
    c.setFont('Inter',9.8);c.setFillColor(HexColor('#555D57'))
    c.drawString(24+pdfmetrics.stringWidth('Make it your own.  ','InterBold',9.8),37,note)
    c.save()
    overlay=fitz.open(stream=buf.getvalue(),filetype='pdf')
    page.show_pdf_page(page.rect,overlay,0,overlay=True)
    replacement=path.with_suffix('.new.pdf')
    doc.save(replacement,garbage=4,deflate=True)
    doc.close();overlay.close()
    replacement.replace(path)
    with fitz.open(path) as fresh:
        fresh[0].get_pixmap(matrix=fitz.Matrix(5/3,5/3),alpha=False).save(path.parent/'guide.png')
    print(slug)

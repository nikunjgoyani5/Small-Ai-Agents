# utils/pdf.py
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_summary_pdf(title, content):
    """
    Create a PDF with the given title and content.
    Handles Unicode without extra font installation.
    Returns PDF as bytes.
    """
    bio = BytesIO()
    c = canvas.Canvas(bio, pagesize=A4)

    width, height = A4
    y = height - inch

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(1 * inch, y, title)
    y -= 0.5 * inch

    # Body text (multi-line, supports unicode)
    c.setFont("Helvetica", 12)
    text_object = c.beginText(1 * inch, y)
    for line in content.split("\n"):
        text_object.textLine(line)
    c.drawText(text_object)

    c.showPage()
    c.save()

    bio.seek(0)
    return bio.getvalue()

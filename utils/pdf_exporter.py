import io
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

def clauses_to_pdf_bytes(clauses, title="Extracted Clauses"):
    """
    clauses: List[{"clause_type": str, "clause_text": str, "confidence": int}]
    returns BytesIO with PDF contents
    """
    buf = io.BytesIO()
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(buf, pagesize=A4)

    story = [Paragraph(title, styles["Title"]), Spacer(1, 12)]
    for c in clauses:
        story.append(Paragraph(f"<b>{c['clause_type']}</b>", styles["Heading2"]))
        story.append(Paragraph(c["clause_text"], styles["Normal"]))
        story.append(Paragraph(f"Confidence: {c['confidence']}%", styles["Italic"]))
        story.append(Spacer(1, 12))

    doc.build(story)
    buf.seek(0)
    return buf.read()

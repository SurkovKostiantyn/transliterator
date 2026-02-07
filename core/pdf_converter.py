import os

# Try imports
try:
    from docx2pdf import convert
    HAS_WORD_CONVERSION = True
except ImportError:
    HAS_WORD_CONVERSION = False

try:
    import docx
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    HAS_FALLBACK_CONVERSION = True
except ImportError:
    HAS_FALLBACK_CONVERSION = False

def convert_to_pdf(docx_path: str, pdf_path: str) -> bool:
    """
    Converts DOCX to PDF.
    Tries native Word conversion first.
    Falls back to simple text extraction if Word fails or is missing.
    """
    
    # Check if file exists
    if not os.path.exists(docx_path):
        return False

    success = False
    
    # 1. Try Word Conversion (docx2pdf)
    if HAS_WORD_CONVERSION:
        try:
            # win32com might fail if Word is not installed or broken
            convert(docx_path, pdf_path)
            if os.path.exists(pdf_path):
                return True
        except Exception as e:
            print(f"Word conversion failed: {e}")
            # Continue to fallback
            pass

    # 2. Fallback: Simple Text Extraction
    if HAS_FALLBACK_CONVERSION:
        try:
            return _convert_fallback(docx_path, pdf_path)
        except Exception as e:
            print(f"Fallback conversion failed: {e}")
            return False
            
    return False

def _convert_fallback(docx_path: str, pdf_path: str) -> bool:
    """
    Simple conversion: Extract text -> PDF using reportlab.
    NOTE: Does not preserve formatting (bold, tables, images).
    """
    doc = docx.Document(docx_path)
    c = canvas.Canvas(pdf_path, pagesize=A4)
    width, height = A4
    
    # Setup font - default Helvetica doesn't support Cyrillic
    # We ideally need a font. But for standard ReportLab, standard fonts don't support Cyrillic.
    # We should rely on a system font or skip fancy font logic for MVP if possible, 
    # BUT Cyrillic will render as squares without a proper font.
    # Let's try to register Arial if on Windows.
    
    try:
        # Windows path
        font_path = "C:\\Windows\\Fonts\\arial.ttf"
        if os.path.exists(font_path):
            pdfmetrics.registerFont(TTFont('Arial', font_path))
            c.setFont('Arial', 12)
        else:
            # Fallback to standard if we can't find Arial (Cyrillic won't work well)
            c.setFont("Helvetica", 12)
    except:
        pass
        
    y_position = height - 40
    margin = 40
    line_height = 14
    
    for para in doc.paragraphs:
        text = para.text
        if not text:
            continue
            
        # Basic wrapping is hard, reportlab has textObject but let's keep it simple
        # If line is too long, it cuts off.
        # This is "Simple/Ugly" fallback as requested.
        
        # Split by newlines in valid text
        lines = text.split('\n')
        for line in lines:
            if y_position < margin:
                c.showPage()
                y_position = height - 40
                if 'Arial' in pdfmetrics.getRegisteredFontNames():
                    c.setFont('Arial', 12)
            
            c.drawString(margin, y_position, line)
            y_position -= line_height
            
    c.save()
    return True

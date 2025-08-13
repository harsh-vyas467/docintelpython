from fpdf import FPDF
import os

# Get project root directory
project_root = os.path.dirname(os.path.abspath(__file__))

# Ensure folders exist
pdf_folder = os.path.join(project_root, "pdfs")
fonts_folder = os.path.join(project_root, "fonts")
os.makedirs(pdf_folder, exist_ok=True)
os.makedirs(fonts_folder, exist_ok=True)

# Full path for output PDF
pdf_path = os.path.join(pdf_folder, "sample.pdf")

# Path to font
font_path = os.path.join(fonts_folder, "NotoSans-Regular.ttf")

# Create PDF
pdf = FPDF()
pdf.add_page()

# Add Unicode font
pdf.add_font("NotoSans", "", font_path, uni=True)
pdf.set_font("NotoSans", size=16)
pdf.cell(0, 10, "Sample PDF for Testing", ln=True)

pdf.set_font("NotoSans", size=12)
pdf.multi_cell(0, 10,
    "This is a sample PDF document containing text in multiple languages.\n"
    "English: Hello, this is a test.\n"
    "日本語: これはテストです。\n"
    "Español: Esto es una prueba.\n"
    "Français: Ceci est un test.\n"
    "Deutsch: Dies ist ein Test."
)

# Save the PDF
pdf.output(pdf_path)
print(f"sample.pdf generated at: {pdf_path}")

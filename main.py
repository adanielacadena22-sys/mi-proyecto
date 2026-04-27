from reportlab.pdfgen import canvas
from PyPDF2 import PdfReader, PdfWriter

print("INICIO ✅")

# Crear texto encima
c = canvas.Canvas("overlay.pdf")
c.drawString(182, 428.8, "123456")  # Matrícula
c.drawString(159.6, 392, "ALEJANDRA CADENA")  # Nombre
c.drawString(180, 356.9, "ADMINISTRATIVO")
c.drawString(197.5, 319, "HOSPITAL GENERAL")
c.drawString(146, 284, "MATUTINO")
c.drawString(158, 246.4, "SECCIÓN 12")
c.save()

# Mezclar con tu PDF
pdf = PdfReader("CEDULA-AFILIACION-ANTERIOR.pdf")
overlay = PdfReader("overlay.pdf")

writer = PdfWriter()
page = pdf.pages[0]
page.merge_page(overlay.pages[0])
writer.add_page(page)

with open("resultado.pdf", "wb") as f:
    writer.write(f)

print("PDF creado ✅")


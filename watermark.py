from PyPDF2 import PdfReader, PdfWriter
# Add watermark page logic here
reader = PdfReader("input.pdf")
writer = PdfWriter()
for page in reader.pages:
    writer.add_page(page)
writer.write("output.pdf")

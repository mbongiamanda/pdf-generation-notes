from PyPDF2 import PdfMerger
merger = PdfMerger()
for f in ["a.pdf", "b.pdf"]:
    merger.append(f)
merger.write("merged.pdf")

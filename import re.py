from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font('helvetica', size=12)
pdf.cell(w = 0, h = 0, txt = 'hello_world',align = 'c')
pdf.image("G:\\Media\\Movies\\Palo Alto (2013) [1080p]\\WWW.YTS.RE.jpg")
pdf.output('document_with_image.pdf')
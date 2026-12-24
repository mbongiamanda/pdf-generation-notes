const PDFDocument = require("pdfkit");
const doc = new PDFDocument();
doc.pipe(require("fs").createWriteStream("out.pdf"));
doc.text("Hello PDF");
doc.end();

// pdf2png in.pdf pageIndex widthPx out.png  -> renders one PDF page
import PDFKit
import AppKit
let a = CommandLine.arguments
guard let doc = PDFDocument(url: URL(fileURLWithPath: a[1])), let page = doc.page(at: Int(a[2])!) else { print("cannot open"); exit(1) }
let w = CGFloat(Int(a[3])!), r = page.bounds(for: .mediaBox), h = w * r.height / r.width
let img = page.thumbnail(of: NSSize(width: w, height: h), for: .mediaBox)
guard let tiff = img.tiffRepresentation, let rep = NSBitmapImageRep(data: tiff), let png = rep.representation(using: .png, properties: [:]) else { exit(1) }
try! png.write(to: URL(fileURLWithPath: a[4]))
print(a[4], Int(w), Int(h))

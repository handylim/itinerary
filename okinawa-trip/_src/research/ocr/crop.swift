import AppKit
// crop a rectangle of an image and save it as PNG: crop <image> <x> <y> <w> <h> <scalePercent> <out.png>
let a = CommandLine.arguments
guard let img = NSImage(contentsOfFile: a[1]), let full = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { exit(1) }
let r = CGRect(x: Int(a[2])!, y: Int(a[3])!, width: Int(a[4])!, height: Int(a[5])!)
let scale = Int(a[6])!
guard let c = full.cropping(to: r) else { exit(1) }
let W = Int(CGFloat(c.width) * CGFloat(scale) / 100), H = Int(CGFloat(c.height) * CGFloat(scale) / 100)
let out = NSImage(size: NSSize(width: W, height: H))
out.lockFocus(); NSGraphicsContext.current?.imageInterpolation = .high; NSImage(cgImage: c, size: .zero).draw(in: NSRect(x: 0, y: 0, width: W, height: H)); out.unlockFocus()
let rep = NSBitmapImageRep(data: out.tiffRepresentation!)!
try rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[7]))

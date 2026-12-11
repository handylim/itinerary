// montage out.png cols cellPx img1 img2 ...  -> contact sheet with 1-based index labels
import AppKit
import ImageIO
let a = CommandLine.arguments
let out = a[1], cols = Int(a[2])!, cell = Int(a[3])!
let files = Array(a[4...])
let rows = max(1, (files.count + cols - 1) / cols)
let W = cols * cell, H = rows * (cell * 3 / 4)
let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: W, pixelsHigh: H, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
NSGraphicsContext.saveGraphicsState()
NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
NSColor.white.setFill(); NSRect(x: 0, y: 0, width: W, height: H).fill()
let attrs: [NSAttributedString.Key: Any] = [.font: NSFont.boldSystemFont(ofSize: CGFloat(cell) / 9), .foregroundColor: NSColor.red, .backgroundColor: NSColor.white.withAlphaComponent(0.85)]
for (i, f) in files.enumerated() {
  guard let src = CGImageSourceCreateWithURL(URL(fileURLWithPath: f) as CFURL, nil), let cg = CGImageSourceCreateImageAtIndex(src, 0, nil) else { print("skip", f); continue }
  let x = (i % cols) * cell, y = H - (i / cols + 1) * (cell * 3 / 4)
  let s = CGSize(width: cg.width, height: cg.height)
  let sc = min(CGFloat(cell) / s.width, CGFloat(cell * 3 / 4) / s.height)
  let w = s.width * sc, h = s.height * sc
  let img = NSImage(cgImage: cg, size: s)
  img.draw(in: NSRect(x: CGFloat(x) + (CGFloat(cell) - w) / 2, y: CGFloat(y) + (CGFloat(cell * 3 / 4) - h) / 2, width: w, height: h))
  let label = NSAttributedString(string: " \(i + 1) ", attributes: attrs)
  label.draw(at: NSPoint(x: CGFloat(x) + 4, y: CGFloat(y) + CGFloat(cell * 3 / 4) - label.size().height - 4))
}
NSGraphicsContext.restoreGraphicsState()
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: out))
print(out, W, H)

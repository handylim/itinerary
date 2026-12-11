import Vision
import AppKit
// OCR a timetable image (optionally one rectangle of it): ocr <image> [x y w h]  -> "y x w h text" per box, in image pixels
let a = CommandLine.arguments
guard let img = NSImage(contentsOfFile: a[1]), let full = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { exit(1) }
var cg = full, ox = 0, oy = 0
if a.count >= 6 {
  let r = CGRect(x: Int(a[2])!, y: Int(a[3])!, width: Int(a[4])!, height: Int(a[5])!)
  if let c = full.cropping(to: r) { cg = c; ox = Int(r.origin.x); oy = Int(r.origin.y) }
}
let scale = max(1, (2400 * 100) / max(cg.width, 1))   // upscale small crops so the digits are ~30 px high
if scale > 100 {
  let w = cg.width * scale / 100, h = cg.height * scale / 100
  let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
  ctx.interpolationQuality = .high
  ctx.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))
  if let c = ctx.makeImage() { cg = c }
}
let req = VNRecognizeTextRequest()
req.recognitionLevel = .accurate
req.recognitionLanguages = ["ja-JP", "en-US"]
req.usesLanguageCorrection = false
try VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
let W = CGFloat(cg.width), H = CGFloat(cg.height)
for obs in (req.results ?? []) {
  if let top = obs.topCandidates(1).first {
    let b = obs.boundingBox
    print("\(Int((1 - b.maxY) * H)) \(Int(b.minX * W)) \(Int(b.width * W)) \(Int(b.height * H)) \(top.string)")
  }
}

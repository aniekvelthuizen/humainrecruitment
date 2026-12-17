// Zet een uitgeknipte PNG op het verloop van de stage-slider (gemeten in het huidige Webflow-beeld) en schrijft een JPG.
// Gebruik: swift generated/op_verloop.swift uitgeknipt.png uit.jpg
import AppKit
import CoreGraphics

let a = CommandLine.arguments
guard a.count == 3, let fg = NSImage(contentsOfFile: a[1]),
      let cg = fg.cgImage(forProposedRect: nil, context: nil, hints: nil) else { print("gebruik: op_verloop.swift in.png uit.jpg"); exit(1) }
let w = cg.width, h = cg.height
// boven -> onder, elke 10 %, sRGB 0-255
let stops: [(Double, Double, Double)] = [
  (51, 16, 106), (41, 32, 119), (35, 52, 130), (25, 73, 139), (12, 94, 150), (0, 112, 159),
  (0, 129, 171), (0, 147, 181), (93, 163, 186), (168, 179, 189), (234, 196, 193)]
let space = CGColorSpace(name: CGColorSpace.sRGB)!
let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0, space: space,
                    bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
let colors = stops.map { CGColor(colorSpace: space, components: [$0.0 / 255, $0.1 / 255, $0.2 / 255, 1])! } as CFArray
let locs: [CGFloat] = (0..<stops.count).map { CGFloat($0) / CGFloat(stops.count - 1) }
let grad = CGGradient(colorsSpace: space, colors: colors, locations: locs)!
// CoreGraphics: y=0 is onder, dus van boven (h) naar onder (0)
ctx.drawLinearGradient(grad, start: CGPoint(x: 0, y: h), end: CGPoint(x: 0, y: 0), options: [])
ctx.draw(cg, in: CGRect(x: 0, y: 0, width: w, height: h))
let rep = NSBitmapImageRep(cgImage: ctx.makeImage()!)
try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.9])!.write(to: URL(fileURLWithPath: a[2]))
print("ok: \(URL(fileURLWithPath: a[2]).lastPathComponent)")

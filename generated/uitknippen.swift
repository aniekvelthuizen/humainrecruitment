// Knipt de persoon uit een foto naar een transparante PNG, lokaal met Apple Vision (geen upload).
// Gebruik: swift generated/uitknippen.swift invoer.png uitvoer.png
import AppKit
import CoreImage
import Vision

let args = CommandLine.arguments
guard args.count == 3 else { print("gebruik: uitknippen.swift invoer.png uitvoer.png"); exit(1) }
let inURL = URL(fileURLWithPath: args[1]), outURL = URL(fileURLWithPath: args[2])
guard let input = CIImage(contentsOf: inURL) else { print("kan \(args[1]) niet lezen"); exit(1) }

let request = VNGenerateForegroundInstanceMaskRequest()
let handler = VNImageRequestHandler(ciImage: input)
do {
    try handler.perform([request])
    guard let result = request.results?.first else { print("geen persoon gevonden"); exit(2) }
    let buffer = try result.generateMaskedImage(ofInstances: result.allInstances, from: handler, croppedToInstancesExtent: false)
    let ci = CIImage(cvPixelBuffer: buffer)
    let ctx = CIContext()
    let space = CGColorSpace(name: CGColorSpace.sRGB)!
    try ctx.writePNGRepresentation(of: ci, to: outURL, format: .RGBA8, colorSpace: space)
    print("ok: \(outURL.lastPathComponent)")
} catch {
    print("fout: \(error)"); exit(3)
}

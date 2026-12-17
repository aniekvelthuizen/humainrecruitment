// Knipt de persoon uit een foto naar een transparante PNG, lokaal (Apple Vision + eigen randbewerking, geen upload).
// Werkt voor beelden tegen een effen lichte studiomuur.
//  1. Vision geeft een grof masker.
//  2. Kern = masker ruim naar binnen (zeker persoon), buiten = masker ruim naar buiten (zeker muur).
//  3. In de rand daartussen wordt de dekking per pixel bepaald uit de kleur: hoe dicht ligt de pixel bij
//     de muurkleur B, gemeten langs de lijn naar de plaatselijke voorgrondkleur F (uitgesmeerd uit de kern).
//  4. De kleur wordt ontmengd: (I - (1-a)·B) / a, zodat er geen lichte zoom op een donkere achtergrond blijft.
// Gebruik: swift -O generated/uitknippen.swift invoer.png uitvoer.png [strak]
//   strak: steilere dekking in de rand (scherpere silhouet bij een zachte, onscherpe rand in de foto).
import AppKit
import CoreImage
import Vision

let args = CommandLine.arguments
guard args.count >= 3 else { print("gebruik: uitknippen.swift invoer.png uitvoer.png"); exit(1) }
let strak = args.count > 3 && args[3] == "strak"
let inURL = URL(fileURLWithPath: args[1]), outURL = URL(fileURLWithPath: args[2])
guard let input = CIImage(contentsOf: inURL) else { print("kan \(args[1]) niet lezen"); exit(1) }
let ext = input.extent
let W = Int(ext.width), H = Int(ext.height)
let u = Double(W) / 1000            // schaal: ~3,4 px bij 4K-portret
let space = CGColorSpace(name: CGColorSpace.sRGB)!
let ctx = CIContext(options: [.workingColorSpace: space])

func pixels(_ img: CIImage) -> [UInt8] {
    var buf = [UInt8](repeating: 0, count: W * H * 4)
    ctx.render(img.cropped(to: ext), toBitmap: &buf, rowBytes: W * 4, bounds: ext, format: .RGBA8, colorSpace: space)
    return buf
}
func morph(_ m: CIImage, _ name: String, _ r: Double) -> CIImage {
    m.clampedToExtent().applyingFilter(name, parameters: ["inputRadius": r]).cropped(to: ext)
}

let request = VNGenerateForegroundInstanceMaskRequest()
let handler = VNImageRequestHandler(ciImage: input)
do {
    try handler.perform([request])
    guard let result = request.results?.first else { print("geen persoon gevonden"); exit(2) }
    let soft = CIImage(cvPixelBuffer: try result.generateScaledMaskForImage(forInstances: result.allInstances, from: handler))
    let core = morph(soft, "CIMorphologyMinimum", 4 * u)
    let outer = morph(soft, "CIMorphologyMaximum", 3 * u)
    // plaatselijke voorgrondkleur: kern-kleuren naar buiten uitgesmeerd
    let premul = input.applyingFilter("CIBlendWithMask", parameters: [
        "inputBackgroundImage": CIImage(color: .black).cropped(to: ext), "inputMaskImage": core])
    let blurR = 12 * u
    let fNum = morph(premul, "CIGaussianBlur", blurR), fDen = morph(core, "CIGaussianBlur", blurR)

    let img = pixels(input), mSoft = pixels(soft), mCore = pixels(core), mOuter = pixels(outer)
    let fn = pixels(fNum), fd = pixels(fDen)

    var bs = [0.0, 0.0, 0.0], n = 0.0
    for i in stride(from: 0, to: W * H * 4, by: 4 * 7) where mOuter[i] < 2 {
        bs[0] += Double(img[i]); bs[1] += Double(img[i + 1]); bs[2] += Double(img[i + 2]); n += 1
    }
    let B = n > 0 ? bs.map { $0 / n } : [240, 240, 240]

    var out = [UInt8](repeating: 0, count: W * H * 4)
    for i in stride(from: 0, to: W * H * 4, by: 4) {
        let cIn = Double(mCore[i]) / 255, oIn = Double(mOuter[i]) / 255
        if oIn < 0.01 { continue }
        let I = [Double(img[i]), Double(img[i + 1]), Double(img[i + 2])]
        var a: Double
        if cIn > 0.98 {
            a = 1
        } else {
            let d = max(Double(fd[i]), 1) / 255
            let F = [Double(fn[i]) / d, Double(fn[i + 1]) / d, Double(fn[i + 2]) / d]
            let fb = [F[0] - B[0], F[1] - B[1], F[2] - B[2]]
            let len2 = fb[0] * fb[0] + fb[1] * fb[1] + fb[2] * fb[2]
            if len2 < 900 {                     // voorgrond lijkt te veel op de muur: houd het Vision-masker aan
                a = Double(mSoft[i]) / 255
            } else {
                a = ((I[0] - B[0]) * fb[0] + (I[1] - B[1]) * fb[1] + (I[2] - B[2]) * fb[2]) / len2
                a = max(0, min(1, (a - 0.08) / 0.84))   // kleine marge: ruis van de muur weg, volle dekking eerder
            }
            a = max(a, cIn) * oIn
            if strak { a = max(0, min(1, (a - 0.3) / 0.45)) }
        }
        if a < 0.004 { continue }
        let s = max(a, 0.2)
        for c in 0..<3 {
            let f = (I[c] - (1 - s) * B[c]) / s
            out[i + c] = UInt8(max(0, min(255, f)) * a)   // voorvermenigvuldigd
        }
        out[i + 3] = UInt8(a * 255)
    }
    let provider = CGDataProvider(data: Data(out) as CFData)!
    let cg = CGImage(width: W, height: H, bitsPerComponent: 8, bitsPerPixel: 32, bytesPerRow: W * 4, space: space,
                     bitmapInfo: CGBitmapInfo(rawValue: CGImageAlphaInfo.premultipliedLast.rawValue),
                     provider: provider, decode: nil, shouldInterpolate: false, intent: .defaultIntent)!
    try NSBitmapImageRep(cgImage: cg).representation(using: .png, properties: [:])!.write(to: outURL)
    print("ok: \(outURL.lastPathComponent) (muur \(B.map { Int($0) }))")
} catch {
    print("fout: \(error)"); exit(3)
}

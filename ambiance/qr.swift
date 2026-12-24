// Dessine dans le terminal le QR code du texte reçu en argument.
import CoreImage
import Foundation

let filtre = CIFilter(name: "CIQRCodeGenerator")!
filtre.setValue(Data(CommandLine.arguments[1].utf8), forKey: "inputMessage")
filtre.setValue("M", forKey: "inputCorrectionLevel")
let image = filtre.outputImage!
let cote = Int(image.extent.width)
var pixels = [UInt8](repeating: 255, count: cote * cote * 4)
CIContext().render(
    image, toBitmap: &pixels, rowBytes: cote * 4, bounds: image.extent, format: .RGBA8,
    colorSpace: CGColorSpaceCreateDeviceRGB())

let marge = 4

// Noir et blanc imposés : le code doit se lire quel que soit le thème du terminal.
func teinte(_ x: Int, _ y: Int) -> Int {
    guard (0..<cote).contains(x), (0..<cote).contains(y) else { return 231 }
    return pixels[(y * cote + x) * 4] < 128 ? 16 : 231
}

for y in stride(from: -marge, to: cote + marge, by: 2) {
    let ligne = (-marge..<cote + marge).map { "\u{1b}[38;5;\(teinte($0, y));48;5;\(teinte($0, y + 1))m▀" }
    print(ligne.joined() + "\u{1b}[0m")
}

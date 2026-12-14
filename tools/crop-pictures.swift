// Cuts each component's picture out of its board.
//
//     swift tools/crop-pictures.swift "/folder/of/boards"
//
// The folder holds one PNG for each component page of the Thread DS Figma
// file, exported whole at any scale and named as the page is, in small
// letters with hyphens: buttons.png, switches-and-sliders.png and so on.
// Where each component sits on its board is `crop` in tools/crops.json, in
// Figma's points. A component drawn on another board of its page names it
// as `board`: the Field is cut from field-identifiers.png.

import Foundation
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

struct Component: Decodable {
    let group: String
    let name: String
    let crop: [Double]
    let board: String?
}

func slug(_ text: String) -> String {
    text.lowercased().replacingOccurrences(of: " ", with: "-")
}

/// Every board is this wide in Figma, so a picture's width gives its scale.
let boardWidth = 1280.0

let arguments = CommandLine.arguments
guard arguments.count == 2 else {
    print("swift tools/crop-pictures.swift \"/folder/of/boards\"")
    exit(1)
}
let boards = URL(fileURLWithPath: arguments[1])
let repo = URL(fileURLWithPath: FileManager.default.currentDirectoryPath)
let list = try JSONDecoder().decode([Component].self, from: Data(contentsOf: repo.appendingPathComponent("tools/crops.json")))
let pictures = repo.appendingPathComponent("components/pictures")
try FileManager.default.createDirectory(at: pictures, withIntermediateDirectories: true)

var loaded: [String: CGImage] = [:]
var made = 0
for component in list {
    let crop = component.crop
    let board = component.board ?? slug(component.group)
    if loaded[board] == nil {
        let file = boards.appendingPathComponent(board + ".png")
        guard let source = CGImageSourceCreateWithURL(file as CFURL, nil),
              let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else {
            print("No board at \(file.path)")
            exit(1)
        }
        loaded[board] = image
    }
    let image = loaded[board]!
    let scale = Double(image.width) / boardWidth
    let rect = CGRect(x: (crop[0] * scale).rounded(), y: (crop[1] * scale).rounded(),
                      width: (crop[2] * scale).rounded(), height: (crop[3] * scale).rounded())
    guard let cut = image.cropping(to: rect) else {
        print("\(component.name) lies outside its board")
        exit(1)
    }
    let file = pictures.appendingPathComponent(slug(component.name) + ".png")
    guard let target = CGImageDestinationCreateWithURL(file as CFURL, UTType.png.identifier as CFString, 1, nil) else { exit(1) }
    // 144 dots an inch marks the picture as drawn at double size.
    let dots = 72 * scale
    CGImageDestinationAddImage(target, cut, [kCGImagePropertyDPIWidth: dots, kCGImagePropertyDPIHeight: dots] as CFDictionary)
    CGImageDestinationFinalize(target)
    made += 1
}
print("\(made) pictures")

// Flags images whose recognized text could be personal data: any run of 4+ digits (IDs, cards,
// phones, account numbers), an @ (emails/handles), or a lot of text (documents, screenshots).
// Usage: swift ocr_flag.swift <dir>  -> TSV: file, verdict, digits_run, words
import Foundation
import Vision
import AppKit
let dir = CommandLine.arguments[1]
let files = (try? FileManager.default.contentsOfDirectory(atPath: dir))?.sorted() ?? []
for f in files where !f.hasPrefix(".") {
    let url = URL(fileURLWithPath: dir).appendingPathComponent(f)
    guard let img = NSImage(contentsOf: url), let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        print("\(f)\tunreadable\t0\t0"); continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    let text = (req.results ?? []).compactMap { $0.topCandidates(1).first?.string }.joined(separator: " ")
    let digits = text.range(of: "[0-9][0-9 \\-]{2,}[0-9]", options: .regularExpression) != nil
    let words = text.split(separator: " ").count
    let verdict = (digits || text.contains("@") || words > 25) ? "FLAG" : "ok"
    print("\(f)\t\(verdict)\t\(digits)\t\(words)")
}

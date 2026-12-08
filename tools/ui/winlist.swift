import CoreGraphics
import Foundation
let owner = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : ""
let list = CGWindowListCopyWindowInfo([.optionAll], kCGNullWindowID) as! [[String: Any]]
for w in list {
  let o = w[kCGWindowOwnerName as String] as? String ?? ""
  if !owner.isEmpty && !o.contains(owner) { continue }
  let n = w[kCGWindowName as String] as? String ?? ""
  let b = w[kCGWindowBounds as String] as? [String: Any] ?? [:]
  let layer = w[kCGWindowLayer as String] as? Int ?? 0
  let on = w[kCGWindowIsOnscreen as String] as? Bool ?? false
  print("\(w[kCGWindowNumber as String]!)\t\(o)\t\(n)\tL\(layer)\ton=\(on)\t\(b["X"]!),\(b["Y"]!),\(b["Width"]!),\(b["Height"]!)")
}

#import "../lib.typ": documentclass

#let anonymous-mode = sys.inputs.at("anonymous", default: "default")
#let options = if anonymous-mode == "default" { (:) } else {
  (anonymous: anonymous-mode == "true")
}
#let (doc, ..) = documentclass(
  doctype: sys.inputs.at("doctype", default: "master"),
  info: (title: "Synthetic metadata regression", author: "NJU_SYNTHETIC_AUTHOR_8124"),
  ..options,
)

#show: doc
Synthetic document for testing PDF metadata.

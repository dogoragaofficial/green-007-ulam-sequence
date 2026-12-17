#let ink = rgb("#162d40")
#let sea = rgb("#056764")
#let mist = rgb("#eff6f5")
#let muted = rgb("#475968")
#let linecolor = rgb("#c0d3d4")
#let small(body) = text(size: 9.5pt, fill: muted, body)
#let tag(body) = text(weight: "bold", tracking: 0.8pt, size: 9pt, fill: sea, upper(body))
#let banner(body) = block(width: 100%, fill: mist, inset: (x: 13pt, y: 10pt),
  stroke: (left: 2pt + sea), above: 10pt, below: 10pt, body)
#let paper(title: "", short: "", series: "", revision: "", date: "", byline: "", body) = {
  set document(title: title, author: byline, date: none)
  set page(paper: "a4", margin: (x: 23mm, top: 24mm, bottom: 23mm),
    header-ascent: 35%, footer-descent: 30%,
    header: [
      #tag[Mathematics] #h(1fr) #small[#series]
      #v(3pt)
      #line(length: 100%, stroke: 0.6pt + linecolor)
    ],
    footer: [
      #line(length: 100%, stroke: 0.6pt + linecolor)
      #v(2pt)
      #small[#short   ·   #revision] #h(1fr)
      #small[#context counter(page).display("1 / 1", both: true)]
    ])
  set text(font: "Libertinus Serif", size: 11.6pt, fill: ink, lang: "en")
  set par(leading: 0.60em, spacing: 0.8em, justify: false)
  set heading(numbering: "1.1")
  show heading.where(level: 1): it => block(above: 16pt, below: 7pt)[
    #set text(size: 16pt, fill: sea)
    #it
  ]
  show heading.where(level: 2): it => block(above: 11pt, below: 5pt)[#text(size: 12.5pt)[#it]]
  show raw: set text(font: "DejaVu Sans Mono", size: 9pt)
  show link: set text(fill: sea)
  show ref: set text(fill: sea)
  show math.equation.where(block: true): set block(above: 9pt, below: 9pt)
  block(above: 0pt, below: 8pt)[#text(26pt, weight: "bold")[#title]]
  small[#byline  ·  #date  ·  #revision]
  v(5pt)
  body
}

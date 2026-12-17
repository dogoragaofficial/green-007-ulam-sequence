"""Build the editable Typst manuscript with bundled fonts. Run in a working copy."""
from pathlib import Path
import typst

base = Path(__file__).resolve().parent
pdf, warnings = typst.compile_with_warnings(
    str(base / "Paper.typ"), root=str(base), ignore_system_fonts=True)
if warnings:
    raise SystemExit("\n".join(str(w) for w in warnings))
(base / "Paper.pdf").write_bytes(pdf)
print(f"Paper.pdf written, {len(pdf)} bytes. Check layout and content before release.")

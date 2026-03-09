import sys
from pathlib import Path

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# -------------------------------------------------
# Usage:
# python tools/export_docs_pdf.py investment/portfolio_tracker
# -------------------------------------------------

RAW_CODEBASE = sys.argv[1]

ROOT = Path(__file__).resolve().parents[1]
CODEBASE_NAME = Path(RAW_CODEBASE).name

DOCS_ROOT = ROOT / "docs" / CODEBASE_NAME
PDF_DIR = DOCS_ROOT / "pdf"
PDF_DIR.mkdir(parents=True, exist_ok=True)

OUT_FILE = PDF_DIR / f"{CODEBASE_NAME}_documentation.pdf"

styles = getSampleStyleSheet()
content = []

# -------------------------------------------------
# Collect markdown content
# -------------------------------------------------
if not DOCS_ROOT.exists():
    print("⚠️ No docs directory found, skipping PDF export.")
    sys.exit(0)

for md in sorted(DOCS_ROOT.rglob("*.md")):
    content.append(
        Paragraph(f"<b>{md.relative_to(DOCS_ROOT)}</b>", styles["Heading3"])
    )
    text = md.read_text(encoding="utf-8").replace("&", "&amp;")
    text = text.replace("<", "&lt;").replace(">", "&gt;")
    text = text.replace("\n", "<br/>")
    content.append(Paragraph(text, styles["Normal"]))

if not content:
    print("⚠️ No markdown files found, skipping PDF export.")
    sys.exit(0)

# -------------------------------------------------
# Build PDF
# -------------------------------------------------
doc = SimpleDocTemplate(str(OUT_FILE))
doc.build(content)

print(f"✅ PDF exported to {OUT_FILE}")

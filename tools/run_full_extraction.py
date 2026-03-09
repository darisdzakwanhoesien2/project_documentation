import subprocess
import sys
from pathlib import Path

# =================================================
# Configuration
# =================================================

ROOT = Path(__file__).resolve().parents[1]

RAW_CODEBASE = sys.argv[1] if len(sys.argv) > 1 else None
if not RAW_CODEBASE:
    print("❌ Usage: python tools/run_full_extraction.py <codebase>")
    sys.exit(1)

CANONICAL = Path(RAW_CODEBASE).name

print("\n🚀 Starting full documentation extraction for:", RAW_CODEBASE)
print("📛 Canonical codebase name:", CANONICAL)
print()

# =================================================
# Pipeline definition (name, script, required)
# =================================================
PIPELINE = [
    ("scan_codebase", "scan_codebase.py", True),
    ("extract_pages", "extract_pages.py", True),
    ("extract_modules", "extract_modules.py", False),
    ("extract_utils", "extract_utils.py", False),
    ("extract_page_module_links", "extract_page_module_links.py", False),
    ("extract_data_inventory", "extract_data_inventory.py", True),
    ("generate_functional_requirements", "generate_functional_requirements.py", True),
    ("generate_mermaid_arch", "generate_mermaid_arch.py", True),
    ("generate_markdown_docs", "generate_markdown_docs.py", True),
    ("ai_enrich_docs", "ai_enrich_docs.py", False),
    ("compute_doc_score", "compute_doc_score.py", True),
    ("export_docs_pdf", "export_docs_pdf.py", False),
]

# =================================================
# Helper: run one step safely
# =================================================
def run_step(step_name: str, script: str, required: bool):
    script_path = ROOT / "tools" / script

    if not script_path.exists():
        msg = f"⚠️ Script not found: {script}"
        if required:
            raise RuntimeError(msg)
        print(msg)
        return

    print(f"▶ Running {script} …")

    try:
        subprocess.run(
            ["python", str(script_path), RAW_CODEBASE],
            check=True
        )
    except subprocess.CalledProcessError as e:
        if required:
            raise RuntimeError(f"❌ Failed at step: {script}") from e
        else:
            print(f"⚠️ Skipped optional step: {script}")

    print()

# =================================================
# Main execution (ONLY ONE LOOP)
# =================================================
def main():
    for step_name, script, required in PIPELINE:
        run_step(step_name, script, required)

    print("✅ Full documentation pipeline completed for", CANONICAL)
    print("=" * 60)
    print("📦 FULL DOCUMENTATION EXTRACTION")
    print(f"📁 Project: {RAW_CODEBASE}")
    print("=" * 60)


if __name__ == "__main__":
    main()


# import sys
# import subprocess
# from pathlib import Path

# TOOLS_DIR = Path(__file__).resolve().parent
# sys.path.insert(0, str(TOOLS_DIR))

# from utils.project_path import parse_project_path


# PIPELINE = [
#     ("Extract modules", "extract_modules.py"),
#     ("Extract utils", "extract_utils.py"),
#     ("Extract pages", "extract_pages.py"),
#     ("Scan codebase", "scan_codebase.py"),
#     ("Extract page → module links", "extract_page_module_links.py"),
# ]


# def run_step(name, script, project):
#     print(f"\n▶ {name}")
#     result = subprocess.run(
#         [sys.executable, str(TOOLS_DIR / script), project],
#         text=True,
#         capture_output=True,
#     )

#     if result.returncode != 0:
#         print(result.stdout)
#         print(result.stderr)
#         raise RuntimeError(f"❌ Step failed: {name}")

#     if result.stdout.strip():
#         print(result.stdout.strip())


# def main():
#     if len(sys.argv) != 2:
#         print("Usage: python tools/run_full_extraction.py <project>")
#         sys.exit(1)

#     project = sys.argv[1]
#     meta = parse_project_path(project)

#     print("=" * 60)
#     print("📦 FULL DOCUMENTATION EXTRACTION")
#     print(f"🧩 Cluster     : {meta['cluster'] or 'none'}")
#     print(f"📦 Subproject  : {meta['project_id']}")
#     print(f"📁 Path        : {meta['project_path']}")
#     print("=" * 60)

#     for name, script in PIPELINE:
#         run_step(name, script, project)

#     print("\n" + "=" * 60)
#     print(f"✅ All documentation extracted successfully for '{meta['project_id']}'")
#     print("=" * 60)


# if __name__ == "__main__":
#     main()


# def run_step(step_name: str, script: str, project: str):
#     script_path = TOOLS_DIR / script

#     if not script_path.exists():
#         raise FileNotFoundError(f"❌ Missing tool: {script}")

#     print(f"\n▶ {step_name}")
#     print(f"   Running: python {script} {project}")

#     result = subprocess.run(
#         [sys.executable, str(script_path), project],
#         capture_output=True,
#         text=True
#     )

#     if result.returncode != 0:
#         print(result.stdout)
#         print(result.stderr)
#         raise RuntimeError(f"❌ Step failed: {step_name}")

#     if result.stdout.strip():
#         print(result.stdout.strip())


# # -------------------------------------------------------
# # Main
# # -------------------------------------------------------
# def main():
#     if len(sys.argv) != 2:
#         print("Usage: python tools/run_full_extraction.py <project_name>")
#         sys.exit(1)

#     project = sys.argv[1]

#     print("=" * 60)
#     print(f"📦 FULL DOCUMENTATION EXTRACTION")
#     print(f"📁 Project: {project}")
#     print("=" * 60)

#     for step_name, script in PIPELINE:
#         run_step(step_name, script, project)

#     print("\n" + "=" * 60)
#     print(f"✅ All documentation extracted successfully for '{project}'")
#     print("=" * 60)


# if __name__ == "__main__":
#     main()

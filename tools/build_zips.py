"""Build the upload files in dist/: ce.zip (folder inside) and ce-copilot.zip (SKILL.md at the root)."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins" / "edge-coach" / "skills" / "ce"
DIST = ROOT / "dist"

DIST.mkdir(exist_ok=True)
for name, prefix in (("ce.zip", "ce/"), ("ce-copilot.zip", "")):
    with ZipFile(DIST / name, "w", ZIP_DEFLATED) as z:
        for f in sorted(SKILL.rglob("*")):
            if f.is_file():
                z.write(f, prefix + f.relative_to(SKILL).as_posix())
    print(DIST / name)

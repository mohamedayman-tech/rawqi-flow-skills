#!/usr/bin/env python3
"""Validate Rawqi Flow Skills structure without external dependencies."""
from pathlib import Path
import re, sys
ROOT = Path(__file__).resolve().parents[1]
errors = []
for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{skill}: missing YAML frontmatter")
        continue
    fm = text.split("---", 2)[1]
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or name.group(1).strip() != skill.parent.name:
        errors.append(f"{skill}: name must match folder")
    if not desc or len(desc.group(1).strip()) < 80:
        errors.append(f"{skill}: description is too short")
for md in ROOT.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = (md.parent / target.split("#")[0]).resolve()
        if target.split("#")[0] and not path.exists():
            errors.append(f"{md.relative_to(ROOT)}: broken link {target}")
if errors:
    print("\n".join(errors)); sys.exit(1)
print(f"OK: {len(list((ROOT/'skills').glob('*/SKILL.md')))} skills, links valid")

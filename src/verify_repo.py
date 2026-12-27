#!/usr/bin/env python3
"""Audit repository integrity: checksums, citations, and figure references."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Required layout
    required_paths = [
        "README.md",
        "data/raw/manifest.json",
        "data/processed",
        "literature/references.bib",
        "literature/sources.md",
        "src/fetch_literature.py",
        "src/fetch_data.py",
        "src/analyze_data.py",
        "outputs/metrics.json",
        "outputs/figures",
        "paper/template.md",
        "paper/draft.md",
        "paper/limitations.md",
    ]
    for rel in required_paths:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required path: {rel}")

    # 2. Verify raw manifest SHA-256 checksums
    manifest_path = ROOT / "data/raw/manifest.json"
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        for entry in manifest.get("files", []):
            p = ROOT / entry["path"]
            if not p.exists():
                errors.append(f"Manifest file missing on disk: {entry['path']}")
                continue
            actual = sha256_file(p)
            if actual != entry["sha256"]:
                errors.append(f"SHA-256 mismatch for {entry['path']}: expected {entry['sha256']}, got {actual}")
        if manifest.get("errors"):
            warnings.append(f"Manifest logged {len(manifest['errors'])} download warning(s)/error(s); ensure documented in limitations.md")

    # 3. Verify BibTeX citation keys referenced in paper/draft.md
    bib_path = ROOT / "literature/references.bib"
    draft_path = ROOT / "paper/draft.md"
    if bib_path.exists() and draft_path.exists():
        bib_text = bib_path.read_text(encoding="utf-8")
        bib_keys = set(re.findall(r"@\w+\{([^,\s]+),", bib_text))
        draft_text = draft_path.read_text(encoding="utf-8")

        cited_keys = set(re.findall(r"\[@([a-zA-Z0-9_]+)\]", draft_text))
        cited_keys.update(re.findall(r"\\cite\{([a-zA-Z0-9_]+)\}", draft_text))
        # Also detect `[@a; @b]` style
        for grp in re.findall(r"\[([^\]]*@[^\]]+)\]", draft_text):
            cited_keys.update(re.findall(r"@([a-zA-Z0-9_]+)", grp))

        missing_keys = sorted(cited_keys - bib_keys)
        if missing_keys:
            errors.append(f"Citation keys in draft missing from references.bib: {missing_keys}")
        print(f"Citations verified: {len(cited_keys)} cited / {len(bib_keys)} available in references.bib")

        # 4. Verify figure paths referenced in draft.md
        img_refs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", draft_text)
        for img_ref in img_refs:
            # Resolve relative to paper/
            resolved = (draft_path.parent / img_ref).resolve()
            if not resolved.exists():
                errors.append(f"Missing figure referenced in draft.md: {img_ref} -> {resolved}")
        print(f"Figures verified: {len(img_refs)} embedded references checked")

    if warnings:
        print("\nWARNINGS:")
        for w in warnings:
            print(f"  - {w}")

    if errors:
        print("\nERRORS:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print("\nVERIFICATION PASSED: all required files, checksums, citations, and figures are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

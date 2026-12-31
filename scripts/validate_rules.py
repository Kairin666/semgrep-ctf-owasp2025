"""Zero-dependency validator for Semgrep rulepack metadata and fixtures."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RULES_DIR = ROOT / "rules"
ID_RE = re.compile(r"^\s*-\s*id:\s*([a-z0-9-]+)\s*$")
OWASP_RE = re.compile(r'^\s*owasp:\s*"?(A\d{2}:2025)"?\s*$')
CWE_RE = re.compile(r'^\s*cwe:\s*"?(CWE-\d+)"?\s*$')


def main() -> int:
    files = sorted(RULES_DIR.glob("*.yml"))
    if not files:
        print("FAIL: No rule YAML files found.")
        return 1
    ids: list[str] = []
    errors: list[str] = []
    for f in files:
        text = f.read_text(encoding="utf-8")
        if not text.startswith("rules:"):
            errors.append(f"{f.name}: must begin with `rules:`")
        file_ids = []
        owasp_hits = 0
        cwe_hits = 0
        for line in text.splitlines():
            m_id = ID_RE.match(line)
            if m_id:
                file_ids.append(m_id.group(1))
            if OWASP_RE.match(line):
                owasp_hits += 1
            if CWE_RE.match(line):
                cwe_hits += 1
        if not file_ids:
            errors.append(f"{f.name}: no rules declared")
        if owasp_hits < len(file_ids):
            errors.append(f"{f.name}: missing owasp metadata ({owasp_hits}/{len(file_ids)})")
        if cwe_hits < len(file_ids):
            errors.append(f"{f.name}: missing cwe metadata ({cwe_hits}/{len(file_ids)})")
        ids.extend(file_ids)
    if len(ids) != len(set(ids)):
        errors.append("Duplicate rule IDs found across rule files.")
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print(f"OK: validated {len(ids)} OWASP 2025 rules across {len(files)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

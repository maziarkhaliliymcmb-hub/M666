#!/usr/bin/env python3
"""Repository-specific documentation consistency guard (stdlib only)."""
from pathlib import Path
import re, subprocess, sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["README.md", "M666_SPEC.md", "docs/integration-contract.md", "docs/database-first-governance.md"]
CODE_PREFIXES = ("app/", "m666/", "db/migrations/", "schemas/")
DOC_PREFIXES = ("README.md", "M666_SPEC.md", "docs/")

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).splitlines()

missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
if missing:
    raise SystemExit("Missing required documentation: " + ", ".join(missing))
base, head = sys.argv[1:3]
changed = set(git("diff", "--name-only", f"{base}...{head}"))
if not changed:
    changed = set(git("diff-tree", "--no-commit-id", "--name-only", "-r", head))
broken = []
link_re = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
for doc in REQUIRED:
    for target in link_re.findall((ROOT / doc).read_text(encoding="utf-8")):
        target = target.strip().split()[0].strip("<>")
        if not target or target.startswith(("#", "http://", "https://", "mailto:", "data:")):
            continue
        path = target.split("#", 1)[0]
        if path and not (ROOT / doc).parent.joinpath(path).resolve().exists():
            broken.append(f"{doc} -> {target}")
if broken:
    raise SystemExit("Broken local documentation links: " + "; ".join(broken))
code_changed = [p for p in changed if p.startswith(CODE_PREFIXES)]
if code_changed and not any(p.startswith(DOC_PREFIXES) for p in changed):
    raise SystemExit("Implementation/schema/migration changes require a documentation update: " + ", ".join(sorted(code_changed)))
print(f"Documentation consistency passed: {len(REQUIRED)} required documents, local links valid, {len(changed)} changed paths inspected.")

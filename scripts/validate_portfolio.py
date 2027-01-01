#!/usr/bin/env python3
"""Validate the top-level SOC portfolio bundle and its internal links."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re

ROOT = Path(__file__).resolve().parents[1]
LAB = ROOT / "projects" / "splunk-soc-lab"


def fail(message):
    print(f"FAIL: {message}")
    raise SystemExit(1)


required = [
    ROOT / "README.md",
    ROOT / "LICENSE.md",
    ROOT / "docs" / "PROJECT-CATALOG.md",
    ROOT / "docs" / "SPLUNK-LAB-VALIDATION.md",
    ROOT / "docs" / "PERSONAL-PROJECTS.md",
    ROOT / "docs" / "ANALYST-WORKFLOW.md",
    ROOT / "docs" / "INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md",
    ROOT / "docs" / "CASE-NOTE-TEMPLATE.md",
    ROOT / "docs" / "COMMON-SPLUNK-MISTAKES.md",
    ROOT / "docs" / "SPLUNK-WAZUH-CROSSWALK.md",
    
    LAB / "README.md",
    LAB / "tests" / "verify_lab.py",
    LAB / "tests" / "verify_v2.py",
]
for path in required:
    if not path.exists():
        fail(f"missing required file: {path.relative_to(ROOT)}")

if (ROOT / "LICENSE").exists() or (LAB / "LICENSE").exists():
    fail("obsolete standalone LICENSE file should not remain in this permission-updated bundle")

permission_text = (ROOT / "LICENSE.md").read_text(encoding="utf-8")
if "Permission provider:" not in permission_text or "Permission recipient:" not in permission_text or "without restrictions" not in permission_text:
    fail("written permission record is incomplete")

datasets = list((LAB / "data").glob("*.json"))
dashboards = list((LAB / "xml").glob("*.xml"))
if len(datasets) != 19:
    fail(f"expected 19 JSON datasets, found {len(datasets)}")
if len(dashboards) != 21:
    fail(f"expected 21 dashboard XML files, found {len(dashboards)}")

record_count = 0
for path in datasets:
    with path.open(encoding="utf-8-sig") as stream:
        record_count += sum(1 for line in stream if line.strip())
if record_count != 107700:
    fail(f"expected 107,700 dataset records, found {record_count}")

md_files = list(ROOT.rglob("*.md"))
checked_links = 0
missing = []
for md in md_files:
    content = md.read_text(encoding="utf-8", errors="replace")
    refs = [m.group(1).strip() for m in re.finditer(r"\]\(([^)]+)\)", content)]
    refs += [m.group(1).strip() for m in re.finditer(r'(?:src|href)="([^"]+)"', content)]
    for href in refs:
        href = href.split()[0].strip("<>")
        parsed = urlsplit(href)
        if parsed.scheme or href.startswith("#") or not parsed.path:
            continue
        target_path = unquote(parsed.path)
        target = (md.parent / target_path).resolve()
        try:
            target.relative_to(ROOT.resolve())
        except ValueError:
            missing.append((md.relative_to(ROOT), href, "path escapes repository"))
            continue
        checked_links += 1
        if not target.exists():
            missing.append((md.relative_to(ROOT), href, "target does not exist"))

if missing:
    for source, href, reason in missing[:100]:
        print(f"MISSING: {source} -> {href} ({reason})")
    fail(f"{len(missing)} local link(s) are broken")

print("Portfolio validation passed.")
print(f"- Markdown files scanned: {len(md_files)}")
print(f"- Local file/image links checked: {checked_links}")
print(f"- Dashboard XML files: {len(dashboards)}")
print(f"- Synthetic dataset files: {len(datasets)} ({record_count:,} records)")
print("- Single LICENSE.md written-permission record: present")

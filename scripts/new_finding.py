#!/usr/bin/env python3
"""Create a finding file from the template and add it to the tracker.

Usage:
    new_finding.py --title "IDOR in /api/orders allows reading other users' orders" \
        --area api --vector "CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N" \
        --cwe 639 --owasp "A01:2025 / API1:2023" --found-by Manual
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

from cvss31 import score_vector

TRACKER_HEADER = ["id", "title", "area", "cvss_vector", "cwe", "owasp", "found_by", "status", "retest"]
ID_PATTERN = re.compile(r"VAPT-(\d{3})")


def slugify(title: str, max_len: int = 50) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    return slug[:max_len].rstrip("-") or "finding"


def next_id(root: Path) -> str:
    numbers = [0]
    findings = root / "findings"
    if findings.is_dir():
        numbers += [int(m.group(1)) for p in findings.glob("VAPT-*.md") if (m := ID_PATTERN.match(p.name))]
    tracker = root / "findings-tracker.csv"
    if tracker.is_file():
        with tracker.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if m := ID_PATTERN.fullmatch((row.get("id") or "").strip()):
                    numbers.append(int(m.group(1)))
    return f"VAPT-{max(numbers) + 1:03d}"


def create_finding(root: Path, title: str, area: str = "", vector: str = "", cwe: str = "",
                   owasp: str = "", found_by: str = "Manual") -> Path:
    template = (root / "templates" / "finding-template.md").read_text(encoding="utf-8")
    fid = next_id(root)

    text = template.replace("# VAPT-NNN: <Flaw> in <component> allows <impact>", f"# {fid}: {title}")
    text = text.replace("VAPT-NNN", fid)
    if vector:
        score, rating = score_vector(vector)
        text = text.replace("`CVSS:3.1/AV:_/AC:_/PR:_/UI:_/S:_/C:_/I:_/A:_` = score", f"`{vector}` = {score:.1f}")
        text = text.replace("Critical / High / Medium / Low", rating, 1)
    if cwe:
        text = text.replace("CWE-___", f"CWE-{cwe.removeprefix('CWE-')}")
    if owasp:
        text = text.replace("A0_:2025 / API_:2023 / M_:2024", owasp)
    text = text.replace("Manual / Scanner / Both", found_by)

    findings_dir = root / "findings"
    findings_dir.mkdir(exist_ok=True)
    path = findings_dir / f"{fid}-{slugify(title)}.md"
    path.write_text(text, encoding="utf-8")

    tracker = root / "findings-tracker.csv"
    new_file = not tracker.exists() or tracker.stat().st_size == 0
    with tracker.open("a", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        if new_file:
            writer.writerow(TRACKER_HEADER)
        writer.writerow([fid, title, area, vector, cwe.removeprefix("CWE-"), owasp, found_by, "Open", ""])
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create a finding from the template and register it in the tracker")
    parser.add_argument("--title", required=True)
    parser.add_argument("--area", default="", help="web, api, cloud, android, network")
    parser.add_argument("--vector", default="", help="CVSS 3.1 base vector")
    parser.add_argument("--cwe", default="", help="CWE number, for example 639")
    parser.add_argument("--owasp", default="", help="OWASP mapping text")
    parser.add_argument("--found-by", default="Manual", choices=["Manual", "Scanner", "Both"])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args(argv)
    try:
        path = create_finding(args.root, args.title, args.area, args.vector, args.cwe, args.owasp, args.found_by)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"created {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

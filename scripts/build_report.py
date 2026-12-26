#!/usr/bin/env python3
"""Build a Markdown findings summary from findings-tracker.csv.

Columns: id,title,area,cvss_vector,cwe,owasp,found_by,status,retest
Scores come from the CVSS vector, so the tracker never holds a stale number.

Usage:
    build_report.py findings-tracker.csv -o report/summary.md
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List

from cvss31 import score_vector

REQUIRED_COLUMNS = ["id", "title", "area", "cvss_vector", "cwe", "owasp", "found_by", "status", "retest"]
SEVERITY_ORDER = ["Critical", "High", "Medium", "Low", "None", "Unscored"]
RETEST_ORDER = ["Resolved", "Partially resolved", "Not resolved", "Mitigated only", "Not retested"]


def load_rows(path: Path) -> List[Dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"tracker is missing columns: {', '.join(missing)}")
        rows = [{k: (v or "").strip() for k, v in row.items()} for row in reader]
    seen = set()
    for row in rows:
        if row["id"] in seen:
            raise ValueError(f"duplicate finding id {row['id']}")
        seen.add(row["id"])
    return rows


def enrich(rows: List[Dict[str, str]]) -> List[Dict[str, object]]:
    enriched: List[Dict[str, object]] = []
    for row in rows:
        item: Dict[str, object] = dict(row)
        if row["cvss_vector"]:
            score, rating = score_vector(row["cvss_vector"])
            item["score"], item["severity"] = score, rating
        else:
            item["score"], item["severity"] = None, "Unscored"
        item["retest"] = row["retest"] or "Not retested"
        enriched.append(item)
    enriched.sort(key=lambda r: (-(r["score"] if r["score"] is not None else -1), str(r["id"])))
    return enriched


def _count_table(title: str, counter: Counter, order: List[str] | None = None) -> List[str]:
    keys = [k for k in (order or []) if counter.get(k)] + sorted(k for k in counter if not order or k not in order)
    lines = [f"### {title}", "", "| Value | Count |", "| --- | --- |"]
    lines += [f"| {k} | {counter[k]} |" for k in keys]
    lines += [f"| **Total** | **{sum(counter.values())}** |", ""]
    return lines


def render_markdown(rows: List[Dict[str, object]], title: str = "Findings Summary") -> str:
    lines = [f"# {title}", ""]
    if not rows:
        return "\n".join(lines + ["No findings recorded yet.", ""])

    lines += _count_table("By severity", Counter(str(r["severity"]) for r in rows), SEVERITY_ORDER)
    lines += _count_table("By area", Counter(str(r["area"]) or "unspecified" for r in rows))
    lines += _count_table("By discovery method", Counter(str(r["found_by"]) or "unspecified" for r in rows))
    lines += _count_table("Retest status", Counter(str(r["retest"]) for r in rows), RETEST_ORDER)

    lines += ["### All findings (highest score first)", "",
              "| ID | Title | Area | CVSS | Severity | CWE | OWASP | Found by | Retest |",
              "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in rows:
        score = f"{r['score']:.1f}" if r["score"] is not None else "n/a"
        lines.append(
            f"| {r['id']} | {r['title']} | {r['area']} | {score} | {r['severity']} | "
            f"{r['cwe']} | {r['owasp']} | {r['found_by']} | {r['retest']} |"
        )
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a Markdown summary from the findings tracker CSV")
    parser.add_argument("tracker", type=Path, help="path to findings-tracker.csv")
    parser.add_argument("-o", "--output", type=Path, help="output Markdown file (default: stdout)")
    parser.add_argument("--title", default="Findings Summary")
    args = parser.parse_args(argv)

    try:
        text = render_markdown(enrich(load_rows(args.tracker)), args.title)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
        print(f"wrote {args.output}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())

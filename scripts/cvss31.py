#!/usr/bin/env python3
"""CVSS v3.1 base score calculator.

Examples:
    cvss31.py "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H"
    cvss31.py -f vectors.txt
"""
from __future__ import annotations

import argparse
import math
import sys
from typing import Dict, Iterable

METRIC_VALUES: Dict[str, Dict[str, float]] = {
    "AV": {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.20},
    "AC": {"L": 0.77, "H": 0.44},
    "PR": {"N": 0.85, "L": 0.62, "H": 0.27},  # L and H change when scope is changed
    "UI": {"N": 0.85, "R": 0.62},
    "S": {"U": 0.0, "C": 1.0},
    "C": {"H": 0.56, "L": 0.22, "N": 0.0},
    "I": {"H": 0.56, "L": 0.22, "N": 0.0},
    "A": {"H": 0.56, "L": 0.22, "N": 0.0},
}
PR_CHANGED_SCOPE = {"N": 0.85, "L": 0.68, "H": 0.50}
REQUIRED = ["AV", "AC", "PR", "UI", "S", "C", "I", "A"]


def roundup(value: float) -> float:
    """CVSS 3.1 Roundup: smallest number, to one decimal, >= value (float-safe)."""
    int_input = round(value * 100000)
    if int_input % 10000 == 0:
        return int_input / 100000.0
    return (math.floor(int_input / 10000) + 1) / 10.0


def parse_vector(vector: str) -> Dict[str, str]:
    """Parse a CVSS 3.1 base vector (the 'CVSS:3.1/' prefix is optional)."""
    parts = vector.strip().split("/")
    if parts and parts[0].upper().startswith("CVSS:"):
        version = parts.pop(0).split(":", 1)[1]
        if version != "3.1":
            raise ValueError(f"unsupported CVSS version {version!r}; only 3.1 is supported")
    metrics: Dict[str, str] = {}
    for part in parts:
        if ":" not in part:
            raise ValueError(f"malformed metric {part!r}")
        key, value = part.split(":", 1)
        key, value = key.upper(), value.upper()
        if key not in METRIC_VALUES:
            raise ValueError(f"unknown metric {key!r}")
        if value not in METRIC_VALUES[key]:
            raise ValueError(f"invalid value {value!r} for metric {key}")
        if key in metrics:
            raise ValueError(f"duplicate metric {key}")
        metrics[key] = value
    missing = [m for m in REQUIRED if m not in metrics]
    if missing:
        raise ValueError(f"missing metrics: {', '.join(missing)}")
    return metrics


def base_score(metrics: Dict[str, str]) -> float:
    changed = metrics["S"] == "C"
    pr = (PR_CHANGED_SCOPE if changed else METRIC_VALUES["PR"])[metrics["PR"]]
    iss = 1 - (
        (1 - METRIC_VALUES["C"][metrics["C"]])
        * (1 - METRIC_VALUES["I"][metrics["I"]])
        * (1 - METRIC_VALUES["A"][metrics["A"]])
    )
    if changed:
        impact = 7.52 * (iss - 0.029) - 3.25 * (iss - 0.02) ** 15
    else:
        impact = 6.42 * iss
    exploitability = (
        8.22
        * METRIC_VALUES["AV"][metrics["AV"]]
        * METRIC_VALUES["AC"][metrics["AC"]]
        * pr
        * METRIC_VALUES["UI"][metrics["UI"]]
    )
    if impact <= 0:
        return 0.0
    if changed:
        return roundup(min(1.08 * (impact + exploitability), 10))
    return roundup(min(impact + exploitability, 10))


def severity(score: float) -> str:
    if score == 0:
        return "None"
    if score < 4.0:
        return "Low"
    if score < 7.0:
        return "Medium"
    if score < 9.0:
        return "High"
    return "Critical"


def score_vector(vector: str) -> tuple[float, str]:
    score = base_score(parse_vector(vector))
    return score, severity(score)


def _vectors_from_file(path: str) -> Iterable[str]:
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line and not line.startswith("#"):
                yield line


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CVSS v3.1 base score calculator")
    parser.add_argument("vectors", nargs="*", help="CVSS 3.1 base vectors")
    parser.add_argument("-f", "--file", help="file with one vector per line")
    args = parser.parse_args(argv)

    vectors = list(args.vectors)
    if args.file:
        vectors.extend(_vectors_from_file(args.file))
    if not vectors:
        parser.error("provide at least one vector or --file")

    status = 0
    for vector in vectors:
        try:
            score, rating = score_vector(vector)
        except ValueError as exc:
            print(f"error: {vector}: {exc}", file=sys.stderr)
            status = 2
            continue
        print(f"{score:.1f}\t{rating}\t{vector}")
    return status


if __name__ == "__main__":
    sys.exit(main())

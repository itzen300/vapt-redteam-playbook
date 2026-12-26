#!/usr/bin/env python3
"""Report missing security headers and information-disclosure headers for a list of URLs.

Only run against targets you are authorised to test (lab targets in this repo).

Usage:
    security_headers.py urls.txt -o headers.csv
"""
from __future__ import annotations

import argparse
import csv
import sys
from typing import Iterable, List, Mapping

EXPECTED_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]
DISCLOSURE_HEADERS = ["Server", "X-Powered-By", "X-AspNet-Version"]


def missing_headers(headers: Mapping[str, str], scheme: str = "https") -> List[str]:
    """Return expected security headers absent from a response (case-insensitive).

    Frame protection counts as present if either X-Frame-Options or a CSP frame-ancestors
    directive exists. HSTS is only expected on HTTPS responses.
    """
    present = {k.lower(): v for k, v in headers.items()}
    missing = []
    for name in EXPECTED_HEADERS:
        if name == "Strict-Transport-Security" and scheme != "https":
            continue
        if name.lower() not in present:
            missing.append(name)
    csp = present.get("content-security-policy", "")
    if "x-frame-options" not in present and "frame-ancestors" not in csp.lower():
        missing.append("X-Frame-Options or CSP frame-ancestors")
    return missing


def disclosed_headers(headers: Mapping[str, str]) -> List[str]:
    present = {k.lower(): v for k, v in headers.items()}
    return [f"{name}: {present[name.lower()]}" for name in DISCLOSURE_HEADERS if name.lower() in present]


def read_urls(path: str) -> Iterable[str]:
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line and not line.startswith("#"):
                yield line


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("targets", help="file with one URL per line")
    parser.add_argument("-o", "--out", default="headers.csv")
    parser.add_argument("-t", "--timeout", type=float, default=8.0)
    args = parser.parse_args(argv)

    import requests  # imported lazily so the pure functions can be tested without it

    with open(args.out, "w", newline="", encoding="utf-8") as dst:
        writer = csv.writer(dst)
        writer.writerow(["url", "status", "missing", "disclosed"])
        for url in read_urls(args.targets):
            try:
                response = requests.get(url, timeout=args.timeout, allow_redirects=True)
            except requests.RequestException as exc:
                print(f"[!] {url}: {exc}", file=sys.stderr)
                continue
            scheme = response.url.split(":", 1)[0]
            writer.writerow([url, response.status_code,
                             ";".join(missing_headers(response.headers, scheme)),
                             ";".join(disclosed_headers(response.headers))])
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

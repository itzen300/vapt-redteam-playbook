import csv

import pytest

from build_report import enrich, load_rows, main, render_markdown

HEADER = ["id", "title", "area", "cvss_vector", "cwe", "owasp", "found_by", "status", "retest"]


def write_tracker(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        writer.writerows(rows)


def test_summary_counts_and_order(tmp_path):
    tracker = tmp_path / "t.csv"
    write_tracker(tracker, [
        ["VAPT-001", "XSS", "web", "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N", "79", "A05", "Manual", "Open", "Resolved"],
        ["VAPT-002", "SQLi", "web", "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H", "89", "A05", "Both", "Open", ""],
        ["VAPT-003", "No scoring yet", "api", "", "", "", "Scanner", "Open", ""],
    ])
    rows = enrich(load_rows(tracker))
    assert [r["id"] for r in rows] == ["VAPT-002", "VAPT-001", "VAPT-003"]
    text = render_markdown(rows, "Test")
    assert "| Critical | 1 |" in text
    assert "| Medium | 1 |" in text
    assert "| Unscored | 1 |" in text
    assert "| Not retested | 2 |" in text
    assert "| **Total** | **3** |" in text


def test_empty_tracker(tmp_path):
    tracker = tmp_path / "t.csv"
    write_tracker(tracker, [])
    assert "No findings recorded yet." in render_markdown(enrich(load_rows(tracker)))


def test_missing_columns_and_duplicates(tmp_path):
    bad = tmp_path / "bad.csv"
    bad.write_text("id,title\nVAPT-001,x\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_rows(bad)
    dup = tmp_path / "dup.csv"
    write_tracker(dup, [["VAPT-001", "a", "web", "", "", "", "Manual", "Open", ""]] * 2)
    with pytest.raises(ValueError):
        load_rows(dup)


def test_cli_writes_file(tmp_path, capsys):
    tracker = tmp_path / "t.csv"
    write_tracker(tracker, [["VAPT-001", "XSS", "web", "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N", "79", "A05", "Manual", "Open", ""]])
    out = tmp_path / "out" / "summary.md"
    assert main([str(tracker), "-o", str(out)]) == 0
    assert out.read_text(encoding="utf-8").startswith("# Findings Summary")
    assert main([str(tmp_path / "missing.csv")]) == 2

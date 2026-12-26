import shutil
from pathlib import Path

from new_finding import create_finding, next_id, slugify

REPO = Path(__file__).resolve().parent.parent


def make_root(tmp_path):
    (tmp_path / "templates").mkdir()
    shutil.copy(REPO / "templates" / "finding-template.md", tmp_path / "templates")
    return tmp_path


def test_slugify():
    assert slugify("Reflected XSS in search") == "reflected-xss-in-search"
    long = slugify("IDOR in /api/orders allows reading other users' orders")
    assert long == "idor-in-api-orders-allows-reading-other-users-orde"
    assert len(long) <= 50 and not long.endswith("-")
    assert slugify("!!!") == "finding"


def test_create_and_increment(tmp_path):
    root = make_root(tmp_path)
    assert next_id(root) == "VAPT-001"
    first = create_finding(root, "Reflected XSS in search", "web",
                           "CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N", "79", "A05:2025", "Manual")
    text = first.read_text(encoding="utf-8")
    assert first.name == "VAPT-001-reflected-xss-in-search.md"
    assert text.startswith("# VAPT-001: Reflected XSS in search")
    assert "= 6.1" in text and "CWE-79" in text and "A05:2025" in text
    assert "VAPT-NNN" not in text
    second = create_finding(root, "SQL injection in login", "web")
    assert second.name.startswith("VAPT-002-")
    rows = (root / "findings-tracker.csv").read_text(encoding="utf-8").splitlines()
    assert rows[0].startswith("id,title,area")
    assert len(rows) == 3

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    assert REPORT.exists(), "no /app/report.json found"
    assert REPORT.stat().st_size > 0, "/app/report.json is empty"
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion: /app/report.json is a JSON object with exactly the three required keys."""
    data = _load()
    assert isinstance(data, dict), "report.json must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        "report.json must contain exactly total_requests, unique_ips, top_path"
    )


def test_total_requests():
    """Criterion: total_requests is the count of request lines in the log (6)."""
    data = _load()
    assert data["total_requests"] == 6, f"expected 6, got {data['total_requests']}"


def test_unique_ips():
    """Criterion: unique_ips is the number of distinct client IPs (3)."""
    data = _load()
    assert data["unique_ips"] == 3, f"expected 3, got {data['unique_ips']}"


def test_top_path():
    """Criterion: top_path is the most-requested path, ties broken lexicographically (/index.html)."""
    data = _load()
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data['top_path']!r}"

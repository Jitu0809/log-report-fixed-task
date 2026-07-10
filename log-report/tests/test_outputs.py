import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

def test_report_exists():
    """Criterion 1: the report file exists at /app/report.json."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"

def test_report_is_valid_json():
    """Criterion 2: the report file contains valid JSON."""
    json.loads(REPORT_PATH.read_text())

def test_total_requests():
    """Criterion 3: total_requests matches the number of log lines."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == 6, f"expected 6, got {data.get('total_requests')}"

def test_unique_ips():
    """Criterion 4: unique_ips matches the count of distinct client IPs."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == 3, f"expected 3, got {data.get('unique_ips')}"

def test_top_path():
    """Criterion 5: top_path matches the most frequently requested path."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == "/index.html", f"expected /index.html, got {data.get('top_path')}"
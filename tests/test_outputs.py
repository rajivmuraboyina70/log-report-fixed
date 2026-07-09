import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"

    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_exists():
    """Success criterion 1: The report is written to /app/report.json."""
    assert REPORT_PATH.exists()


def test_report_is_valid_json():
    """Success criterion 2: The report is valid JSON."""
    load_report()


def test_required_fields():
    """Success criterion 3: The report contains the required fields."""
    report = load_report()

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report


def test_report_values():
    """Success criterion 4: The values are computed from the input log."""
    report = load_report()

    # Expected values for the provided access.log
    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"

import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report() -> dict:
    assert REPORT_PATH.is_file(), "/app/report.json was not created"
    try:
        report = json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc
    return report


def test_criterion_1_report_schema() -> None:
    """Success criterion 1: the report is a JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_criterion_2_total_requests() -> None:
    """Success criterion 2: total_requests is the count of non-empty log records."""
    report = load_report()
    assert type(report.get("total_requests")) is int
    assert report["total_requests"] == 6


def test_criterion_3_unique_ips() -> None:
    """Success criterion 3: unique_ips is the count of distinct client IP addresses."""
    report = load_report()
    assert type(report.get("unique_ips")) is int
    assert report["unique_ips"] == 3


def test_criterion_4_top_path() -> None:
    """Success criterion 4: top_path is the most frequently requested path."""
    report = load_report()
    assert isinstance(report.get("top_path"), str)
    assert report["top_path"] == "/index.html"

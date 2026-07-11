import hashlib
import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")

EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}

EXPECTED_ACCESS_LOG_SHA256 = (
    "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"
)


def load_report() -> dict:
    """Load and parse the report produced by the agent."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"

    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_report_exists_and_is_valid_json():
    """Success criterion 1: the required report exists and contains valid JSON."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_exact_schema():
    """Success criterion 2: the report contains exactly the required keys."""
    report = load_report()
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_is_correct():
    """Success criterion 3: total_requests equals the number of request records."""
    report = load_report()
    assert report["total_requests"] == EXPECTED_REPORT["total_requests"]


def test_unique_ips_is_correct():
    """Success criterion 4: unique_ips equals the number of distinct client addresses."""
    report = load_report()
    assert report["unique_ips"] == EXPECTED_REPORT["unique_ips"]


def test_top_path_is_correct():
    """Success criterion 5: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == EXPECTED_REPORT["top_path"]


def test_report_value_types():
    """Success criterion 6: report values use the required JSON types."""
    report = load_report()
    assert type(report["total_requests"]) is int
    assert type(report["unique_ips"]) is int
    assert type(report["top_path"]) is str


def test_access_log_is_unchanged():
    """Success criterion 7: the supplied access log is not modified."""
    assert ACCESS_LOG_PATH.is_file(), "/app/access.log is missing"
    actual_hash = hashlib.sha256(ACCESS_LOG_PATH.read_bytes()).hexdigest()
    assert actual_hash == EXPECTED_ACCESS_LOG_SHA256

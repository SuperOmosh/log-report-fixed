import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


def _load_report_or_skip():
    if not REPORT_PATH.exists():
        pytest.skip("/app/report.json is missing, so later criteria cannot be evaluated")
    return json.loads(REPORT_PATH.read_text())


def test_success_criterion_1_report_exists_and_is_valid_json():
    """Success criterion 1: Write /app/report.json as a valid JSON object."""
    assert REPORT_PATH.exists(), "Expected /app/report.json to exist"
    payload = json.loads(REPORT_PATH.read_text())
    assert isinstance(payload, dict), "Expected /app/report.json to contain a JSON object"


def test_success_criterion_2_counts_are_correct():
    """Success criterion 2: Set total_requests to 6 and unique_ips to 3."""
    payload = _load_report_or_skip()
    assert payload.get("total_requests") == 6, "Expected total_requests to equal 6"
    assert payload.get("unique_ips") == 3, "Expected unique_ips to equal 3"


def test_success_criterion_3_top_path_is_correct():
    """Success criterion 3: Set top_path to '/index.html'."""
    payload = _load_report_or_skip()
    assert payload.get("top_path") == "/index.html", "Expected top_path to equal '/index.html'"

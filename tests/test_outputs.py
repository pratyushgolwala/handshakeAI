"""Correctness tests for the log-report task.

There is exactly one test per success criterion in instruction.md. The expected
values are recomputed from /app/access.log so the tests stay correct if the
sample log is ever changed.
"""

import json
import re
from collections import Counter
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

REQUEST_RE = re.compile(
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS|TRACE|CONNECT) (\S+) '
)


def expected_summary():
    """Recompute the answer straight from the access log."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0] if paths else None,
    }


@pytest.fixture(scope="module")
def report():
    """Load report.json once so the value tests can share it."""
    data = json.loads(REPORT_PATH.read_text())
    return data


def test_report_is_single_json_object():
    """Criterion 1: /app/report.json exists and holds a single JSON object."""
    assert REPORT_PATH.exists(), "report.json was not created at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests(report):
    """Criterion 2: total_requests equals the number of non-empty request lines."""
    assert report.get("total_requests") == expected_summary()["total_requests"]


def test_unique_ips(report):
    """Criterion 3: unique_ips equals the count of distinct client IPs."""
    assert report.get("unique_ips") == expected_summary()["unique_ips"]


def test_top_path(report):
    """Criterion 4: top_path equals the path with the highest request count."""
    assert report.get("top_path") == expected_summary()["top_path"]

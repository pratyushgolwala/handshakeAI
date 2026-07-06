"""Reference solution for the log-report task.

Reads /app/access.log and writes a JSON summary to /app/report.json with:
  - total_requests: number of non-empty request lines
  - unique_ips:     count of distinct client IPs (first field on each line)
  - top_path:       most frequently requested path
"""

import json
import re
from collections import Counter

LOG_PATH = "/app/access.log"
REPORT_PATH = "/app/report.json"

REQUEST_RE = re.compile(
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS|TRACE|CONNECT) (\S+) '
)


def main() -> None:
    paths: Counter[str] = Counter()
    ips: set[str] = set()
    total = 0

    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            match = REQUEST_RE.search(line)
            if match:
                paths[match.group(1)] += 1

    summary = {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0] if paths else None,
    }

    with open(REPORT_PATH, "w") as out:
        json.dump(summary, out)

    print(f"wrote {REPORT_PATH}: {summary}")


if __name__ == "__main__":
    main()

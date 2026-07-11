import json
import re
from collections import Counter
from pathlib import Path


INPUT_PATH = Path("/app/access.log")
OUTPUT_PATH = Path("/app/report.json")

REQUEST_PATTERN = re.compile(
    r'^(?P<ip>\S+)\s+.*?"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(?P<path>\S+)\s+HTTP/\d(?:\.\d)?"'
)


def build_report() -> dict[str, int | str]:
    path_counts: Counter[str] = Counter()
    unique_ips: set[str] = set()
    total_requests = 0

    for raw_line in INPUT_PATH.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        match = REQUEST_PATTERN.search(line)
        if match is None:
            continue

        total_requests += 1
        unique_ips.add(match.group("ip"))
        path_counts[match.group("path")] += 1

    if not path_counts:
        raise ValueError("The access log contains no valid request records.")

    top_path = path_counts.most_common(1)[0][0]

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }


def main() -> None:
    report = build_report()
    OUTPUT_PATH.write_text(
        json.dumps(report, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
from pathlib import Path
from collections import Counter
import json
import re

LOG_PATH = Path("/app/input/deploy_log.txt")

def analyze_log(text: str) -> dict:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    levels = Counter()
    ports = set()
    urls = set()

    for line in lines:
        if "ERROR" in line:
            levels["ERROR"] += 1
        elif "WARN" in line:
            levels["WARN"] += 1
        elif "INFO" in line:
            levels["INFO"] += 1
        else:
            levels["OTHER"] += 1

        ports.update(re.findall(r":(\d{2,5})", line))
        urls.update(re.findall(r"https?://\S+", line))

    return {
        "total_lines": len(lines),
        "levels": dict(levels),
        "ports_found": sorted(ports),
        "urls_found": sorted(urls),
        "healthy": levels["ERROR"] == 0,
    }

def main():
    text = LOG_PATH.read_text(encoding="utf-8")
    report = analyze_log(text)
    print("Deployment Log Analyzer")
    print("=======================")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()

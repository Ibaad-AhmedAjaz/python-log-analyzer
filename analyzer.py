
import re
import json
from collections import Counter
from datetime import datetime


LOG_FILE = "sample.log"
REPORT_FILE = "incident_report.json"


def analyze_logs(file_path):
    severity_counts = Counter()
    error_counts = Counter()
    incidents = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            match = re.search(
                r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
                r"(INFO|WARNING|ERROR) (.+)",
                line
            )

            if not match:
                continue

            timestamp, severity, message = match.groups()

            severity_counts[severity] += 1

            if severity == "ERROR":
                error_counts[message] += 1

                incidents.append({
                    "line": line_number,
                    "timestamp": timestamp,
                    "message": message,
                    "category": categorize_error(message)
                })

    return severity_counts, error_counts, incidents


def categorize_error(message):
    message = message.lower()

    if "database" in message or "connection" in message:
        return "Database Issue"

    if "authentication" in message or "token" in message:
        return "Authentication Issue"

    if "api" in message:
        return "API Integration Issue"

    return "General Application Issue"


def generate_report(severity_counts, error_counts, incidents):
    report = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "total_logs": sum(severity_counts.values()),
        "severity_summary": dict(severity_counts),
        "total_errors": sum(error_counts.values()),
        "recurring_errors": [
            {"message": message, "count": count}
            for message, count in error_counts.most_common()
            if count > 1
        ],
        "incidents": incidents
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report


def main():
    print("\n===== PYTHON LOG ANALYZER =====\n")

    try:
        severity_counts, error_counts, incidents = analyze_logs(LOG_FILE)

        report = generate_report(
            severity_counts,
            error_counts,
            incidents
        )

        print("Log analysis completed successfully!\n")

        print("SEVERITY SUMMARY")
        for severity, count in severity_counts.items():
            print(f"{severity}: {count}")

        print("\nRECURRING ERRORS")
        if report["recurring_errors"]:
            for error in report["recurring_errors"]:
                print(f'{error["message"]} - {error["count"]} occurrences')
        else:
            print("No recurring errors found.")

        print("\nINCIDENT CATEGORIES")
        category_counts = Counter(
            incident["category"] for incident in incidents
        )

        for category, count in category_counts.items():
            print(f"{category}: {count}")

        print(f"\nTotal incidents: {len(incidents)}")
        print(f"JSON report saved as: {REPORT_FILE}")

    except FileNotFoundError:
        print(f"Error: Could not find {LOG_FILE}.")
        print("Make sure the log file is in the project folder.")


if __name__ == "__main__":
    main()

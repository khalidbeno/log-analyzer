import argparse
import time
from analyzer.parser import parse_logs
from analyzer.detector import detect_alerts
from analyzer.storage import save_analysis_report
from datetime import datetime


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze JSON-based scan logs and detect suspicious patterns"
    )
    parser.add_argument("file", help="Path to the JSON log file")
    parser.add_argument(
        "--output",
        default="analysis_report.json",
        help="Output JSON report filename (default: analysis_report.json)"
    )

    args = parser.parse_args()

    start_time = time.time()

    try:
        logs = parse_logs(args.file)
        alerts = detect_alerts(logs)

        report = {
            "source_file": args.file,
            "total_entries": len(logs),
            "total_alerts": len(alerts),
            "alerts": alerts
        }

        print("\n[+] Log Analyzer")
        print(f"[+] Source file: {args.file}")
        print(f"[+] Total log entries: {len(logs)}")
        print(f"[+] Total alerts: {len(alerts)}\n")

        if alerts:
            print("Alerts detected:\n")
            for alert in alerts:
                print(f"- [{alert['severity'].upper()}] {alert['message']}")
        else:
            print("No suspicious patterns detected.")

        save_analysis_report(report, args.output)

        end_time = time.time()
        print(f"\n[+] Report saved to {args.output}")
        print(f"[+] Analysis completed in {end_time - start_time:.2f} seconds")

    except Exception as error:
        print(f"\n[!] Error: {error}")


if __name__ == "__main__":
    main()
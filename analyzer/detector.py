def detect_alerts(logs: list[dict]) -> list[dict]:
    """
    Analyze parsed logs and return a list of alerts with severity levels.
    """
    alerts = []

    if not logs:
        return [{
            "severity": "low",
            "message": "No log entries found."
        }]

    open_ports = [log for log in logs if log.get("status") == "open"]

    if len(open_ports) >= 5:
        alerts.append({
            "severity": "medium",
            "message": f"High number of open ports detected: {len(open_ports)}"
        })

    suspicious_ports = {
        21: ("medium", "FTP service detected"),
        22: ("medium", "SSH service detected"),
        23: ("high", "Telnet service detected"),
        3306: ("high", "MySQL service detected"),
        5432: ("high", "PostgreSQL service detected"),
        6379: ("high", "Redis service detected")
    }

    for log in open_ports:
        port = log.get("port")
        if not isinstance(port, int):
            continue

        banner = str(log.get("banner", "")).strip()
        banner_lower = banner.lower()

        if port in suspicious_ports:
            severity, message = suspicious_ports[port]
            alerts.append({
                "severity": severity,
                "message": f"{message} on port {port}"
            })

        if banner and banner != "No banner":
            if "openssh" in banner_lower:
                alerts.append({
                    "severity": "medium",
                    "message": f"SSH banner identified on port {port}: {banner}"
                })
            elif "apache" in banner_lower:
                alerts.append({
                    "severity": "low",
                    "message": f"Apache service identified on port {port}"
                })
            elif "nginx" in banner_lower:
                alerts.append({
                    "severity": "low",
                    "message": f"Nginx service identified on port {port}"
                })
            elif "mysql" in banner_lower:
                alerts.append({
                    "severity": "high",
                    "message": f"MySQL-related banner identified on port {port}"
                })

    unique_alerts = []
    seen = set()

    for alert in alerts:
        key = (alert["severity"], alert["message"])
        if key not in seen:
            seen.add(key)
            unique_alerts.append(alert)

    severity_order = {"high": 0, "medium": 1, "low": 2}

    return sorted(
        unique_alerts,
        key=lambda x: severity_order.get(x["severity"], 3)
    )
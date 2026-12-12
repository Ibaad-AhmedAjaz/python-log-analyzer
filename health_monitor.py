import time
import requests
from datetime import datetime, timezone

from alert_engine import send_slack_alert, send_email_alert


def check_server(url):
    """Check whether a server endpoint is responding."""

    start_time = time.time()

    try:
        response = requests.get(url, timeout=10)
        response_time = round((time.time() - start_time) * 1000, 2)

        return {
            "status": "UP" if response.ok else "DOWN",
            "status_code": response.status_code,
            "response_time_ms": response_time,
        }

    except requests.RequestException as error:
        return {
            "status": "DOWN",
            "status_code": None,
            "response_time_ms": None,
            "error": str(error),
        }


def send_status_alert(url, status, details):
    """Notify Slack and email when server status changes."""

    timestamp = datetime.now(timezone.utc).isoformat()

    if status == "DOWN":
        message = (
            "🚨 SERVER DOWN ALERT\n"
            f"URL: {url}\n"
            f"Time: {timestamp}\n"
            f"Details: {details}\n"
            "Action: Investigate server availability."
        )
    else:
        message = (
            "✅ SERVER RECOVERED\n"
            f"URL: {url}\n"
            f"Time: {timestamp}\n"
            f"Details: {details}\n"
            "Status: Server is responding again."
        )

    print(send_slack_alert(message))
    print(send_email_alert(message))


def monitor_server(url, interval=60):
    """Monitor a server and alert when its status changes."""

    previous_status = None

    print(f"Starting monitoring for: {url}")
    print(f"Check interval: {interval} seconds")
    print("Press CTRL+C to stop.\n")

    try:
        while True:
            result = check_server(url)
            current_status = result["status"]

            print(
                f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | "
                f"{current_status} | "
                f"HTTP: {result.get('status_code')} | "
                f"Response: {result.get('response_time_ms')} ms"
            )

            # Alert when the server first responds or changes status.
            if previous_status is None:
                if current_status == "DOWN":
                    send_status_alert(url, "DOWN", result)

            elif current_status != previous_status:
                send_status_alert(url, current_status, result)

            previous_status = current_status

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped.")


if __name__ == "__main__":
    target_url = input("Enter the server URL to monitor: ").strip()

    if not target_url.startswith(("http://", "https://")):
        print("Please enter a valid HTTP or HTTPS URL.")
    else:
        monitor_server(target_url)
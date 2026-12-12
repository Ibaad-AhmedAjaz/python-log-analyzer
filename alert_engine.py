
import os
import requests
from datetime import datetime, timezone
from dotenv import load_dotenv

load_dotenv()


def detect_critical_incidents(incidents):
    """Identify incidents that may require immediate attention."""

    critical_keywords = [
        "server unavailable",
        "connection refused",
        "service down",
        "server down",
        "database unavailable",
    ]

    critical_incidents = []

    for incident in incidents:
        message = incident.get("message", "").lower()

        if any(keyword in message for keyword in critical_keywords):
            critical_incidents.append(incident)

    return critical_incidents


def format_alert(incident):
    """Create a standard incident alert message."""

    return (
        "🚨 CRITICAL INCIDENT DETECTED\n"
        f"Time: {datetime.now(timezone.utc).isoformat()}\n"
        f"Error: {incident.get('message', 'Unknown error')}\n"
        "Action: Investigate the affected service."
    )


def send_slack_alert(message):
    """Send an alert to a Slack channel using an incoming webhook."""

    webhook_url = os.getenv("SLACK_WEBHOOK_URL")

    if not webhook_url:
        return "Slack not configured"

    try:
        response = requests.post(
            webhook_url,
            json={"text": message},
            timeout=10,
        )
        response.raise_for_status()
        return "Slack alert sent successfully"

    except requests.RequestException as error:
        return f"Slack alert failed: {error}"


def send_email_alert(message):
    """Send an email alert using SMTP."""

    import smtplib
    from email.message import EmailMessage

    sender = os.getenv("ALERT_EMAIL")
    password = os.getenv("ALERT_EMAIL_PASSWORD")
    recipient = os.getenv("ALERT_RECIPIENT")

    if not all([sender, password, recipient]):
        return "Email not configured"

    email = EmailMessage()
    email["Subject"] = "LogScope - Critical Incident Alert"
    email["From"] = sender
    email["To"] = recipient
    email.set_content(message)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(sender, password)
            smtp.send_message(email)

        return "Email alert sent successfully"

    except Exception as error:
        return f"Email alert failed: {error}"


# Store previously alerted incidents during the current app session.
_alerted_incidents = set()


def dispatch_alerts(incidents):
    """Detect critical incidents and avoid duplicate notifications."""

    critical_incidents = detect_critical_incidents(incidents)

    results = []

    for incident in critical_incidents:
        message_text = incident.get("message", "Unknown error").strip()

        # Create a unique identifier for this incident.
        incident_key = message_text.lower()

        # Skip incidents that have already triggered an alert.
        if incident_key in _alerted_incidents:
            continue

        alert_message = format_alert(incident)

        slack_result = send_slack_alert(alert_message)
        email_result = send_email_alert(alert_message)

        results.append({
            "incident": incident,
            "slack": slack_result,
            "email": email_result,
        })

        # Mark the incident as alerted.
        _alerted_incidents.add(incident_key)

    return results

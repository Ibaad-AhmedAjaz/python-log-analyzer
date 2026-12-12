from alert_engine import send_email_alert

message = """
LOGSCOPE TEST ALERT

This is a test notification from LogScope.

Status: Email integration test
Action: Verify that the notification reaches your inbox.
"""

result = send_email_alert(message)

print(result)
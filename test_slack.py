
from alert_engine import send_slack_alert

message = """
🚨 LOGSCOPE TEST ALERT

This is a test notification from LogScope.

Status: Slack integration test
Action: Verify that the notification reaches the engineering channel.
"""

result = send_slack_alert(message)

print(result)

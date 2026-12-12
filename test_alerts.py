
from alert_engine import detect_critical_incidents, format_alert

# Simulated application log incidents
sample_incidents = [
    {
        "message": "Database connection timeout",
        "category": "database"
    },
    {
        "message": "Server unavailable",
        "category": "general"
    },
    {
        "message": "Authentication token expired",
        "category": "authentication"
    },
    {
        "message": "Database service down",
        "category": "database"
    },
    {
        "message": "Connection refused",
        "category": "connection"
    }
]

critical = detect_critical_incidents(sample_incidents)

print("Total incidents:", len(sample_incidents))
print("Critical incidents detected:", len(critical))

for incident in critical:
    print("\n", format_alert(incident))

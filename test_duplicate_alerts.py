from alert_engine import dispatch_alerts

sample_incidents = [
    {"message": "Server unavailable", "category": "general"},
]

print("First attempt:")
first_result = dispatch_alerts(sample_incidents)
print(first_result)

print("\nSecond attempt:")
second_result = dispatch_alerts(sample_incidents)
print(second_result)
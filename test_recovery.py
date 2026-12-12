import health_monitor

# Simulate a server going DOWN and then recovering.
simulated_results = [
    {
        "status": "DOWN",
        "status_code": 503,
        "response_time_ms": 1000,
    },
    {
        "status": "UP",
        "status_code": 200,
        "response_time_ms": 150,
    },
]


def fake_check_server(url):
    return simulated_results.pop(0)


# Stop the test after two monitoring checks.
sleep_count = 0


def fake_sleep(seconds):
    global sleep_count
    sleep_count += 1

    if sleep_count >= 2:
        raise KeyboardInterrupt


health_monitor.check_server = fake_check_server
health_monitor.time.sleep = fake_sleep

health_monitor.monitor_server("https://example.com")
# LogScope – Application Monitoring & Incident Intelligence

LogScope is a Python-powered application support and incident monitoring tool designed to help technical operations teams analyze application logs, identify recurring errors, monitor HTTP endpoints, and receive automated incident notifications.

## Live Demo

[Open LogScope Dashboard](https://python-log-analyzer.streamlit.app/)

Note: The hosted dashboard demonstrates log analysis. Slack/email alerting and continuous endpoint monitoring require local configuration and execution.

## Overview

LogScope helps technical support and operations teams investigate application issues through structured log analysis and automated health checks.

It combines an interactive Streamlit dashboard, a Python-based incident analysis engine, Slack and email notifications, and an independent HTTP health monitoring script.

## Features

### Log Analysis
- Upload `.log` and `.txt` files.
- Parse INFO, WARNING, and ERROR entries.
- Identify recurring error patterns.
- Categorize incidents into database, authentication, API, and general application issues.
- Visualize log severity and incident categories.
- Filter incidents by category.
- Export structured JSON incident reports.

### Critical Incident Alerting
- Detect critical incidents using configurable error keywords.
- Send Slack notifications through incoming webhooks.
- Send email notifications through Gmail SMTP.
- Prevent duplicate notifications for the same error during the current Python process.

### Server Health Monitoring
- Monitor HTTP and HTTPS endpoints.
- Identify UP and DOWN server states.
- Measure HTTP response times.
- Detect server availability changes.
- Send automated Slack and email notifications when a server goes DOWN or RECOVERED.
- Run continuous monitoring independently of the Streamlit dashboard.

### Dashboard
- System overview and KPI metrics.
- Log severity analytics.
- Incident category charts.
- Recurring error analysis.
- Critical incident identification.
- On-demand server health checks.
- HTTP status and response-time display.
- JSON incident report downloads.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive dashboard |
| Pandas | Incident data handling |
| Regular Expressions | Log parsing |
| Requests | HTTP health checks and Slack webhooks |
| SMTP | Email notifications |
| Python-dotenv | Environment variable management |
| JSON | Structured incident reports |
| Git & GitHub | Version control |

## Project Structure

```text
python-log-analyzer/
│
├── app.py
├── analyzer.py
├── alert_engine.py
├── health_monitor.py
├── sample.log
├── test_alerts.py
├── test_slack.py
├── test_email.py
├── test_duplicate_alerts.py
├── test_recovery.py
├── requirements.txt
├── README.md
└── .gitignore
```

The `.env` file contains private notification credentials and should never be committed to GitHub.

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Ibaad-AhmedAjaz/python-log-analyzer.git
```

### 2. Navigate into the project

```bash
cd python-log-analyzer
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure notifications

Create a `.env` file in the project directory:

```env
SLACK_WEBHOOK_URL=your_slack_webhook_url
ALERT_EMAIL=your_gmail_address
ALERT_EMAIL_PASSWORD=your_gmail_app_password
ALERT_RECIPIENT=recipient_email_address
```

Use a Gmail App Password rather than your regular Gmail password.

### 5. Launch the dashboard

```bash
python -m streamlit run app.py
```

Open the local dashboard at:

```text
http://localhost:8501
```

## Run Continuous Server Monitoring

Run the independent health monitoring script:

```bash
python health_monitor.py
```

Enter an HTTP or HTTPS endpoint when prompted.

The monitor checks the endpoint every 60 seconds and reports its availability and response time.

It sends Slack and email notifications when it detects an initial DOWN state or a change between UP and DOWN.

Press `CTRL + C` to stop monitoring.

## Example Use Cases

### Application Log Investigation

A technical operations team receives application logs containing repeated database connection failures and expired authentication tokens.

LogScope helps the team:
1. Identify recurring error patterns.
2. Categorize incidents.
3. Review affected log entries.
4. Identify critical errors.
5. Generate structured JSON reports.

### Server Availability Monitoring

A monitored application endpoint starts returning HTTP 503 errors.

LogScope:
1. Detects the endpoint as DOWN.
2. Records the HTTP status and response time.
3. Sends Slack and email notifications.
4. Detects when the endpoint becomes available again.
5. Sends a recovery notification.

## Limitations

- Log analysis operates on uploaded or sample files rather than live production log streams.
- Incident categorization and critical error detection use rule-based logic.
- Duplicate-alert protection for log incidents is maintained in memory and resets when the Python process restarts.
- HTTP monitoring checks endpoint availability, not the health of every internal application component.
- Continuous monitoring requires the monitoring script to remain running.
- The project does not automatically remediate incidents.

## Future Enhancements

- Persistent incident history and alert deduplication.
- Configurable alert cooldown periods.
- Advanced log search and date-based filtering.
- Additional log formats and parsing rules.
- Integration with ticketing platforms such as Jira and ServiceNow.
- AI-assisted root cause analysis.
- Monitoring dashboards with historical uptime and availability trends.

## Author

**Ibaad Ahmed Ajaz**

GitHub: [Ibaad-AhmedAjaz](https://github.com/Ibaad-AhmedAjaz)

Project Repository: https://github.com/Ibaad-AhmedAjaz/python-log-analyzer

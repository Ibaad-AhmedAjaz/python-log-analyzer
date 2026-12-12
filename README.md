
# LogScope – Application Monitoring & Incident Intelligence

LogScope is a Python-powered application log analysis dashboard designed to help technical support and operations teams identify recurring errors, investigate incidents, and generate structured reports.

## Live Demo

[Open LogScope Dashboard](https://python-log-analyzer.streamlit.app/)

## Overview

LogScope transforms application log files into an interactive monitoring dashboard. Users can upload log files or explore sample data to understand application errors, warnings, and recurring incident patterns.

## Features

- Interactive application monitoring dashboard.
- Upload `.log` and `.txt` files.
- Detect INFO, WARNING, and ERROR entries.
- Identify recurring error patterns.
- Categorize incidents into database, authentication, API, and general application issues.
- Visualize log severity and incident categories.
- Filter incidents by category.
- Export structured JSON incident reports.
- Built-in demo data for testing.

## Dashboard Preview

The dashboard provides:
- System overview and KPI metrics.
- Log severity analytics.
- Incident category charts.
- Recurring error analysis.
- Searchable incident records and category filtering.
- JSON report downloads.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web dashboard |
| Pandas | Incident data handling |
| Regular Expressions | Log parsing |
| JSON | Structured incident reports |
| Git & GitHub | Version control |

## Project Structure

```text
python-log-analyzer/
│
├── app.py
├── analyzer.py
├── sample.log
├── incident_report.json
├── requirements.txt
├── README.md
└── .gitignore
```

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

### 4. Launch the dashboard

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Example Use Case

A technical operations team receives application logs containing repeated database connection failures and expired authentication tokens.

LogScope helps the team:
1. Identify recurring error patterns.
2. Categorize incidents.
3. Review affected log entries.
4. Generate a structured report for further investigation.

## Limitations

- Analyses uploaded or sample log files rather than live production streams.
- Uses rule-based categorization rather than machine-learning classification.
- Does not automatically resolve incidents or connect to external monitoring systems.

## Future Enhancements

- Advanced log search and date-based filtering.
- Additional log formats and parsing rules.
- HTML and PDF incident reports.
- Integration with ticketing and monitoring platforms.
- Automated incident severity scoring.
- AI-assisted root cause analysis.

## Author

**Ibaad Ahmed Ajaz**

GitHub: [Ibaad-AhmedAjaz](https://github.com/Ibaad-AhmedAjaz)

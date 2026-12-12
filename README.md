
# Python Log Analyzer & Troubleshooting Automation

A lightweight Python-based tool that analyzes application logs, identifies errors and warnings, detects recurring incidents, and generates structured JSON reports.

## Features

- Parses application logs automatically.
- Identifies INFO, WARNING, and ERROR messages.
- Detects recurring errors.
- Categorizes incidents into Database, Authentication, and API issues.
- Generates structured JSON incident reports.
- Displays a summary directly in the terminal.

## Technologies Used

- Python 3
- Regular Expressions (Regex)
- JSON
- Collections (Counter)
- File Handling

## Project Structure

python-log-analyzer/
│
├── analyzer.py
├── sample.log
├── incident_report.json
└── README.md

## How to Run

1. Clone this repository:

   git clone https://github.com/Ibaad-AhmedAjaz/python-log-analyzer.git

2. Open the project directory:

   cd python-log-analyzer

3. Run the analyzer:

   python analyzer.py

No external Python packages are required.

## Sample Output

The analyzer produces a summary containing:

- Total log entries by severity.
- Number of detected errors.
- Recurring error patterns.
- Incident categories.
- Generated JSON incident report.

## Example Use Case

In an application support environment, recurring database connection failures or expired authentication tokens can affect application availability.

This tool helps support teams identify repeated errors and organize incident information for further investigation.

## Future Improvements

- Support multiple log file formats.
- Add date and time-based filtering.
- Generate HTML incident reports.
- Integrate with monitoring and ticketing systems.
- Add automated tests.

## Author

Ibaad Ahmed Ajaz

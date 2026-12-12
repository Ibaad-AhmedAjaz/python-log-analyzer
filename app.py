
import json
import tempfile
from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

from analyzer import analyze_logs, categorize_error
from alert_engine import detect_critical_incidents, format_alert
from health_monitor import check_server


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="LogScope | Incident Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #0b1120;
        color: #e5e7eb;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stMetric"] {
        background-color: #172235;
        border: 1px solid #26364d;
        padding: 18px;
        border-radius: 12px;
    }

    [data-testid="stMetricLabel"] {
        color: #a7b4c8;
    }

    [data-testid="stMetricValue"] {
        color: #ffffff;
    }

    .main-title {
        font-size: 32px;
        font-weight: 750;
        color: #ffffff;
        margin-bottom: 2px;
    }

    .subtitle {
        color: #94a3b8;
        font-size: 14px;
        margin-bottom: 25px;
    }

    .section-title {
        color: #f1f5f9;
        font-size: 19px;
        font-weight: 650;
        margin-top: 18px;
    }

    .status {
        background-color: #153b35;
        color: #6ee7b7;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #26364d;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SAMPLE DATA
# --------------------------------------------------

SAMPLE_FILE = Path(__file__).parent / "sample.log"

def load_sample_logs():
    return SAMPLE_FILE.read_text(encoding="utf-8")


# --------------------------------------------------
# ANALYSIS ENGINE
# --------------------------------------------------

def process_logs(log_text):

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".log",
        encoding="utf-8",
        delete=False
    ) as temp_file:

        temp_file.write(log_text)
        temp_path = temp_file.name

    try:
        severity_counts, error_counts, incidents = analyze_logs(temp_path)
    finally:
        Path(temp_path).unlink(missing_ok=True)

    return severity_counts, error_counts, incidents


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.markdown("## 📊 LogScope")
st.sidebar.caption("Application Monitoring & Incident Intelligence")
st.sidebar.divider()

st.sidebar.markdown("### Data Source")

data_source = st.sidebar.radio(
    "Choose log source",
    ["Demo Logs", "Upload Log File"]
)

if data_source == "Demo Logs":
    log_text = load_sample_logs()
    st.sidebar.success("Demo data loaded")

else:
    uploaded_file = st.sidebar.file_uploader(
        "Upload application log",
        type=["log", "txt"]
    )

    if uploaded_file is None:
        st.info("Upload a .log or .txt file from the sidebar to begin.")
        st.stop()

    log_text = uploaded_file.getvalue().decode(
        "utf-8",
        errors="replace"
    )

st.sidebar.divider()
st.sidebar.caption("LogScope v1.0")
st.sidebar.caption("Python-powered incident analysis")


# --------------------------------------------------
# RUN ANALYSIS
# --------------------------------------------------

severity_counts, error_counts, incidents = process_logs(log_text)

total_logs = sum(severity_counts.values())
total_errors = severity_counts.get("ERROR", 0)
total_warnings = severity_counts.get("WARNING", 0)
total_info = severity_counts.get("INFO", 0)

incident_df = pd.DataFrame(incidents)

if not incident_df.empty:
    incident_df["category"] = incident_df["message"].apply(
        categorize_error
    )


# --------------------------------------------------
# HEADER
# --------------------------------------------------

header_left, header_right = st.columns([4, 1])

with header_left:
    st.markdown(
        '<div class="main-title">Incident Intelligence Dashboard</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Monitor application logs, identify recurring '
        'errors and investigate incidents.</div>',
        unsafe_allow_html=True
    )

with header_right:
    st.markdown(
        '<div style="text-align:right;padding-top:12px;">'
        '<span class="status">● ANALYSIS READY</span></div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# KPI CARDS
# --------------------------------------------------

st.markdown("### System Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Log Entries", total_logs)
col2.metric("Errors Detected", total_errors)
col3.metric("Warnings", total_warnings)
col4.metric("Information Logs", total_info)

st.divider()


# --------------------------------------------------
# CHARTS
# --------------------------------------------------

st.markdown("### Log Analytics")

chart_left, chart_right = st.columns(2)

with chart_left:
    st.markdown("#### Severity Distribution")

    severity_df = pd.DataFrame({
        "Severity": ["ERROR", "WARNING", "INFO"],
        "Count": [total_errors, total_warnings, total_info]
    })

    severity_df = severity_df[severity_df["Count"] > 0]

    if not severity_df.empty:
        st.bar_chart(
            severity_df.set_index("Severity"),
            color="#38bdf8"
        )
    else:
        st.info("No log entries found.")

with chart_right:
    st.markdown("#### Incident Categories")

    if not incident_df.empty:
        category_df = (
            incident_df["category"]
            .value_counts()
            .rename_axis("Category")
            .reset_index(name="Count")
        )

        st.bar_chart(
            category_df.set_index("Category"),
            color="#a78bfa"
        )
    else:
        st.info("No incidents detected.")


# --------------------------------------------------
# RECURRING ERRORS
# --------------------------------------------------

st.divider()
st.markdown("### Recurring Error Patterns")

recurring_errors = [
    {"Error": message, "Occurrences": count}
    for message, count in error_counts.most_common()
]

recurring_df = pd.DataFrame(recurring_errors)

if not recurring_df.empty:
    st.dataframe(
        recurring_df,
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No errors detected.")


# --------------------------------------------------
# CRITICAL INCIDENT ALERTS
# --------------------------------------------------

st.divider()
st.markdown("### 🚨 Critical Incident Alerts")

critical_incidents = detect_critical_incidents(incidents)

if critical_incidents:

    st.error(
        f"{len(critical_incidents)} critical incident(s) detected!"
    )

    for index, incident in enumerate(critical_incidents, start=1):

        with st.expander(
            f"Critical Incident #{index}: {incident['message']}"
        ):
            st.write(format_alert(incident))

else:
    st.success("No critical incidents detected in the current logs.")
# --------------------------------------------------
# SERVER HEALTH MONITOR
# --------------------------------------------------

st.divider()
st.markdown("### 🌐 Server Health Monitor")

server_url = st.text_input(
    "Enter server URL",
    placeholder="https://www.google.com"
)

if st.button("Check Server Health"):

    if not server_url.startswith(("http://", "https://")):
        st.warning("Please enter a valid HTTP or HTTPS URL.")

    else:
        with st.spinner("Checking server availability..."):

            health_result = check_server(server_url)

        status = health_result["status"]

        if status == "UP":
            st.success("Server is UP")

        else:
            st.error("Server is DOWN")

        metric1, metric2 = st.columns(2)

        metric1.metric(
            "HTTP Status Code",
            health_result.get("status_code") or "Unavailable"
        )

        response_time = health_result.get("response_time_ms")

        metric2.metric(
            "Response Time",
            f"{response_time} ms" if response_time is not None else "N/A"
        )

        if health_result.get("error"):
            st.caption(f"Error details: {health_result['error']}")
# --------------------------------------------------
# INCIDENT EXPLORER
# --------------------------------------------------

st.divider()
st.markdown("### Incident Explorer")

if not incident_df.empty:

    filter_options = ["All"] + sorted(
        incident_df["category"].unique().tolist()
    )

    selected_category = st.selectbox(
        "Filter by incident category",
        filter_options
    )

    filtered_df = incident_df.copy()

    if selected_category != "All":
        filtered_df = filtered_df[
            filtered_df["category"] == selected_category
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

else:
    st.success("No incidents available to investigate.")


# --------------------------------------------------
# DOWNLOAD REPORT
# --------------------------------------------------

st.divider()
st.markdown("### Export Incident Report")

report = {
    "application": "LogScope",
    "generated_at": datetime.now().isoformat(timespec="seconds"),
    "total_logs": total_logs,
    "severity_summary": {
        "ERROR": total_errors,
        "WARNING": total_warnings,
        "INFO": total_info
    },
    "total_errors": total_errors,
    "recurring_errors": recurring_errors,
    "incidents": incidents
}

report_json = json.dumps(report, indent=4)

st.download_button(
    label="⬇ Download JSON Incident Report",
    data=report_json,
    file_name="logscope_incident_report.json",
    mime="application/json"
)

st.caption(
    "LogScope analyzes uploaded log entries locally within this application "
    "session. It does not connect to live production systems."
)

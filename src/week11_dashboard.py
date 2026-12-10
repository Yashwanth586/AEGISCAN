"""AEGISCAN Week 11 - Integrated Monitoring Dashboard."""

from pathlib import Path

import pandas as pd
import streamlit as st


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"

CAN_FILE = DATA_DIR / "week11_integrated_can.csv"
DECODED_FILE = DATA_DIR / "week11_decoded_data.csv"
ALERT_FILE = DATA_DIR / "week11_alerts.csv"


st.set_page_config(
    page_title="AEGISCAN | Monitoring Dashboard",
    page_icon="??",
    layout="wide",
)


@st.cache_data
def load_dashboard_data():
    """Load the latest Week 11 integration output files."""

    required_files = [CAN_FILE, DECODED_FILE, ALERT_FILE]

    for file_path in required_files:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Required integration output not found: {file_path}"
            )

    can_data = pd.read_csv(CAN_FILE)
    decoded_data = pd.read_csv(DECODED_FILE)
    alerts = pd.read_csv(ALERT_FILE)

    return can_data, decoded_data, alerts


def show_metric(label, value, help_text=None):
    st.metric(label=label, value=value, help=help_text)


st.title("AEGISCAN")
st.subheader("Automotive Embedded Guardian & Intelligent CAN Security Analytics")
st.caption("Week 11 | Integrated BMS and CAN Cybersecurity Monitoring")

if st.button("Refresh Dashboard"):
    st.cache_data.clear()
    st.rerun()

try:
    can_data, decoded_data, alerts = load_dashboard_data()
except (FileNotFoundError, pd.errors.EmptyDataError) as error:
    st.error(str(error))
    st.info(
        "Run the Week 11 integration module first: "
        "python .\\src\\week11_integration.py"
    )
    st.stop()


# ---------------------------------------------------------------------
# System overview
# ---------------------------------------------------------------------

st.header("1. System Overview")

voltage_values = decoded_data["Voltage_V"].dropna()
current_values = decoded_data["Current_A"].dropna()
temperature_values = decoded_data["Temperature_C"].dropna()
soc_values = decoded_data["SOC_percent"].dropna()
soh_values = decoded_data["SOH_percent"].dropna()

metric_columns = st.columns(5)

with metric_columns[0]:
    show_metric(
        "Pack Voltage",
        f"{voltage_values.iloc[-1]:.1f} V" if not voltage_values.empty else "N/A",
    )

with metric_columns[1]:
    show_metric(
        "Current",
        f"{current_values.iloc[-1]:.1f} A" if not current_values.empty else "N/A",
    )

with metric_columns[2]:
    show_metric(
        "Temperature",
        f"{temperature_values.iloc[-1]:.1f} deg C" if not temperature_values.empty else "N/A",
    )

with metric_columns[3]:
    show_metric(
        "State of Charge",
        f"{soc_values.iloc[-1]:.1f}%" if not soc_values.empty else "N/A",
    )

with metric_columns[4]:
    show_metric(
        "State of Health",
        f"{soh_values.iloc[-1]:.1f}%" if not soh_values.empty else "N/A",
    )


# ---------------------------------------------------------------------
# CAN monitoring
# ---------------------------------------------------------------------

st.header("2. CAN Bus Monitoring")

can_columns = st.columns(3)

with can_columns[0]:
    show_metric("Total CAN Frames", f"{len(can_data):,}")

with can_columns[1]:
    show_metric("Unique CAN IDs", str(can_data["can_id"].nunique()))

with can_columns[2]:
    show_metric("Detected Alerts", str(len(alerts)))

st.subheader("CAN Message Distribution")

message_counts = (
    can_data["can_id"]
    .value_counts()
    .sort_index()
)

st.bar_chart(message_counts)

st.subheader("CAN Traffic Records")
st.dataframe(can_data, width="stretch", hide_index=True)


# ---------------------------------------------------------------------
# Decoded BMS measurements
# ---------------------------------------------------------------------

st.header("3. Decoded BMS Measurements")

signal_options = {
    "Voltage (V)": "Voltage_V",
    "Current (A)": "Current_A",
    "Temperature (deg C)": "Temperature_C",
    "State of Charge (%)": "SOC_percent",
    "State of Health (%)": "SOH_percent",
}

selected_signals = st.multiselect(
    "Select measurements to visualize",
    options=list(signal_options.keys()),
    default=["Voltage (V)", "Current (A)", "Temperature (deg C)"],
)

if selected_signals:
    chart_data = (
        decoded_data.groupby("timestamp")
        .first()
        .sort_index()
    )

    for signal_label in selected_signals:
        column_name = signal_options[signal_label]

        signal_data = chart_data[column_name].dropna()

        if not signal_data.empty:
            st.subheader(signal_label)

            plot_data = signal_data.to_frame(name=signal_label)

            st.line_chart(
                plot_data,
                width="stretch",
                height=250,
            )
        else:
            st.info(f"No data available for {signal_label}.")

st.subheader("Decoded CAN Data")
st.dataframe(decoded_data, width="stretch", hide_index=True)


# ---------------------------------------------------------------------
# Cybersecurity monitoring
# ---------------------------------------------------------------------

st.header("4. Cybersecurity Monitoring")

if alerts.empty:
    st.success("No anomalies detected in the integrated normal-operation stream.")
else:
    alert_columns = st.columns(3)

    with alert_columns[0]:
        show_metric("Total Alerts", str(len(alerts)))

    with alert_columns[1]:
        show_metric("Critical Alerts", str((alerts["severity"] == "CRITICAL").sum()))

    with alert_columns[2]:
        show_metric("High Alerts", str((alerts["severity"] == "HIGH").sum()))

    st.subheader("Alert Severity Distribution")
    st.bar_chart(alerts["severity"].value_counts())

    st.subheader("Detected Anomalies")
    st.dataframe(alerts, width="stretch", hide_index=True)


# ---------------------------------------------------------------------
# System health and QA
# ---------------------------------------------------------------------

st.header("5. System Health and QA")

health_columns = st.columns(3)

with health_columns[0]:
    st.success("Integration output available")

with health_columns[1]:
    st.success("CAN decoding completed")

with health_columns[2]:
    if alerts.empty:
        st.success("No active alerts")
    else:
        st.warning("Security alerts present")

st.info(
    "Regression testing: 61 tests passed in the latest verified test run. "
    "Run the test suite again after making code changes."
)

st.caption(
    "AEGISCAN Week 11 | Simulation-based monitoring prototype. "
    "This dashboard displays generated simulation data, not live vehicle CAN traffic."
)





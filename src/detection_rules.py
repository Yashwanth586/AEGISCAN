
"""
AEGISCAN Week 9 - Detection Rules
Purpose: Define normal CAN behaviour and security thresholds.
"""

# Authorized CAN identifiers
AUTHORIZED_CAN_IDS = {
    "0x180": "battery_measurements",
    "0x200": "battery_status",
    "0x300": "thermal_status",
    "0x400": "bms_health",
}

# Expected CAN message frequency (Hz)
EXPECTED_FREQUENCY_HZ = {
    "0x180": 100.0,
    "0x200": 50.0,
    "0x300": 50.0,
    "0x400": 10.0,
}

# Maximum frequency thresholds (Hz)
MAX_FREQUENCY_HZ = {
    "0x180": 500.0,
    "0x200": 250.0,
    "0x300": 250.0,
    "0x400": 100.0,
}

# Classic CAN payload configuration
EXPECTED_PAYLOAD_LENGTH = 8

# Timing anomaly configuration
TIMING_TOLERANCE = 0.20

# Missing message detection
MISSING_MESSAGE_TIMEOUT_MULTIPLIER = 3

# Battery sensor limits
# Initial demonstration limits; validate against bms_model.py
# BMS-aligned operating limits
SENSOR_LIMITS = {
    "Voltage_V": (300.0, 450.0),
    "Current_A": (-200.0, 200.0),
    "SOC_percent": (0.0, 100.0),
    "SOH_percent": (0.0, 100.0),
    "Temperature_C": (-20.0, 60.0),
}

# Sudden change thresholds
SUDDEN_CHANGE_LIMITS = {
    "Voltage_V": 20.0,
    "Current_A": 100.0,
    "SOC_percent": 10.0,
    "SOH_percent": 5.0,
    "Temperature_C": 15.0,
}

# Alert severity levels
SEVERITY_LEVELS = {
    "UNKNOWN_ID": "HIGH",
    "RATE_ANOMALY": "HIGH",
    "TIMING_ANOMALY": "MEDIUM",
    "PAYLOAD_ANOMALY": "HIGH",
    "SENSOR_RANGE": "CRITICAL",
    "SUDDEN_CHANGE": "HIGH",
    "MISSING_MESSAGE": "HIGH",
    "STALE_MESSAGE": "MEDIUM",
}

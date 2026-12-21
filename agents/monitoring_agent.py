from typing import Any

class MonitoringAgent:
    """Detects abnormal conditions using transparent threshold rules."""

    def analyze(self, sensor: dict[str, Any]) -> dict[str, Any]:
        issues = []
        if sensor["temperature_c"] >= 85:
            issues.append("High temperature")
        if sensor["vibration_mm_s"] >= 7:
            issues.append("High vibration")
        if sensor["pressure_bar"] < 5 or sensor["pressure_bar"] > 10:
            issues.append("Abnormal pressure")

        return {
            "machine_id": sensor["machine_id"],
            "is_abnormal": bool(issues),
            "issues": issues,
            "observed": sensor,
        }
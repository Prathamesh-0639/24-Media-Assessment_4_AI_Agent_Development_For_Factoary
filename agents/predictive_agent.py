from typing import Any

class PredictiveIntelligenceAgent:
    """
    Explainable heuristic risk scoring.
    This is a simulation-based rule engine, not a trained ML model.
    """

    def analyze(self, monitoring_report: dict[str, Any]) -> dict[str, Any]:

        s = monitoring_report["observed"]

        score = 0
        reasons = []
        contributions = {}

        # 1. Temperature risk
        if s["temperature_c"] >= 85:
            temperature_score = min(
                50,
                max(0, int((s["temperature_c"] - 80) * 2))
            )
            score += temperature_score
            contributions["temperature"] = temperature_score
            reasons.append(
                f"High temperature detected: {s['temperature_c']} °C"
            )

        # 2. Vibration risk
        if s["vibration_mm_s"] >= 7:
            vibration_score = min(
                40,
                max(0, int((s["vibration_mm_s"] - 5) * 10))
            )
            score += vibration_score
            contributions["vibration"] = vibration_score
            reasons.append(
                f"High vibration detected: {s['vibration_mm_s']} mm/s"
            )

        # 3. Pressure risk
        if s["pressure_bar"] < 5 or s["pressure_bar"] > 10:
            pressure_score = 20
            score += pressure_score
            contributions["pressure"] = pressure_score
            reasons.append(
                f"Pressure outside configured range: {s['pressure_bar']} bar"
            )

        # 4. Keep score within 0–100
        score = min(100, max(0, score))

        # 5. Risk classification
        if score >= 70:
            level = "HIGH"
        elif score >= 35:
            level = "MEDIUM"
        else:
            level = "LOW"

        return {
            "machine_id": s["machine_id"],
            "risk_score": score,
            "risk_level": level,
            "reasons": reasons or [
                "No configured risk indicators detected"
            ],
            "score_breakdown": contributions,
            "model_type": "transparent rule-based heuristic",
        }
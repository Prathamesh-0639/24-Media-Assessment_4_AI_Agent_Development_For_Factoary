from datetime import datetime, timezone
from agents.monitoring_agent import MonitoringAgent
from agents.predictive_agent import PredictiveIntelligenceAgent
from agents.decision_agent import DecisionMakingAgent
from database.db import save_event

class OrchestrationAgent:
    """Coordinates agents and records the recommendation for human review."""

    def __init__(self):
        self.monitor = MonitoringAgent()
        self.predictor = PredictiveIntelligenceAgent()
        self.decision_maker = DecisionMakingAgent()

    def run_workflow(self, sensor: dict) -> dict:
        monitoring = self.monitor.analyze(sensor)
        prediction = self.predictor.analyze(monitoring)
        decision = self.decision_maker.decide(monitoring, prediction)

        result = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "sensor": sensor,
            "monitoring": monitoring,
            "prediction": prediction,
            "decision": decision,
            "approval_status": "PENDING" if decision["human_approval_required"] else "NOT_REQUIRED",
        }
        save_event(result)
        return result
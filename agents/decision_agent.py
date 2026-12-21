from typing import Any
from agents.nvidia_client import ask_nemotron

class DecisionMakingAgent:
    """
    Combines rule-based decisions with NVIDIA Nemotron analysis.
    Never directly controls machinery.
    """

    def decide(
        self,
        monitoring: dict[str, Any],
        prediction: dict[str, Any]
    ) -> dict[str, Any]:

        # 1. Validate input
        required_keys = ["machine_id", "risk_level", "risk_score"]

        for key in required_keys:
            if key not in prediction:
                raise ValueError(f"Missing prediction field: {key}")

        risk_level = str(prediction["risk_level"]).upper()
        risk_score = prediction["risk_score"]
        issues = monitoring.get("issues", [])

        if risk_level not in ["LOW", "MEDIUM", "HIGH"]:
            raise ValueError("Invalid risk level received")

        # 2. Rule-based safety decision
        if risk_level == "HIGH":
            action = (
                "Request supervisor review; consider controlled "
                "shutdown and maintenance inspection."
            )
            approval = True

        elif risk_level == "MEDIUM":
            action = (
                "Schedule maintenance inspection and increase "
                "monitoring frequency."
            )
            approval = False

        else:
            action = (
                "Continue simulated operation and monitor sensor trends."
            )
            approval = False

        # 3. Prepare Nemotron prompt
        prompt = f"""
        Analyse this simulated factory machine condition.

        Machine ID: {prediction['machine_id']}
        Risk Level: {risk_level}
        Risk Score: {risk_score}/100
        Detected Issues: {issues}

        Existing Rule-Based Recommendation:
        {action}

        Provide:
        1. Possible equipment problems.
        2. Maintenance recommendations.
        3. Priority level.
        4. Safety precautions.

        Use only the supplied information.
        Do not invent sensor readings or failure probabilities.
        Do not instruct automatic machinery control.
        Keep the response concise.
        """

        # 4. Call NVIDIA Nemotron safely
        try:
            ai_analysis = ask_nemotron(prompt)

            if not ai_analysis:
                ai_analysis = "No AI analysis returned."

        except Exception as error:
            ai_analysis = f"AI analysis unavailable: {error}"

        # 5. Return final decision
        return {
            "machine_id": prediction["machine_id"],
            "recommended_action": action,
            "human_approval_required": approval,

            "decision_basis": {
                "risk_level": risk_level,
                "risk_score": risk_score,
                "detected_issues": issues,
            },

            "nvidia_analysis": ai_analysis,
            "ai_provider": "NVIDIA Nemotron",
        }
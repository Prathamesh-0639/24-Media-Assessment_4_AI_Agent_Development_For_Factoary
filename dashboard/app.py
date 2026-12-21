
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
import plotly.express as px
import streamlit as st

from agents.orchestration_agent import OrchestrationAgent
from database.db import get_events
from simulator.factory_simulator import generate_sensor_reading


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="FactoryMind AI",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 FactoryMind AI")
st.caption(
    "NVIDIA-powered multi-agent smart factory prototype | "
    "Simulated data only"
)


# --------------------------------------------------
# INITIALIZE ORCHESTRATOR
# --------------------------------------------------

if "orchestrator" not in st.session_state:
    st.session_state.orchestrator = OrchestrationAgent()


# --------------------------------------------------
# MACHINE AND SCENARIO SELECTION
# --------------------------------------------------

left, right = st.columns(2)

with left:
    machine = st.selectbox(
        "Select machine",
        ["M-01", "M-02", "M-03"]
    )

with right:
    scenario = st.selectbox(
        "Sensor scenario",
        ["Normal operation", "Abnormal / overheating"]
    )


# --------------------------------------------------
# RUN MULTI-AGENT WORKFLOW
# --------------------------------------------------

if st.button("🚀 Run multi-agent workflow", type="primary"):

    sensor = generate_sensor_reading(
        machine,
        abnormal=(scenario != "Normal operation")
    )

    with st.spinner(
        "Agents are analysing machine conditions using NVIDIA Nemotron..."
    ):
        try:
            result = st.session_state.orchestrator.run_workflow(sensor)

            st.session_state.last_result = result

            st.success("Multi-agent workflow completed!")

        except Exception as error:
            st.error(f"Workflow failed: {error}")


# --------------------------------------------------
# DISPLAY LATEST RESULT
# --------------------------------------------------

result = st.session_state.get("last_result")

if result:

    st.divider()

    st.subheader(
        f"Latest result — {result['sensor']['machine_id']}"
    )

    # Analysis timestamp
    st.caption(
        f"Analysis time: {result['timestamp']}"
    )

    sensor = result["sensor"]
    prediction = result["prediction"]
    monitoring = result["monitoring"]
    decision = result["decision"]

    # --------------------------------------------------
    # SENSOR METRICS
    # --------------------------------------------------

    st.subheader("Machine Sensor Readings")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Temperature",
        f"{sensor['temperature_c']} °C"
    )

    c2.metric(
        "Vibration",
        f"{sensor['vibration_mm_s']} mm/s"
    )

    c3.metric(
        "Pressure",
        f"{sensor['pressure_bar']} bar"
    )

    c4.metric(
        "Risk score",
        f"{prediction['risk_score']}/100"
    )

    # --------------------------------------------------
    # RISK STATUS
    # --------------------------------------------------

    st.subheader("Overall Machine Risk")

    risk_level = prediction["risk_level"]

    if risk_level == "HIGH":

        st.error(f"🔴 Risk level: {risk_level}")

    elif risk_level == "MEDIUM":

        st.warning(f"🟠 Risk level: {risk_level}")

    else:

        st.success(f"🟢 Risk level: {risk_level}")

    st.divider()

    # --------------------------------------------------
    # MONITORING AGENT
    # --------------------------------------------------

    st.subheader("1. Monitoring Agent")

    issues = monitoring["issues"]

    if issues:

        st.warning("Abnormal conditions detected:")

        for issue in issues:
            st.write(f"⚠️ {issue}")

    else:

        st.success("No abnormality detected.")

    st.divider()

    # --------------------------------------------------
    # PREDICTIVE INTELLIGENCE AGENT
    # --------------------------------------------------

    st.subheader("2. Predictive Intelligence Agent")

    st.write("**Risk analysis:**")

    for reason in prediction["reasons"]:
        st.write(f"• {reason}")

    st.write(
        f"**Calculated risk score:** "
        f"{prediction['risk_score']}/100"
    )

    # Risk score contribution breakdown
    st.write("**Risk score contribution:**")

    breakdown = prediction.get("score_breakdown", {})

    if breakdown:

        for factor, points in breakdown.items():

            st.write(
                f"- {factor.title()}: +{points} points"
            )

    else:

        st.write("No risk contributions detected.")

    st.caption(
        f"Scoring method: "
        f"{prediction.get('model_type', 'Not specified')}"
    )

    st.divider()

    # --------------------------------------------------
    # NVIDIA NEMOTRON AI ANALYSIS
    # --------------------------------------------------

    st.subheader("3. NVIDIA Nemotron AI Analysis")

    ai_analysis = decision.get("nvidia_analysis")

    if ai_analysis:

        if ai_analysis.startswith("NVIDIA API Error:"):

            st.error("NVIDIA Nemotron API error:")
            st.code(ai_analysis)

        else:

            st.success("Nemotron analysis received successfully.")

            st.markdown(ai_analysis)

    else:

        st.warning(
            "NVIDIA analysis was not included "
            "in the Decision Agent response."
        )

    st.divider()

    # --------------------------------------------------
    # DECISION-MAKING AGENT
    # --------------------------------------------------

    st.subheader("4. Decision-Making Agent")

    st.write(
        "**Recommended action:** "
        + decision["recommended_action"]
    )

    st.write(
        "**AI provider:** "
        + decision.get("ai_provider", "Not specified")
    )

    st.divider()

    # --------------------------------------------------
    # EXECUTION AND ORCHESTRATION AGENT
    # --------------------------------------------------

    st.subheader("5. Execution & Orchestration Agent")

    if decision["human_approval_required"]:

        st.warning(
            "⚠️ Supervisor approval required. "
            "This prototype does not execute a real "
            "machine shutdown."
        )

    else:

        st.info(
            "No critical approval required for "
            "this simulated recommendation."
        )

    approval_status = result["approval_status"]

    st.write(
        f"**Approval status:** {approval_status}"
    )

    if approval_status == "PENDING":

        st.caption(
            "Waiting for supervisor review. "
            "No real machinery action is performed."
        )

    else:

        st.caption(
            "This recommendation does not require "
            "critical approval under the current rules."
        )


# --------------------------------------------------
# EXECUTION HISTORY
# --------------------------------------------------

st.divider()

st.subheader("📊 Agent Execution History")

try:

    events = get_events()

    if events:

        rows = [
            {
                "Time": e["timestamp"][:19].replace("T", " "),
                "Machine": e["sensor"]["machine_id"],
                "Risk": e["prediction"]["risk_level"],
                "Score": e["prediction"]["risk_score"],
                "Approval": e["approval_status"],
            }
            for e in events
        ]

        df = pd.DataFrame(rows)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        # Risk score chart
        st.subheader("Recorded Risk Scores")

        chart_df = df.iloc[::-1].copy()

        st.plotly_chart(
            px.line(
                chart_df,
                x="Time",
                y="Score",
                color="Machine",
                markers=True,
                title="Machine Risk Score History"
            ),
            use_container_width=True
        )

    else:

        st.info(
            "No events yet. Run the workflow "
            "to generate the first event."
        )

except Exception as error:

    st.error(
        f"Unable to load execution history: {error}"
    )


# --------------------------------------------------
# DEBUGGING / AGENT PAYLOAD
# --------------------------------------------------

with st.expander("🔍 View latest agent payload"):

    if result:

        st.json(result)

    else:

        st.write(
            "Run a workflow to see agent-to-agent communication."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "FactoryMind AI | Multi-Agent Smart Factory Prototype | "
    "Powered by NVIDIA Nemotron | Simulated environment only"
)

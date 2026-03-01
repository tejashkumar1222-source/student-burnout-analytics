import streamlit as st
import requests
import matplotlib.pyplot as plt

# -----------------------------
# Risk Score Calculation
# -----------------------------
def calculate_risk(inputs):
    score = (
        inputs[1] * 4 +          # submission delay
        inputs[5] * 6 +          # missed classes
        inputs[6] * 8 +          # late submissions
        inputs[7] * 0.6 +        # activity drop
        inputs[8] * 20 +         # stress
        (100 - inputs[2]) * 0.4  # attendance
    )
    return min(100, int(score))


# -----------------------------
# Final Burnout Level (FIX)
# -----------------------------
def final_burnout_level(score):
    if score < 30:
        return "Low"
    elif score < 60:
        return "Medium"
    else:
        return "High"


# -----------------------------
# Behavioural Triggers
# -----------------------------
def get_triggers(inputs):
    triggers = []

    if inputs[2] < 75:
        triggers.append("Low attendance")
    if inputs[1] > 5:
        triggers.append("Frequent submission delays")
    if inputs[6] > 2:
        triggers.append("Multiple late submissions")
    if inputs[7] > 25:
        triggers.append("Sharp drop in LMS activity")
    if inputs[8] > 0.6:
        triggers.append("High stress indicators")

    if not triggers:
        triggers.append("No major risk behaviours detected")

    return triggers


# -----------------------------
# Intervention Strategy
# -----------------------------
def intervention_strategy(score):
    if score < 30:
        return "✅ Regular monitoring and positive feedback"
    elif score < 60:
        return "⚠ Mentor meeting and workload adjustment"
    else:
        return "🚨 Immediate counseling and academic intervention"


# -----------------------------
# STREAMLIT UI
# -----------------------------
st.set_page_config(page_title="Student Burnout Dashboard", layout="centered")
st.title("🎓 Student Burnout & Dropout Risk Dashboard")

st.markdown("This system detects early burnout risk using behavioural analytics.")

# -----------------------------
# Input Sliders
# -----------------------------
inputs = [
    st.slider("LMS Logins (per week)", 5, 50, 20),
    st.slider("Submission Delay (days)", 0, 10, 2),
    st.slider("Attendance (%)", 60, 100, 85),
    st.slider("Sentiment Score (-1 to +1)", -1.0, 1.0, 0.2),
    st.slider("Activity Variance", 0.0, 1.0, 0.3),
    st.slider("Missed Classes", 0, 10, 1),
    st.slider("Late Submissions", 0, 5, 1),
    st.slider("Weekly Activity Drop (%)", 0, 50, 10),
    st.slider("Stress Index (0–1)", 0.0, 1.0, 0.3)
]

# -----------------------------
# Prediction Button
# -----------------------------
if st.button("🔍 Predict Risk"):

    # API call (kept only for architecture completeness)
    try:
        requests.post(
            "http://127.0.0.1:5000/predict",
            json={"features": inputs}
        )
    except:
        pass

    risk_score = calculate_risk(inputs)
    burnout_level = final_burnout_level(risk_score)
    triggers = get_triggers(inputs)
    action = intervention_strategy(risk_score)

    st.divider()

    # -----------------------------
    # Results
    # -----------------------------
    st.subheader("📊 Prediction Results")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Risk Score", f"{risk_score} / 100")
    with col2:
        st.metric("Burnout Level", burnout_level)

    # -----------------------------
    # Triggers
    # -----------------------------
    st.subheader("⚠ Key Behavioural Triggers")
    for t in triggers:
        st.write("•", t)

    # -----------------------------
    # Intervention
    # -----------------------------
    st.subheader("🛠 Recommended Intervention")
    st.success(action)

    # -----------------------------
    # Visualization
    # -----------------------------
    st.subheader("📈 Risk Visualization")

    fig, ax = plt.subplots()
    ax.bar(["Burnout Risk Score"], [risk_score])
    ax.set_ylim(0, 100)
    ax.set_ylabel("Score")
    st.pyplot(fig)
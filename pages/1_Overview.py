
import streamlit as st

st.set_page_config(
    page_title="Predictive Maintenance",
    page_icon="⚙️",
    layout="wide"
)

# Header
st.title("⚙️ Predictive Maintenance System")
st.caption("Intelligent Machine Failure Monitoring and Prediction")

st.markdown("---")

# Welcome section
st.subheader("Overview Dashboard")
st.write(
    "Monitor machine operating conditions and identify potential "
    "machine failures using a Machine Learning model."
)

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Dataset Size", "10,000", "Records")

with col2:
    st.metric("Input Features", "6", "Machine parameters")

with col3:
    st.metric("Model Accuracy", "95.9%", "Test accuracy")

with col4:
    st.metric("ML Algorithm", "Decision Tree", "Classifier")

st.markdown("---")

# Main sections
left, right = st.columns(2)

with left:
    st.subheader("🟢 System Status")
    st.success("Machine Learning model: Trained")
    st.info("Prediction system: Ready")

with right:
    st.subheader("⚙️ Machine Parameters")
    st.write("The model analyses these six parameters:")

    parameters = [
        "Machine Type",
        "Air Temperature (K)",
        "Process Temperature (K)",
        "Rotational Speed (rpm)",
        "Torque (Nm)",
        "Tool Wear (min)"
    ]

    for parameter in parameters:
        st.write("•", parameter)

st.markdown("---")

# Model information
st.subheader("About the Prediction Model")

st.write(
    "This project uses a Decision Tree Classifier to predict "
    "whether a machine is likely to experience failure based "
    "on its operating parameters."
)

st.warning(
    "Model evaluation note: The failure class has 40% precision "
    "and 67% recall on the reported test set. Predictions should "
    "be treated as decision support, not a guarantee."
)

st.caption("Predictive Maintenance | Machine Learning Project")

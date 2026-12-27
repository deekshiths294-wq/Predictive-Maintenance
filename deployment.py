import streamlit as st

st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="wide"
)

# Main heading
col1, col2 = st.columns([1, 3])

with col1:
    st.image("assets/logo.png", width=220)

with col2:
    st.title("Predictive Maintenance System")
    st.caption("Smart Industrial Machine Monitoring & Failure Prediction")

st.markdown("---")

# Welcome section
st.subheader("Welcome to the Monitoring Dashboard")

st.write(
    """
    This system uses Machine Learning to analyse machine operating
    parameters and predict potential machine failures.

    Explore the pages in the sidebar to monitor the project,
    predict machine failures, and understand model performance.
    """
)

st.markdown("---")

# Dashboard metrics
st.subheader("System Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Dataset Records", "10,000")

with col2:
    st.metric("Input Parameters", "6")

with col3:
    st.metric("Model Accuracy", "95.9%")

with col4:
    st.metric("ML Algorithm", "Decision Tree")

st.markdown("---")

# Navigation information
st.subheader("Application Modules")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📊 Overview")
    st.write(
        "View the system summary, machine parameters "
        "and project information."
    )

    st.markdown("### ⚙️ Machine Prediction")
    st.write(
        "Enter machine operating conditions and predict "
        "possible machine failure."
    )

with col2:
    st.markdown("### 📈 Model Performance")
    st.write(
        "Explore model evaluation metrics, classification "
        "results and confusion matrix."
    )

    st.markdown("### 📘 About Project")
    st.write(
        "Learn about the dataset, technologies, objectives "
        "and machine learning workflow."
    )

st.markdown("---")

# Model information
st.subheader("Model Information")

st.info(
    "The system uses a trained Decision Tree Classifier "
    "to predict normal operation or possible machine failure."
)

st.warning(
    "The model has 40% precision and 67% recall for the "
    "failure class. Predictions should support maintenance "
    "decisions, not replace physical inspections."
)

st.markdown("---")

st.caption("Predictive Maintenance System | Machine Learning Project")
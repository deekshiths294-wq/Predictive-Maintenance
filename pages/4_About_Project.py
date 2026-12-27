
import streamlit as st

st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide"
)

st.title("ℹ️ About Predictive Maintenance")
st.caption("Understanding the project, its objectives and technology.")

st.markdown("---")

st.subheader("Project Overview")

st.write(
    """
    Predictive Maintenance is a machine learning-based application
    designed to predict whether an industrial machine is likely
    to experience a failure based on its operating conditions.

    The application accepts machine parameters and uses a trained
    Decision Tree Classification model to predict possible failure.
    """
)

st.markdown("---")

st.subheader("Project Objectives")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🎯 Main Objectives")
    st.write("- Predict possible machine failures.")
    st.write("- Analyse machine operating conditions.")
    st.write("- Support preventive maintenance decisions.")

with col2:
    st.markdown("### ⚙️ Expected Benefits")
    st.write("- Reduce unexpected machine downtime.")
    st.write("- Support maintenance planning.")
    st.write("- Improve awareness of machine failure risks.")

st.markdown("---")

st.subheader("Dataset Information")

st.write(
    """
    This project uses the AI4I 2020 Predictive Maintenance Dataset
    obtained from Kaggle.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", "10,000")

with col2:
    st.metric("Original Columns", "14")

with col3:
    st.metric("Model Input Features", "6")

st.markdown("### Machine Parameters Used")

parameters = [
    "Machine Type",
    "Air Temperature [K]",
    "Process Temperature [K]",
    "Rotational Speed [rpm]",
    "Torque [Nm]",
    "Tool Wear [min]"
]

for parameter in parameters:
    st.write("•", parameter)

st.markdown("---")

st.subheader("Technology Stack")

technologies = {
    "Programming Language": "Python",
    "Web Framework": "Streamlit",
    "Data Processing": "Pandas",
    "Machine Learning": "Scikit-learn",
    "Data Balancing": "SMOTE",
    "Model Algorithm": "Decision Tree Classifier",
    "Model Storage": "Pickle",
}

for technology, tool in technologies.items():
    st.write(f"**{technology}:** {tool}")

st.markdown("---")

st.subheader("Project Workflow")

st.write(
    """
    1. Collect the predictive maintenance dataset.
    2. Clean and preprocess the data.
    3. Select the relevant machine parameters.
    4. Handle class imbalance using SMOTE.
    5. Train the Decision Tree classification model.
    6. Evaluate model performance.
    7. Save the trained model.
    8. Deploy the model through a Streamlit application.
    """
)

st.markdown("---")

st.subheader("Future Improvements")

st.write(
    """
    - Compare multiple machine learning algorithms.
    - Improve failure detection performance.
    - Add historical prediction records.
    - Introduce machine health monitoring dashboards.
    - Explore real-time sensor data integration.
    """
)

st.markdown("---")

st.caption("Predictive Maintenance System | Machine Learning Project")


import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Model Performance",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Model Performance")
st.caption("Evaluation results of the trained Decision Tree model.")

st.markdown("---")

# Main evaluation metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Accuracy", "95.9%")

with col2:
    st.metric("Failure Precision", "40%")

with col3:
    st.metric("Failure Recall", "67%")

st.markdown("---")

st.subheader("Classification Report")

report = pd.DataFrame({
    "Metric": ["Precision", "Recall", "F1-score", "Support"],
    "Normal (0)": ["0.99", "0.97", "0.98", "1939"],
    "Failure (1)": ["0.40", "0.67", "0.50", "61"]
})

st.dataframe(report, use_container_width=True, hide_index=True)

st.markdown("---")

st.subheader("Confusion Matrix")

matrix = pd.DataFrame(
    [[1877, 62], [20, 41]],
    index=["Actual Normal", "Actual Failure"],
    columns=["Predicted Normal", "Predicted Failure"]
)

st.dataframe(matrix, use_container_width=True)

st.info(
    "The model correctly identified 41 machine failures "
    "and missed 20 failures in the test dataset."
)

st.warning(
    "The failure-class precision is 40%. Some normal machines "
    "may receive false alarms. Predictions should support, "
    "not replace, maintenance inspections."
)

st.markdown("---")
st.caption("Predictive Maintenance | Model Evaluation")

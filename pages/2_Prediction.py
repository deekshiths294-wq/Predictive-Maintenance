
import pickle
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Machine Prediction",
    page_icon="⚙️",
    layout="wide"
)

# Load the trained model
MODEL_PATH = Path(__file__).resolve().parents[1] / "Model" / "model.pkl"

@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as file:
        return pickle.load(file)

try:
    model = load_model()
except Exception as error:
    st.error("Unable to load the trained model.")
    st.exception(error)
    st.stop()

# Page heading
st.title("⚙️ Machine Failure Prediction")
st.caption("Enter machine operating parameters to predict possible failure.")

st.markdown("---")

st.subheader("Machine Operating Parameters")
st.write("Enter the details below and click Predict.")

# Input form
with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:
        air_temperature = st.number_input(
            "Air Temperature [K]",
            min_value=290.0,
            max_value=320.0,
            value=300.0,
            step=0.1
        )

        process_temperature = st.number_input(
            "Process Temperature [K]",
            min_value=290.0,
            max_value=320.0,
            value=310.0,
            step=0.1
        )

        rotational_speed = st.number_input(
            "Rotational Speed [rpm]",
            min_value=1000,
            max_value=3000,
            value=1500,
            step=10
        )

    with col2:
        torque = st.number_input(
            "Torque [Nm]",
            min_value=0.0,
            max_value=100.0,
            value=40.0,
            step=0.5
        )

        tool_wear = st.number_input(
            "Tool Wear [min]",
            min_value=0,
            max_value=300,
            value=100,
            step=1
        )

        machine_type = st.selectbox(
            "Machine Type",
            ["L", "M", "H"]
        )

    submitted = st.form_submit_button(
        "Predict Machine Failure",
        use_container_width=True
    )

# Prediction
if submitted:

    type_map = {"L": 0, "M": 1, "H": 2}

    input_data = pd.DataFrame({
        "Type": [type_map[machine_type]],
        "Air temperature [K]": [air_temperature],
        "Process temperature [K]": [process_temperature],
        "Rotational speed [rpm]": [rotational_speed],
        "Torque [Nm]": [torque],
        "Tool wear [min]": [tool_wear]
    })

    prediction = model.predict(input_data)[0]

    st.markdown("---")
    st.subheader("Prediction Result")

    if prediction == 1:
        st.error(
            "⚠️ Potential Machine Failure Detected. "
            "Maintenance inspection is recommended."
        )
    else:
        st.success(
            "✅ No Machine Failure Predicted. "
            "Continue regular machine monitoring."
        )

    st.subheader("Entered Machine Parameters")
    st.dataframe(
        pd.DataFrame({
            "Parameter": [
                "Machine Type",
                "Air Temperature",
                "Process Temperature",
                "Rotational Speed",
                "Torque",
                "Tool Wear"
            ],
            "Value": [
                machine_type,
                f"{air_temperature} K",
                f"{process_temperature} K",
                f"{rotational_speed} rpm",
                f"{torque} Nm",
                f"{tool_wear} min"
            ]
        }),
        use_container_width=True,
        hide_index=True
    )


import pandas as pd
import streamlit as st
import pickle

# Load trained model
model_path = "Model/model.pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)

# Application title
st.title("Predictive Maintenance System")
st.success("Model loaded successfully!")

st.write("Enter machine details to predict machine failure.")

# Input form
with st.form("input_form"):

    col1, col2 = st.columns(2)

    with col1:
        air_temperature = st.number_input(
            "Air Temperature [K]",
            min_value=290.0,
            max_value=320.0,
            value=300.0
        )

        process_temperature = st.number_input(
            "Process Temperature [K]",
            min_value=290.0,
            max_value=320.0,
            value=310.0
        )

        rotational_speed = st.number_input(
            "Rotational Speed [rpm]",
            min_value=1000,
            max_value=3000,
            value=1500
        )

    with col2:
        torque = st.number_input(
            "Torque [Nm]",
            min_value=0.0,
            max_value=100.0,
            value=40.0
        )

        tool_wear = st.number_input(
            "Tool Wear [min]",
            min_value=0,
            max_value=300,
            value=100
        )

        type_of_machine = st.selectbox(
            "Type of Machine",
            ["L", "M", "H"]
        )

    submitted = st.form_submit_button("Predict")

    if submitted:

        # Convert machine type into numerical value
        type_map = {"L": 0, "M": 1, "H": 2}

        # Prepare input data using training feature names
        df = pd.DataFrame({
            "Type": [type_map[type_of_machine]],
            "Air temperature [K]": [air_temperature],
            "Process temperature [K]": [process_temperature],
            "Rotational speed [rpm]": [rotational_speed],
            "Torque [Nm]": [torque],
            "Tool wear [min]": [tool_wear]
        })

        # Predict machine failure
        prediction = model.predict(df)[0]

        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("Warning! The machine requires maintenance.")
        else:
            st.success("The machine is predicted to operate normally.")

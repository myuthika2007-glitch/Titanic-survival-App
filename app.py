
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢"
)

st.title("🚢 Titanic Survival Predictor")
st.write("Enter passenger details to predict survival.")

@st.cache_resource
def load_model():
    return joblib.load("titanic_model.pkl")

model = load_model()

st.subheader("Passenger Details")

pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["female", "male"])
age = st.number_input("Age", min_value=0.0, max_value=100.0, value=25.0)
sibsp = st.number_input("Siblings/Spouses", min_value=0, max_value=10, value=0)
parch = st.number_input("Parents/Children", min_value=0, max_value=10, value=0)
fare = st.number_input("Fare", min_value=0.0, value=30.0)
embarked = st.selectbox("Embarked", ["S", "C", "Q"])

if st.button("Predict Survival"):
    input_data = pd.DataFrame([{
        "pclass": pclass,
        "sex": sex,
        "age": age,
        "sibsp": sibsp,
        "parch": parch,
        "fare": fare,
        "embarked": embarked
    }])

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("Prediction: Passenger may have survived.")
    else:
        st.error("Prediction: Passenger may not have survived.")

    st.caption("This is a machine learning prediction, not a certainty.")

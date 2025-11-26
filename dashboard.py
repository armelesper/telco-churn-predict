import requests
import streamlit as st

DEV_API = "http://127.0.0.1:8000/predict"
PROD_API = "https://predictingforjay.azurewebsit..."


def fetch_prediction(payload: dict) -> dict:
    """Call the prediction API and return the JSON response"""
    response = requests.post(DEV_API, json=payload, timeout=5)
    response.raise_for_status()
    return response.json()


def fetch_prediction_from_production(params: dict) -> dict:
    """Call the production API and return the response.

    Our serverless function doesnt support JSON in or out
    Plus we need to increase the timeout for cold starts.
    """
    url = PROD_API + "&" + "&".join(f"{k}={v}" for k, v in params.items())
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response

### Streamlit Dashboard for Telco Churn Prediction

st.set_page_config(page_title="Telco Churn Predictor", page_icon="📊")


st.title("Telco Churn Prediction")
st.write("Enter customer details and get a churn prediction.")

left, right = st.columns(2)

tenure = left.slider("Tenure (mths)", min_value=0, max_value=121, step=1, value=30)

monthly = right.slider(
    "Monthly Charges", min_value=0, max_value=200, step=1, value=30
)

techsupport = int(st.checkbox("Tech Support", value=False))

payload = {
    "tenure": int(tenure),
    "monthly": int(monthly),
    "techsupport": int(techsupport),
}

with st.container(border=True):
    try:
        data = fetch_prediction(payload)
        prediction = data.get("prediction")

        st.subheader("Result")
        st.write(f"Model prediction: **{prediction}**")

        st.json(data)

    except requests.RequestException as e:
        st.error(f"Error calling API: {e}")


import requests, pandas as pd, streamlit as st

API = "http://localhost:8000"
EDU = {"Preschool": 1, "1st-4th": 2, "5th-6th": 3, "7th-8th": 4, "9th": 5,
       "10th": 6, "11th": 7, "12th": 8, "HS-grad": 9, "Some-college": 10,
       "Assoc-voc": 11, "Assoc-acdm": 12, "Bachelors": 13, "Masters": 14,
       "Prof-school": 15, "Doctorate": 16}

st.title("Income Predictor")

m = requests.get(f"{API}/metrics").json()
st.subheader(f"Test performance: {m['model']}")
st.write(f"Accuracy: {m['accuracy']:.3f}")
st.write(f"F1: {m['f1']:.3f}")
st.write(f"ROC-AUC: {m['roc_auc']:.3f}")

st.subheader("Top 5 important features")
imp = requests.get(f"{API}/importance").json()
st.bar_chart(pd.Series(imp))

st.subheader("Enter details")
age = st.slider("Age", 17, 90, 35)
edu = st.selectbox("Education", list(EDU), index=12)
workclass = st.selectbox("Workclass", ["Private", "Self-emp-not-inc",
    "Self-emp-inc", "Federal-gov", "Local-gov", "State-gov"])
marital = st.selectbox("Marital status", ["Married-civ-spouse",
    "Never-married", "Divorced", "Separated", "Widowed"])
occ = st.selectbox("Occupation", ["Prof-specialty", "Exec-managerial",
    "Sales", "Craft-repair", "Adm-clerical", "Other-service",
    "Machine-op-inspct", "Transport-moving", "Tech-support"])
rel = st.selectbox("Relationship", ["Husband", "Wife", "Not-in-family",
    "Own-child", "Unmarried", "Other-relative"])
race = st.selectbox("Race", ["White", "Black", "Asian-Pac-Islander",
    "Amer-Indian-Eskimo", "Other"])
sex = st.selectbox("Sex", ["Male", "Female"])
hours = st.slider("Hours per week", 1, 99, 40)
gain = st.number_input("Capital gain", 0, 100000, 0)
loss = st.number_input("Capital loss", 0, 5000, 0)
country = st.selectbox("Country", ["United-States", "Mexico", "Philippines",
    "Germany", "Canada", "India", "England", "China"])

if st.button("Predict"):
    data = {"age": age, "workclass": workclass, "education_num": EDU[edu],
            "marital_status": marital, "occupation": occ, "relationship": rel,
            "race": race, "sex": sex, "capital_gain": gain,
            "capital_loss": loss, "hours_per_week": hours,
            "native_country": country}
    r = requests.post(f"{API}/predict", json=data).json()
    st.success(f"Predicted income: {r['prediction']}")
    if "probability" in r:
        st.write(f"Probability of >50K: {r['probability']:.1%}")

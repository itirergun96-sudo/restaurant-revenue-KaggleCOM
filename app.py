# src/app.py

import streamlit as st
import pandas as pd
import joblib
import os
import numpy as np

# -----------------------
# Load model (src-safe)
# -----------------------
MODEL_PATH = os.path.join(os.path.dirname(__file__), "restaurant_model.pkl")
model = joblib.load(MODEL_PATH)

st.title("🍽️ Restaurant Revenue Predictor")
st.write("Restoran özelliklerini gir → gelir tahmini al")

st.info("Demo amaçlı: sınırlı feature girişi kullanılıyor")

# -----------------------
# User inputs
# -----------------------

p1 = st.slider("Operational Score P1", 0, 10, 4)
p2 = st.slider("Operational Score P2", 0.0, 10.0, 5.0)
p3 = st.slider("Operational Score P3", 0.0, 10.0, 4.0)
age = st.slider("Restaurant Age", 0, 50, 10)

# -----------------------
# Prediction
# -----------------------

if st.button("Predict Revenue"):

    # model 77 feature bekliyor → eksikleri 0 ile doldur
    data = pd.DataFrame(
        np.zeros((1, model.n_features_in_)),
        columns=model.feature_names_in_
    )

    # kullanıcı girişlerini yerleştir
    if "P1" in data.columns:
        data["P1"] = p1
    if "P2" in data.columns:
        data["P2"] = p2
    if "P3" in data.columns:
        data["P3"] = p3
    if "restaurant_age" in data.columns:
        data["restaurant_age"] = age

    pred = model.predict(data)[0]

    st.success(f"Predicted Revenue: ${pred:,.0f}")

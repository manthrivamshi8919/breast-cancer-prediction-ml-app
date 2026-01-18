import streamlit as st
import pickle

# Load trained model
with open("breast_cancer_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("🩺 Breast Cancer Prediction App")

# Input fields (5 features)
feature_1 = st.number_input("Mean Radius", step=0.1)
feature_2 = st.number_input("Mean Texture", step=0.1)
feature_3 = st.number_input("Mean Perimeter", step=0.1)
feature_4 = st.number_input("Mean Area", step=1.0)
feature_5 = st.number_input("Mean Smoothness", step=0.001)

if st.button("Predict"):
    prediction = model.predict([[ 
        feature_1, 
        feature_2, 
        feature_3, 
        feature_4, 
        feature_5 
    ]])

    if prediction[0] == 0:
        st.success("✅ Benign Tumor")
    else:
        st.error("⚠️ Malignant Tumor")

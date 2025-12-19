import streamlit as st
import pandas as pd
import joblib

st.title("Simple Test")
st.write("If you see this, Streamlit is working!")

try:
    model = joblib.load('fake_job_detector.pkl')
    st.success("Model loaded successfully!")
except Exception as e:
    st.error(f"Model loading failed: {e}")
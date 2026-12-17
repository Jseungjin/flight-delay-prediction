import streamlit as st
import joblib

@st.cache_resource
def load_model_and_encoder():

    model = joblib.load("models/final_model.pkl")
    encoder = joblib.load("data/processed/preprocessed/encoder.pkl")

    return model, encoder
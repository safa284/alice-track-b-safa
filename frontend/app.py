import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from utils.api_client import check_health

st.set_page_config(page_title="Predictive Aircraft Maintenance", page_icon="🛫")
st.title("🛫 Predictive Aircraft Maintenance — Track B")

if check_health():
    st.success("Backend connecté (http://127.0.0.1:8000)")
else:
    st.error("Backend injoignable. Vérifie qu'uvicorn tourne bien sur le port 8000.")

st.write(
    "Utilise le menu à gauche pour naviguer vers la page **Prediction** "
    "et tester une prédiction de RUL."
)
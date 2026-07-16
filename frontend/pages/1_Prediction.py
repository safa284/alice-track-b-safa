import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils.api_client import predict

st.set_page_config(page_title="Prediction", page_icon="🔮")
st.title("🔮 Prédiction de RUL")

# Valeurs d'exemple (les mêmes que celles testées dans /docs) pour tester
# rapidement sans devoir tout remplir à la main.
SAMPLE_FEATURES = {
    "op_setting_1": 0.0023, "op_setting_2": 0.0003, "op_setting_3": 100.0,
    "sensor_07": 553.9, "sensor_15": 8.4, "sensor_21": 23.4,
    "sensor_02": 642.1, "sensor_12": 521.7, "sensor_04": 1400.5, "sensor_11": 47.3,
    "sensor_07_rmean": 553.5, "sensor_15_rmean": 8.3, "sensor_21_rmean": 23.2,
    "sensor_02_rmean": 641.8, "sensor_12_rmean": 521.9, "sensor_04_rmean": 1399.8,
    "sensor_11_rmean": 47.1,
    "sensor_07_rstd": 0.4, "sensor_15_rstd": 0.3, "sensor_21_rstd": 0.5,
    "sensor_02_rstd": 0.6, "sensor_12_rstd": 0.4, "sensor_04_rstd": 2.1,
    "sensor_11_rstd": 0.3,
}

engine_id = st.number_input("Engine ID", min_value=1, value=15)
cycle = st.number_input("Cycle", min_value=1, value=120)

st.caption("Pour cette démo, on utilise des valeurs de capteurs d'exemple (mêmes que testées dans /docs).")

if st.button("Prédire", type="primary"):
    ok, result = predict(int(engine_id), int(cycle), SAMPLE_FEATURES)
    if not ok:
        st.error(f"Erreur : {result}")
    else:
        col1, col2 = st.columns(2)
        col1.metric("RUL prédit (cycles)", result["predicted_rul"])
        col2.metric("Niveau de risque", result["risk_level"])
        st.info(result["recommendation"])
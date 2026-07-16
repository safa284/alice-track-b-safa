import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils.api_client import predict
from utils.data_loader import feature_columns, load_sample_engines

st.set_page_config(page_title="Prediction", page_icon="🔮")
st.title("🔮 Prédiction de RUL")

engines_df = load_sample_engines()

if engines_df.empty:
    st.error("Fichier data/sample_test/sample_test_engines.csv introuvable.")
    st.stop()

engine_ids = engines_df["engine_id"].tolist()
selected_id = st.selectbox("Choisis un moteur", engine_ids)

row = engines_df[engines_df["engine_id"] == selected_id].iloc[0]
feat_cols = feature_columns(engines_df)
true_rul = row["true_rul"]

st.caption(f"Cycle enregistré : {int(row['cycle'])} — Vrai RUL connu (calculé depuis les données) : {true_rul}")

with st.expander("Voir les valeurs de capteurs utilisées"):
    st.dataframe(row[feat_cols])

if st.button("Prédire", type="primary"):
    features = {c: float(row[c]) for c in feat_cols}
    ok, result = predict(int(selected_id), int(row["cycle"]), features)

    if not ok:
        st.error(f"Erreur : {result}")
    else:
        col1, col2, col3 = st.columns(3)
        col1.metric("RUL prédit (cycles)", result["predicted_rul"])
        col2.metric("Vrai RUL", true_rul)
        col3.metric("Niveau de risque", result["risk_level"])
        st.info(result["recommendation"])
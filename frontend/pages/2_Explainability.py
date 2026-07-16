import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from utils.api_client import explain

st.set_page_config(page_title="Explainability", page_icon="🧠")
st.title("🧠 Pourquoi le modèle prédit ça")

st.write(
    "Une prédiction sans explication est une boîte noire — un ingénieur de "
    "maintenance n'agira pas sur un chiffre qu'il ne peut pas questionner. "
    "Cette page demande directement au modèle : sur quels capteurs t'es-tu "
    "le plus appuyé ?"
)

ok, result = explain(n=10)
if not ok:
    st.error(result)
    st.stop()

top = result["top_features"]
if top:
    df = pd.DataFrame(top).set_index("feature")
    st.bar_chart(df["importance"])
else:
    st.warning("Ce modèle n'a pas de feature_importances_ intégrée.")

st.caption(f"Méthode : {result['method']}")
st.info(result["note"])

st.divider()
st.markdown(
    """
**Comment lire ce graphique :**

Une barre haute veut dire que le modèle s'est beaucoup appuyé sur ce capteur pendant
l'entraînement — pas qu'il "cause" la panne. Ce qui compte vraiment : est-ce que ces
capteurs ont une histoire physique plausible ? Si `sensor_04` (température sortie
turbine) et `sensor_11` (pression compresseur) dominent, c'est rassurant — ça colle
avec la physique réelle de dégradation d'un moteur. Si un réglage opérationnel ou un
capteur sans lien connu arrivait en tête, ce serait au contraire suspect (signe possible
de fuite de données).
"""
)
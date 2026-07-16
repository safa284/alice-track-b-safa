from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import ExplainResponse, PredictRequest, PredictResponse
from services.prediction import ModelBundle, recommendation, rul_to_risk
from services.explainability import top_feature_importances

app = FastAPI(title="Predictive Aircraft Maintenance API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

bundle = ModelBundle()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    try:
        rul = bundle.predict_rul(request.features)
    except KeyError as e:
        raise HTTPException(status_code=400, detail=str(e))

    risk = rul_to_risk(rul)
    return PredictResponse(
        engine_id=request.engine_id,
        cycle=request.cycle,
        predicted_rul=round(rul, 1),
        risk_level=risk,
        recommendation=recommendation(risk),
    )

@app.get("/explain", response_model=ExplainResponse)
def explain(n: int = 10):
    top = top_feature_importances(bundle.model, bundle.feature_cols, n=n)
    return ExplainResponse(
        top_features=top,
        method="Built-in feature importance (XGBoost)",
        note=(
            "Une barre haute signifie que le modèle s'est beaucoup appuyé sur cette "
            "colonne pendant l'entraînement — pas forcément qu'elle 'cause' la panne. "
            "Le vrai test : est-ce que ces capteurs ont une histoire physique plausible "
            "(voir Session 2, section 9) ?"
        ),
    )

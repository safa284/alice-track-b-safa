from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schemas import PredictRequest, PredictResponse
from services.prediction import ModelBundle, recommendation, rul_to_risk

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
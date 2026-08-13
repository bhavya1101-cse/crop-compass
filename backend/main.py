from fastapi import UploadFile, File
from disease_service import predict_disease
from disease_actions import DISEASE_ACTIONS
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from profitability_service import calculate_profitability, Expenses
from decision_engine import make_decision
from history_service import log_entry, get_history
from market_service import get_market_data, get_market_trend, get_nearby_markets
app = FastAPI(title="CropCompass API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {"status": "CropCompass backend is running"}
@app.post("/analyze-crop")
async def analyze_crop(file: UploadFile = File(...)):
    image_bytes = await file.read()

    disease, confidence = predict_disease(image_bytes)
    info = DISEASE_ACTIONS.get(disease, {})

    return {
        "disease": disease,
        "confidence": round(confidence, 2),
        "symptoms": info.get("symptoms"),
        "action": info.get("action"),
        "treatment_required": info.get("treatment_required"),
        "severity": info.get("severity")
    }
@app.get("/market-data")
def market_data(crop: str, market: str):
    result = get_market_data(crop, market)
    if result is None:
        return {"error": "No data found for this crop/market combination."}
    return result

@app.get("/market-trend")
def market_trend(crop: str, market: str):
    return {"trend": get_market_trend(crop, market)}

@app.get("/nearby-markets")
def nearby_markets(crop: str, market: str):
    return get_nearby_markets(crop, market)
@app.post("/profitability")
def profitability(expenses: Expenses, expected_yield_kg: float, current_price: float):
    return calculate_profitability(expenses, expected_yield_kg, current_price)
@app.get("/decision")
def decision(severity: str, treatment_required: bool, price_trend: str,
             current_price: float, break_even_price: float):
    return make_decision(severity, treatment_required, price_trend, current_price, break_even_price)
@app.get("/decision")
def decision(severity: str, treatment_required: bool, price_trend: str,
             current_price: float, break_even_price: float):
    result = make_decision(severity, treatment_required, price_trend, current_price, break_even_price)
    log_entry({
        "severity": severity,
        "treatment_required": treatment_required,
        "price_trend": price_trend,
        "current_price": current_price,
        "break_even_price": break_even_price,
        "recommendation": result["recommendation"]
    })
    return result
@app.get("/history")
def history():
    return get_history()
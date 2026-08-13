import pandas as pd
import os

CSV_PATH = os.path.join("..", "data", "market_data.csv")
df = pd.read_csv(CSV_PATH, parse_dates=["date"])

def get_market_data(crop: str, market: str):
    subset = df[(df.crop == crop) & (df.market == market)].sort_values("date")
    if subset.empty:
        return None
    current_price = float(subset.iloc[-1]["price"])
    average_price = round(float(subset["price"].mean()), 2)
    return {"current_price": current_price, "average_price": average_price}

def get_market_trend(crop: str, market: str):
    subset = df[(df.crop == crop) & (df.market == market)].sort_values("date")
    if len(subset) < 2:
        return "flat"
    change = subset.iloc[-1]["price"] - subset.iloc[0]["price"]
    if change > 0:
        return "rising"
    elif change < 0:
        return "falling"
    return "flat"

def get_nearby_markets(crop: str, exclude_market: str):
    subset = df[(df.crop == crop) & (df.market != exclude_market)]
    if subset.empty:
        return []
    latest = subset.sort_values("date").groupby("market").last().reset_index()
    return latest[["market", "price"]].to_dict(orient="records")
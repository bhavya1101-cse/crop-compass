def make_decision(severity: str, treatment_required: bool, price_trend: str,
                   current_price: float, break_even_price: float):

    if severity == "high":
        return {
            "recommendation": "PRIORITIZE TREATMENT",
            "reason": "Crop health risk is significant. Follow the recommended treatment before making a selling decision.",
            "factors": {
                "severity": severity,
                "treatment_required": treatment_required,
                "price_trend": price_trend,
                "current_price": current_price,
                "break_even_price": break_even_price
            }
        }

    if treatment_required and current_price < break_even_price and price_trend == "rising":
        return {
            "recommendation": "TREAT + WAIT",
            "reason": f"Your crop needs treatment, and the current price (₹{current_price}) is below "
                      f"your break-even price (₹{break_even_price}). Since the market is trending upward, "
                      f"treat the crop and monitor the market before selling.",
            "factors": {
                "severity": severity,
                "treatment_required": treatment_required,
                "price_trend": price_trend,
                "current_price": current_price,
                "break_even_price": break_even_price
            }
        }

    if treatment_required:
        return {
            "recommendation": "TREAT CROP",
            "reason": f"Your crop needs treatment. Market conditions (₹{current_price}/kg, trend: {price_trend}) "
                      f"don't currently favor selling, so focus on crop health first.",
            "factors": {
                "severity": severity,
                "treatment_required": treatment_required,
                "price_trend": price_trend,
                "current_price": current_price,
                "break_even_price": break_even_price
            }
        }

    if not treatment_required and current_price >= break_even_price:
        return {
            "recommendation": "SELL NOW",
            "reason": f"Your crop is healthy, and the current price (₹{current_price}) covers your "
                      f"break-even price (₹{break_even_price}). This is a good time to sell.",
            "factors": {
                "severity": severity,
                "treatment_required": treatment_required,
                "price_trend": price_trend,
                "current_price": current_price,
                "break_even_price": break_even_price
            }
        }

    if not treatment_required and current_price < break_even_price and price_trend == "rising":
        return {
            "recommendation": "WAIT",
            "reason": f"Your crop is healthy, but the current price (₹{current_price}) is below your "
                      f"break-even price (₹{break_even_price}). Since the trend is rising, holding may lead "
                      f"to a better price if you can safely store your crop.",
            "factors": {
                "severity": severity,
                "treatment_required": treatment_required,
                "price_trend": price_trend,
                "current_price": current_price,
                "break_even_price": break_even_price
            }
        }

    return {
        "recommendation": "SELL PARTIALLY",
        "reason": f"Market signals are mixed for your crop at ₹{current_price}/kg against a break-even "
                  f"of ₹{break_even_price}. Selling part of your stock now while monitoring the rest "
                  f"balances risk.",
        "factors": {
            "severity": severity,
            "treatment_required": treatment_required,
            "price_trend": price_trend,
            "current_price": current_price,
            "break_even_price": break_even_price
        }
    }
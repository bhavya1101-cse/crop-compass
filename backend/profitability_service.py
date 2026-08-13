from pydantic import BaseModel

class Expenses(BaseModel):
    seeds: float = 0
    fertilizer: float = 0
    pesticides: float = 0
    labour: float = 0
    irrigation: float = 0
    transport: float = 0

def calculate_profitability(expenses: Expenses, expected_yield_kg: float, current_price: float):
    total_cost = sum(expenses.dict().values())

    break_even_price = round(total_cost / expected_yield_kg, 2) if expected_yield_kg else 0
    expected_revenue = round(current_price * expected_yield_kg, 2)
    estimated_profit = round(expected_revenue - total_cost, 2)
    profit_margin = round((estimated_profit / expected_revenue) * 100, 2) if expected_revenue else 0

    status = "above_break_even" if current_price >= break_even_price else "below_break_even"

    return {
        "total_cost": round(total_cost, 2),
        "break_even_price": break_even_price,
        "expected_revenue": expected_revenue,
        "estimated_profit": estimated_profit,
        "profit_margin": profit_margin,
        "status": status
    }
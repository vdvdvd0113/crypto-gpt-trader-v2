from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from services.price import fetch_price
from strategies.threshold import threshold_strategy
from strategies.gpt import gpt_advice
from app.simulator import simulate_order
import yaml
import asyncio

with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

app = FastAPI()
templates = Jinja2Templates(directory="web/templates")

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    table = []
    for symbol in config['trade_symbols']:
        price = await fetch_price(symbol)
        price_change = round((price - 100) / 100 * 100, 2)  # 简化模拟
        decision = threshold_strategy(price_change, config)
        gpt_result = gpt_advice(symbol, price_change) if config['gpt_enabled'] else "-"
        if config['simulated_mode'] and decision in ["BUY", "SELL"]:
            simulate_order(symbol, decision, price, 0.01)
        table.append({
            "symbol": symbol,
            "price": price,
            "change": price_change,
            "decision": decision,
            "gpt": gpt_result
        })
    return templates.TemplateResponse("dashboard.html", {"request": request, "rows": table})

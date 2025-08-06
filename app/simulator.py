def simulate_order(symbol, side, price, quantity):
    print(f"[SIMULATED ORDER] {side} {symbol} @ {price} qty {quantity}")
    return {
        "symbol": symbol,
        "side": side,
        "price": price,
        "quantity": quantity,
        "status": "FILLED"
    }
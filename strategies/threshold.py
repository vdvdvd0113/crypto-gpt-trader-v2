def threshold_strategy(price_change, config):
    if price_change <= config['threshold_buy']:
        return "BUY"
    elif price_change >= config['threshold_sell']:
        return "SELL"
    return "HOLD"

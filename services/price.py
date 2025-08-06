import httpx

async def fetch_price(symbol):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
        data = resp.json()
        return float(data['price'])

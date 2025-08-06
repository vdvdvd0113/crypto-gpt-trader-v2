import openai
import os
from dotenv import load_dotenv
load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

def gpt_advice(symbol, price_change):
    prompt = f"当前币种: {symbol}, 价格变化: {price_change}%，请给出买入/卖出/观望建议（50字内）"
    try:
        res = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return res['choices'][0]['message']['content']
    except Exception as e:
        return f"GPT错误: {e}"

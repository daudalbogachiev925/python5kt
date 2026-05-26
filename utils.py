
RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "RUB": 92.50,
    "GBP": 0.79,
    "JPY": 149.30,
    "CNY": 7.19
}

SUPPORTED_CURRENCIES = set(RATES.keys())

def convert_currency(amount: float, from_curr: str, to_curr: str) -> float:
    """Конвертирует сумму через базовую валюту USD"""
    if from_curr not in SUPPORTED_CURRENCIES or to_curr not in SUPPORTED_CURRENCIES:
        raise ValueError("Unsupported currency")
    # Сначала в USD, потом в целевую валюту
    usd_amount = amount / RATES[from_curr]
    return round(usd_amount * RATES[to_curr], 2)
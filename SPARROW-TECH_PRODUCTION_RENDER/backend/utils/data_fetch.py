import requests
def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency":"usd","order":"market_cap_desc","per_page":10,"page":1,"sparkline":"false"}
    r = requests.get(url, params=params, timeout=10)
    return r.json() if r.status_code==200 else []

def get_forex_rates():
    url = "https://api.exchangerate.host/latest?base=USD"
    r = requests.get(url, timeout=10)
    return r.json().get("rates", {}) if r.status_code==200 else {}

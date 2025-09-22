exchange_rates = [
    {
        "ccy": "EUR",
        "base_ccy": "UAH",
        "buy": "48.22000",
        "sale": "49.01961"
    },
    {
        "ccy": "USD",
        "base_ccy": "UAH",
        "buy": "41.10000",
        "sale": "41.66667"
    }
]

def convert_uah(amount: float, currency_code: str):
    # Пошук валюти в exchange_rates
    for rate in exchange_rates:
        if rate["ccy"] == currency_code:
            buy_rate = float(rate["buy"])
            result = amount / buy_rate
            return round(result, 2)

    # Якщо код валюти неправильний
    print("Неправильний код валюти. Використовуйте 'EUR' або 'USD'.")
    return None

uah_amount = 1237
print("1000 грн у EUR =", convert_uah(uah_amount, "EUR"))
print("1000 грн у USD =", convert_uah(uah_amount, "USD"))
print("1000 грн у GBP =", convert_uah(uah_amount, "GBP"))  # неправильний код

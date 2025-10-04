import requests
import time

def get_country_currency_by_letter(letter: str):
    # Attempt to fetch all countries from REST Countries API with retry
    max_retries = 3
    for attempt in range(max_retries):
        try:
            # Use /all endpoint with fields filter to optimize response
            response = requests.get("https://restcountries.com/v3.1/all?fields=name,currencies", timeout=10)
            if response.status_code == 200:
                try:
                    countries = response.json()
                    # Find the first country starting with the given letter (case-insensitive)
                    for country in countries:
                        country_name = country.get("name", {}).get("common", "")
                        if country_name.lower().startswith(letter.lower()):
                            currencies = country.get("currencies", {})
                            if currencies:  # Check if currency data exists
                                for code, currency in currencies.items():
                                    print(f"{country_name} - {currency['name']} (Код: {code}, Символ: {currency.get('symbol', 'Немає символу')})")
                                return True
                            else:
                                print(f"Інформація про валюту для {country_name} недоступна")
                                return False
                    print(f"Країну, що починається на '{letter}', не знайдено")
                    return False
                except (KeyError, IndexError):
                    print("Помилка при обробці даних про країни")
                    return False
            else:
                print(f"Помилка запиту до сервера REST Countries: статус {response.status_code}")
                if response.status_code == 404:
                    print("Ресурс не знайдено. Перевірте URL API.")
                if attempt < max_retries - 1:
                    print(f"Спроба {attempt + 1} з {max_retries}. Повтор через 2 секунди...")
                    time.sleep(2)
                continue
        except (requests.RequestException, requests.Timeout) as e:
            print(f"Помилка підключення до сервера REST Countries: {e}")
            if attempt < max_retries - 1:
                print(f"Спроба {attempt + 1} з {max_retries}. Повтор через 2 секунди...")
                time.sleep(2)
            continue
    print("Не вдалося отримати дані після кількох спроб")
    return False

# Get user input
user_input = input("Введіть ваше ім'я або прізвище: ")

# Extract first letter and fetch country currency
if user_input:
    first_letter = user_input[0]
    print(f"Шукаємо країну на літеру '{first_letter}'")
    get_country_currency_by_letter(first_letter)
else:
    print("Введено порожній рядок. Будь ласка, введіть ім'я або прізвище.")
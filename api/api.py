import requests

class ExchangeRateAPI:
    def __init__(self, url="https://api.exchangerate-api.com/v4/latest/"):
        self.url = url

    def get_rates(self, basecurr):
        response = requests.get(f"{self.url}{basecurr}", timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("rates", {})
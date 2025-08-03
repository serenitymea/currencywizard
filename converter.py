class CurrencyConverter:
    def __init__(self, api):
        self.api = api

    def convert(self, amount, fromcurr, tocurr):
        rates = self.api.get_rates(fromcurr)
        if tocurr not in rates:
            raise ValueError(f"Currency '{tocurr}' not supported")
        return amount * rates[tocurr]
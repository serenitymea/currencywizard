import argparse
from api.api import ExchangeRateAPI
from converter import CurrencyConverter
from utils import save_history

def main():
    parser = argparse.ArgumentParser(description="Currency Converter CLI")
    parser.add_argument("--from", dest="from_currency", required=True)
    parser.add_argument("--to", dest="to_currency", required=True)
    parser.add_argument("--amount", type=float, required=True)
    args = parser.parse_args()

    api = ExchangeRateAPI()
    converter = CurrencyConverter(api)
    
    try:
        result = converter.convert(args.amount, args.fromcurr.upper(), args.tocurr.upper())
        print(f"{args.amount} {args.fromcurr()} = {result:.2f} {args.tocurr.upper()}")
        save_history(args.amount, args.fromcurr.upper(), args.tocurr.upper(), result)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
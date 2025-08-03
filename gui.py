import tkinter as tk
from tkinter import ttk, messagebox
from api.api import ExchangeRateAPI
from converter import CurrencyConverter
from utils import save_history

class CurrencyConverterApp:
    def __init__(self, root_ww):
        self.api = ExchangeRateAPI()
        self.converter = CurrencyConverter(self.api)
        self.root_w = root_ww
        self.root_w.title("Currency Converter")

        self.amount_var = tk.StringVar()
        self.from_var = tk.StringVar()
        self.to_var = tk.StringVar()
        self.result_var = tk.StringVar()

        self.build_ui()

    def build_ui(self):
        ttk.Label(self.root_w, text="Amount:").grid(row=0, column=0, padx=5, pady=5)
        ttk.Entry(self.root_w, textvariable=self.amount_var).grid(row=0, column=1)

        ttk.Label(self.root_w, text="From:").grid(row=1, column=0)
        ttk.Entry(self.root_w, textvariable=self.from_var).grid(row=1, column=1)

        ttk.Label(self.root_w, text="To:").grid(row=2, column=0)
        ttk.Entry(self.root_w, textvariable=self.to_var).grid(row=2, column=1)

        ttk.Button(self.root_w, text="Convert", command=self.con).grid(row=3, column=0, columnspan=2, pady=10)

        ttk.Label(self.root_w, textvariable=self.result_var, font=("Arial", 12, "bold")).grid(row=4, column=0, columnspan=2)

    def con(self):
        try:
            amount = float(self.amount_var.get())
            fromcurr = self.from_var.get().upper()
            to_curr = self.to_var.get().upper()
            result = self.converter.convert(amount, fromcurr, to_curr)
            self.result_var.set(f"{amount} {fromcurr} = {result:.2f} {to_curr}")
            save_history(amount, fromcurr, to_curr, result)
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root_w = tk.Tk()
    app = CurrencyConverterApp(root_w)
    root_w.mainloop()

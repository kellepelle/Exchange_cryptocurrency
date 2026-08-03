import tkinter as tk
from tkinter import ttk


class CryptoMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("Крипто-Монитор (v1.0)")
        self.root.geometry("500x500")
        self.root.resizable(False, False)

        # Список криптовалют
        self.crypto_list = [
            {"symbol": "BTC", "name": "Bitcoin"},
            {"symbol": "ETH", "name": "Ethereum"},
            {"symbol": "USDT", "name": "Tether"},
            {"symbol": "BNB", "name": "Binance Coin"},
            {"symbol": "SOL", "name": "Solana"},
            {"symbol": "XRP", "name": "XRP"},
            {"symbol": "ADA", "name": "Cardano"},
            {"symbol": "DOGE", "name": "Dogecoin"},
            {"symbol": "DOT", "name": "Polkadot"},
            {"symbol": "AVAX", "name": "Avalanche"}
        ]

        # Словарь для хранения виджетов
        self.crypto_widgets = {}

        self.setup_ui()

    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Заголовки
        headers_frame = ttk.Frame(main_frame)
        headers_frame.pack(fill=tk.X, pady=(0, 5))

        ttk.Label(headers_frame, text="Монета", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', padx=5)
        ttk.Label(headers_frame, text="Цена (USD)", font=('Arial', 10, 'bold')).grid(row=0, column=1, sticky='e',
                                                                                     padx=5)
        ttk.Label(headers_frame, text="24ч %", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='e', padx=5)

        ttk.Separator(main_frame, orient='horizontal').pack(fill=tk.X, pady=5)

        # Создание строк с заглушками
        for crypto in self.crypto_list:
            self.create_crypto_row(main_frame, crypto)

        # Нижняя панель
        bottom_frame = ttk.Frame(self.root, padding="10")
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)

        # Кнопка (пока без функционала)
        self.update_btn = ttk.Button(
            bottom_frame,
            text="Обновить",
            width=12
        )
        self.update_btn.pack(side=tk.LEFT)

        # Время
        self.time_label = ttk.Label(bottom_frame, text="Последнее обновление: --:--")
        self.time_label.pack(side=tk.RIGHT)

        # Статус
        status_frame = ttk.Frame(self.root, padding="5")
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_label = ttk.Label(status_frame, text="Статус: Готово", foreground="green")
        self.status_label.pack(anchor='w')

    def create_crypto_row(self, parent, crypto):
        """Создает строку для одной криптовалюты"""
        row_frame = ttk.Frame(parent)
        row_frame.pack(fill=tk.X, pady=2)

        # Название
        name_label = ttk.Label(
            row_frame,
            text=f"[{crypto['symbol']}] {crypto['name']}",
            font=('Arial', 10)
        )
        name_label.grid(row=0, column=0, sticky='w', padx=5)

        # Цена (заглушка)
        price_label = ttk.Label(
            row_frame,
            text="$ --",
            font=('Arial', 10),
            anchor='e',
            width=12
        )
        price_label.grid(row=0, column=1, sticky='e', padx=5)

        # Изменение (заглушка)
        change_label = ttk.Label(
            row_frame,
            text="--%",
            font=('Arial', 10),
            anchor='e',
            width=10
        )
        change_label.grid(row=0, column=2, sticky='e', padx=5)

        # Сохраняем виджеты
        self.crypto_widgets[crypto['symbol']] = {
            'frame': row_frame,
            'price': price_label,
            'change': change_label
        }


def main():
    root = tk.Tk()
    app = CryptoMonitor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
import tkinter as tk
from tkinter import ttk, messagebox
import threading
from Kelle_Pelle_api_client_Cripto_monitor import CryptoAPIClient


class CryptoMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("Крипто-Монитор (v1.0)")
        self.root.geometry("500x500")
        self.root.resizable(False, False)

        # Список криптовалют с ID из CoinGecko API
        self.crypto_list = [
            {"id": "bitcoin", "symbol": "BTC", "name": "Bitcoin"},
            {"id": "ethereum", "symbol": "ETH", "name": "Ethereum"},
            {"id": "tether", "symbol": "USDT", "name": "Tether"},
            {"id": "binancecoin", "symbol": "BNB", "name": "Binance Coin"},
            {"id": "solana", "symbol": "SOL", "name": "Solana"},
            {"id": "ripple", "symbol": "XRP", "name": "XRP"},
            {"id": "cardano", "symbol": "ADA", "name": "Cardano"},
            {"id": "dogecoin", "symbol": "DOGE", "name": "Dogecoin"},
            {"id": "polkadot", "symbol": "DOT", "name": "Polkadot"},
            {"id": "avalanche-2", "symbol": "AVAX", "name": "Avalanche"}
        ]

        # Словарь для хранения виджетов
        self.crypto_widgets = {}

        # Клиент API
        self.api_client = CryptoAPIClient()

        self.setup_ui()
        self.update_data()

    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Заголовки
        headers_frame = ttk.Frame(main_frame)
        headers_frame.pack(fill=tk.X, pady=(0, 5))

        ttk.Label(headers_frame, text="Монета", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', padx=5)
        ttk.Label(headers_frame, text="Цена (USD)", font=('Arial', 10, 'bold')).grid(row=0, column=1, sticky='w',
                                                                                     padx=135)
        ttk.Label(headers_frame, text="24ч %", font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', padx=5)

        ttk.Separator(main_frame, orient='horizontal').pack(fill=tk.X, pady=5)

        # Создание строк для каждой криптовалюты
        for crypto in self.crypto_list:
            self.create_crypto_row(main_frame, crypto)

        # Нижняя панель
        bottom_frame = ttk.Frame(self.root, padding="10")
        bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)

        # Кнопка обновления
        self.update_btn = ttk.Button(
            bottom_frame,
            text="Обновить",
            command=self.update_data,
            width=12
        )
        self.update_btn.pack(side=tk.LEFT)

        # Время последнего обновления
        self.time_label = ttk.Label(bottom_frame, text="Последнее обновление: --:--")
        self.time_label.pack(side=tk.RIGHT)

        # Строка статуса
        status_frame = ttk.Frame(self.root, padding="5")
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.status_label = ttk.Label(status_frame, text="Статус: Готово", foreground="green")
        self.status_label.pack(anchor='w')

    def create_crypto_row(self, parent, crypto):
        """Создает строку для одной криптовалюты"""
        row_frame = ttk.Frame(parent)
        row_frame.pack(fill=tk.X, pady=2)

        # Символ и название
        name_label = ttk.Label(
            row_frame,
            text=f"[{crypto['symbol']}] {crypto['name']}",
            font='Arial',
            width=20,
            anchor='w'
        )
        name_label.grid(row=0, column=0, padx=5)

        # Цена
        price_label = ttk.Label(
            row_frame,
            text="$ --------",
            font='Arial',
            width=15,
            anchor='w'
        )
        price_label.grid(row=0, column=1, padx=5)

        # Изменение за 24 часа
        change_label = ttk.Label(
            row_frame,
            text="--.--%",
            font='Arial',
            width=12,
            anchor='e'
        )
        change_label.grid(row=0, column=2, padx=5)

        # Сохраняем виджеты для обновления
        self.crypto_widgets[crypto['id']] = {
            'frame': row_frame,
            'price': price_label,
            'change': change_label
        }

    def update_data(self):
        """Обновляет данные в отдельном потоке"""
        # Блокируем кнопку и меняем статус
        self.update_btn.config(state='disabled')
        self.status_label.config(text="Статус: Обновление...", foreground="orange")

        # Запускаем поток для запроса
        thread = threading.Thread(target=self._fetch_data)
        thread.daemon = True
        thread.start()

    def _fetch_data(self):
        """Выполняет запрос к API CoinGecko"""
        try:
            # Получаем список ID
            ids = [crypto['id'] for crypto in self.crypto_list]

            # Запрос к API
            data = self.api_client.get_prices(ids)

            # Обновляем интерфейс в главном потоке
            self.root.after(0, lambda: self._update_ui(data))


        except Exception as e:
            error_message = str(e)  # Сохраняем сообщение
            self.root.after(0, lambda msg=error_message: self._show_error(msg))  # Передаем как аргумент

    def _update_ui(self, data, error_message=None):
        """Обновляет интерфейс с полученными данными"""
        try:
            for crypto in self.crypto_list:
                crypto_id = crypto['id']
                if crypto_id in data:
                    # Получаем данные
                    price = data[crypto_id].get('usd', 0)
                    change = data[crypto_id].get('usd_24h_change', 0)

                    # Обновляем цену
                    if price >= 1:
                        price_text = f"$ {price:.2f}"
                    else:
                        price_text = f"$ {price:.2f}"

                    self.crypto_widgets[crypto_id]['price'].config(text=price_text)

                    # Обновляем изменение
                    change_text = f"{change:+.2f}%"
                    self.crypto_widgets[crypto_id]['change'].config(text=change_text)

                    # Цвет текста
                    if change > 0:
                        self.crypto_widgets[crypto_id]['change'].config(foreground="green")
                    elif change < 0:
                        self.crypto_widgets[crypto_id]['change'].config(foreground="red")
                    else:
                        self.crypto_widgets[crypto_id]['change'].config(foreground="gray")

            # Обновляем время
            current_time = self.api_client.get_timestamp()
            self.time_label.config(text=f"Последнее обновление: {current_time}")

            # Обновляем статус
            self.status_label.config(text="Статус: Готово", foreground="green")

            self.update_btn.config(state='normal')  # Разблокируем только при успехе
        except Exception as e:
            self._show_error(...)  # Разблокируется внутри _show_error

            # Это создает новое окно для пользователя
            messagebox.showerror(
                "Ошибка",
                error_message,
                parent=self.root
            )

    def _show_error(self, error_message):
        """Показывает сообщение об ошибке"""
        self.status_label.config(text=f"Статус: {error_message}", foreground="red")
        self.update_btn.config(state='normal')
        messagebox.showerror("Ошибка", error_message)


def main():
    root = tk.Tk()
    app = CryptoMonitor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
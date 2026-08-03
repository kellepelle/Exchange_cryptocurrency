import requests
import json
from datetime import datetime


class CryptoAPIClient:
    """Клиент для работы с CoinGecko API"""

    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"
        self.timeout = 10

    def get_prices(self, crypto_ids):
        """
        Получает текущие цены и изменения для списка криптовалют

        Args:
            crypto_ids: список ID криптовалют (например, ['bitcoin', 'ethereum'])

        Returns:
            dict: данные с ценами и изменениями или None при ошибке
        """
        try:
            ids = ",".join(crypto_ids)
            url = f"{self.base_url}/simple/price?ids={ids}&vs_currencies=usd&include_24hr_change=true"

            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()

            return response.json()

        except requests.exceptions.Timeout:
            raise Exception("Время ожидания ответа от сервера истекло")
        except requests.exceptions.ConnectionError:
            raise Exception("Нет подключения к интернету")
        except requests.exceptions.HTTPError as e:
            raise Exception(f"Ошибка API: {str(e)}")
        except json.JSONDecodeError:
            raise Exception("Неверный формат данных от сервера")
        except Exception as e:
            raise Exception(f"Неизвестная ошибка: {str(e)}")

    def get_timestamp(self):
        """Возвращает текущее время для отображения"""
        return datetime.now().strftime("%H:%M")
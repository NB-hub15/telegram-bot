import requests
import json
from config import keys

class APIException(Exception):
    pass


class CryptoConverter:
    @staticmethod
    def get_price(base: str, quote: str, amount: str):

        if base not in keys:
            raise APIException(f'Валюта "{base}" не поддерживается. Используйте /values для списка доступных')

        if quote not in keys:
            raise APIException(f'Валюта "{quote}" не поддерживается. Используйте /values для списка доступных')

        if base == quote:
            raise APIException(f'Нельзя перевести {base} в {base}.Выберите разные валюты.')

        try:
            amount = float(amount)
        except:
            raise APIException(f'"{amount}" не распознано как число. Пожалуйста, введите количество цифрами')

        if amount <= 0:
            raise APIException('Количество должно быть больше нуля!')

        try:
            base_code = keys[base]
            quote_code = keys[quote]

            url = f'https://min-api.cryptocompare.com/data/price?fsym={base_code}&tsyms={quote_code}'
            response = requests.get(url)
            data = json.loads(response.text)

            rate = data[quote_code]
            result = amount * rate
            return round(result, 2)

        except:
            raise APIException('Не удалось получить курс валют')
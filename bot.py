import telebot
from config import TOKEN
from extensions import APIException, CryptoConverter

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start', 'help'])
def start(message):
    text = '''Для конвертации отправьте сообщение в формате:
<валюта1> <валюта2> <количество>

Пример:
евро рубль 100
доллар евро 50
рубль доллар 1000

Доступные команды:
/start, /help - эта инструкция
/values - список валют'''

    bot.reply_to(message, text)

@bot.message_handler(commands=['values'])
def values(message):
    text = 'Доступные валюты:\nевро\nдоллар\nрубль'
    bot.reply_to(message, text)


@bot.message_handler(content_types=['text'])
def convert(message):
    try:
        values = message.text.split(' ')

        if len(values) != 3:
            raise APIException('Нужно 3 параметра\nПример: евро рубль 100')

        base, quote, amount = values
        result = CryptoConverter.get_price(base, quote, amount)

        text = f'{amount} {base} = {result} {quote}'
        bot.reply_to(message, text)

    except APIException as e:
        bot.reply_to(message, f'Ошибка: {e}')
    except Exception as e:
        bot.reply_to(message, f'Произошла ошибка: {e}')


if __name__ == '__main__':
    bot.polling()
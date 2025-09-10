import telebot
from telebot import types

bot = telebot.TeleBot("6448707523:AAHJQfl0k2TP3o6EpAV9QUxzb1vNJhHjLBQ")


@bot.message_handler(commands=['start'])
def start(message):
	bot.send_message(message.chat.id, "Привет, введи число:")
	bot.register_next_step_handler(message, from_sistem)

def from_sistem(message):
	symbols = int(message.text)

	bot.send_message(message.chat.id, "Введи систему счисления: ")
	bot.register_next_step_handler(message, to_sistem, symbols)


def to_sistem(message, symbols):
	from_base = int(message.text)

	bot.send_message(message.chat.id, "Система, в которую перевести: ")
	bot.register_next_step_handler(message, convert_base, symbols, from_base)

def convert_base(message, symbols, from_base):
	to_base = int(message.text)	
	
	if from_base == 10:
		ans = ''
		al = 'ABCDEF'
		while symbols > 0:
			res = symbols % to_base
			if res < 10:
				ans = str(res) + ans
			else:
				ans = al[res - 10] + ans
			symbols //= to_base
	
	else:
		sym = str(symbols)
		power = 1
		ans = 0
		for i in sym[::-1]:
			if i < 'A':
				ans += int(i)*power
			else:
				ans += (ord(i) - ord('A') + 10)*power
			power *= from_base
	
	bot.send_message(message.chat.id, f"Ответ: {ans}")

bot.polling(none_stop=True) 
from telebot import TeleBot
import os

# 8644893572:AAFt5UQJyetdNn2YJ8MvzmI5Qlx9yVQcooc
TOKEN = os.getenv("BOT_TOKEN")
bot = TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, "Hello")


bot.polling()

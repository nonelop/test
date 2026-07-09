import telebot


bot = telebot.TeleBot('8939079173:AAHx7Vk9Ll6dVqdVGT0m895HbOBgsBa-sxY')

@bot.message_handler(commands=['start'])
def main(message):
    bot.send_message(message.chat.id, 'Привет!')

@bot.message_handler(commands=['excavator'])
def excavator(message):
    bot.send_photo(chat_id=message.chat.id, photo='https://pngicon.ru/file/uploads/ekskavator.png', caption="экскаватор")

bot.infinity_polling()

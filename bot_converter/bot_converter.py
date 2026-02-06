import telebot
from telebot import types

TOKEN = "ВАШ_ТОКЕН_ОТ_BOTFATHER"
bot = telebot.TeleBot(TOKEN)

# Словарь состояния: ждём ли мы число от пользователя
user_state = {}

# Курс: 1 доллар = 76 рублей (можно менять)
RATE = 76

# --- Клавиатура ---
def get_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("💱 Конвертировать")
    return markup

# --- /start ---
@bot.message_handler(commands=["start"])
def start(message):
    chat_id = message.chat.id
    user_state[chat_id] = False
    bot.send_message(
        chat_id,
        "Привет! Я бот-конвертер валют 💱\nНажми кнопку, чтобы перевести рубли в доллары.",
        reply_markup=get_keyboard()
    )

# --- Основная обработка сообщений ---
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = message.chat.id
    text = message.text

    # 1️⃣ Если мы ждём число
    if user_state.get(chat_id):
        try:
            rubles = float(text)  # пробуем превратить текст в число
            dollars = rubles / RATE
            bot.send_message(chat_id, f"{rubles} руб = {round(dollars, 2)} $", reply_markup=get_keyboard())
            user_state[chat_id] = False
        except ValueError:
            bot.send_message(chat_id, "Нужно ввести число. Например: 150")
        return

    # 2️⃣ Если нажали кнопку
    if text == "💱 Конвертировать":
        user_state[chat_id] = True
        bot.send_message(chat_id, "Введи сумму в рублях:")
        return

    # 3️⃣ Всё остальное
    bot.send_message(chat_id, "Нажми кнопку ниже 👇", reply_markup=get_keyboard())

# --- Запуск ---
bot.polling()

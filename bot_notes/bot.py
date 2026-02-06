import telebot
from telebot import types

TOKEN = "ВАШ_ТОКЕН_ОТ_BOTFATHER"
bot = telebot.TeleBot(TOKEN)

# Словарь состояния: ждём ли мы текст заметки от пользователя
user_state = {}
# Словарь для хранения заметок: ключ — chat_id, значение — список заметок
user_data = {}

# --- 3. Клавиатура ---
def get_keyboard():
    """
    Создаём кнопки для взаимодействия с ботом
    """
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("➕ Добавить заметку", "📋 Показать заметки")
    return markup

# --- 4. Старт ---
@bot.message_handler(commands=["start"])
def start(message):
    chat_id = message.chat.id
    user_state[chat_id] = False
    bot.send_message(chat_id, 
                     "Привет! Я бот для заметок 👋\n"
                     "Используй кнопки ниже, чтобы добавлять и просматривать заметки.", 
                     reply_markup=get_keyboard())

# --- 5. Отмена ---
@bot.message_handler(commands=["cancel"])
def cancel_note(message):
    chat_id = message.chat.id
    if user_state.get(chat_id):
        user_state[chat_id] = False
        bot.send_message(chat_id, "Добавление заметки отменено ❌", reply_markup=get_keyboard())
    else:
        bot.send_message(chat_id, "Я не жду заметку 😅", reply_markup=get_keyboard())

# --- 6. Основная обработка сообщений ---
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    chat_id = message.chat.id
    text = message.text

    # --- A. Если пользователь в режиме ввода заметки ---
    if user_state.get(chat_id):
        # Проверяем, что пользователь не нажал кнопки вместо текста
        if text in ["➕ Добавить заметку", "📋 Показать заметки"]:
            bot.send_message(chat_id, "Сначала введи текст заметки или /cancel, чтобы отменить.")
            return

        # Сохраняем заметку
        if chat_id not in user_data:
            user_data[chat_id] = []
        user_data[chat_id].append(text)
        user_state[chat_id] = False
        bot.send_message(chat_id, f"Заметка сохранена ✅\nВсего заметок: {len(user_data[chat_id])}", 
                         reply_markup=get_keyboard())
        return

    # --- B. Пользователь нажал "Показать заметки" ---
    if text == "📋 Показать заметки":
        notes = user_data.get(chat_id, [])
        if notes:
            bot.send_message(chat_id, "Твои заметки:\n" + "\n".join(notes), reply_markup=get_keyboard())
        else:
            bot.send_message(chat_id, "У тебя пока нет заметок.", reply_markup=get_keyboard())
        return

    # --- C. Пользователь нажал "Добавить заметку" ---
    if text == "➕ Добавить заметку":
        user_state[chat_id] = True
        bot.send_message(chat_id, "Напиши текст заметки или напиши /cancel, чтобы отменить:")
        return

    # --- D. Любой другой текст ---
    bot.send_message(chat_id, "Выбери кнопку ниже 👇", reply_markup=get_keyboard())

# --- 7. Запуск ---
bot.polling()

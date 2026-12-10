import telebot
from telebot import types

# --- НАСТРОЙКИ ---
# Вставьте сюда ваш токен, полученный от @BotFather
# На Bothost токен можно не вписывать в код, а добавить в переменные окружения
# (подробнее об этом ниже)
TOKEN = 'ВАШ_ТОКЕН_ЗДЕСЬ'
bot = telebot.TeleBot(TOKEN)

# --- КОМАНДА /start ---
@bot.message_handler(commands=['start'])
def start(message):
    # Создаем клавиатуру с кнопками
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    
    # Добавляем кнопки в меню (можно менять текст)
    # Первый ряд
    keyboard.add(types.KeyboardButton("👤 Обо мне"), types.KeyboardButton("🛠️ Услуги и цены"))
    # Второй ряд
    keyboard.add(types.KeyboardButton("💼 Портфолио"), types.KeyboardButton("📞 Контакты"))
    
    # Отправляем приветственное сообщение с клавиатурой
    bot.send_message(
        message.chat.id,
        "Здравствуйте! Я бот-визитка [Ваше Имя]. Выберите нужный раздел:",
        reply_markup=keyboard
    )

# --- ОБРАБОТЧИКИ КНОПОК ---

@bot.message_handler(func=lambda message: message.text == "👤 Обо мне")
def about(message):
    # Замените текст на свою информацию
    text = (
        "👤 *Обо мне*\n\n"
        "Я — [Ваше Имя], независимый партнёр Amway. "
        "Помогаю подбирать продукты для здоровья, красоты и дома. "
        "Также рассказываю о возможностях бизнеса с Amway.\n\n"
        "Моя цель — помочь вам найти лучшее решение для ваших задач."
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "🛠️ Услуги и цены")
def services(message):
    # Замените текст на свои услуги
    text = (
        "🛠️ *Услуги и цены*\n\n"
        "• Подбор витаминов и БАДов (Nutrilite) — от [цена]\n"
        "• Консультация по уходу за кожей (Artistry) — от [цена]\n"
        "• Подбор средств для дома (Amway Home) — от [цена]\n\n"
        "Для точного расчета напишите мне в личные сообщения."
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "💼 Портфолио")
def portfolio(message):
    # Можно отправлять фото, документы или просто текст
    text = (
        "💼 *Портфолио / Отзывы*\n\n"
        "Здесь могут быть примеры ваших работ, кейсы или отзывы клиентов. "
        "Например, ссылка на ваш профиль или скриншоты."
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

@bot.message_handler(func=lambda message: message.text == "📞 Контакты")
def contacts(message):
    # Здесь можно добавить ссылки на соцсети
    text = (
        "📞 *Связаться со мной*\n\n"
        "Telegram: @[ваш_ник]\n"
        "Телефон: +[ваш_номер]\n"
        "Instagram*: [ссылка]"
    )
    bot.send_message(message.chat.id, text, parse_mode='Markdown')

# --- ЗАПУСК БОТА ---
# infinity_polling() гарантирует, что бот не остановится при ошибках
if __name__ == '__main__':
    print("Бот запущен...")
    bot.infinity_polling()

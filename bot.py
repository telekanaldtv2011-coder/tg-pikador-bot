import os
import re
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задана переменная окружения BOT_TOKEN")

PHOTOS = {
    "пикадор": "https://main-cdn.sbermegamarket.ru/big2/hlr-system/422/582/564/415/227/100052289180b4.jpg",
    "ивлев": "https://st10.styapokupayu.ru/ckeditor_assets/pictures/000/576/804_content.jpg",
}

# Регулярки для поиска слов с учётом кириллицы и любых знаков препинания
PATTERNS = {
    word: re.compile(rf"(?<!\w){re.escape(word)}(?!\w)", flags=re.IGNORECASE)
    for word in PHOTOS
}

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(content_types=["text"])
def handle_text(message):
    text = message.text or ""
    matched = False

    for word, pattern in PATTERNS.items():
        if pattern.search(text):
            bot.send_photo(message.chat.id, PHOTOS[word], caption=f"По слову: {word}")
            matched = True

    if matched:
        return


bot.infinity_polling(skip_pending=True)

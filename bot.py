import os
import re
from pathlib import Path
import telebot

# [НЕ МЕНЯТЬ] Токен берётся из переменной окружения BOT_TOKEN на хостинге
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задана переменная окружения BOT_TOKEN")

BASE_DIR = Path(__file__).parent

# [ОБЯЗАТЕЛЬНО ПРОВЕРИТЬ] Положи все 4 .png файла в корень репозитория рядом с bot.py
PHOTOS = {
    "пикадор": BASE_DIR / "pikador.png",
    "ивлев": BASE_DIR / "ivlev.png",
    "пидор": BASE_DIR / "pidor.png",
    "помидоры": BASE_DIR / "tomatoes.png",
}

# [ПО ЖЕЛАНИЮ] Оставь {"group", "supergroup"}, если бот должен молчать в личке
ALLOWED_CHAT_TYPES = {"private", "group", "supergroup"}

# [НЕ МЕНЯТЬ] Поиск слов без учёта регистра и внутри предложений (с учётом кириллицы)
PATTERNS = {
    word: re.compile(rf"(?<!\w){re.escape(word)}(?!\w)", flags=re.IGNORECASE)
    for word in PHOTOS
}

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(content_types=["text"])
def handle_text(message):
    if message.chat.type not in ALLOWED_CHAT_TYPES:
        return

    text = message.text or ""

    for word, pattern in PATTERNS.items():
        if not pattern.search(text):
            continue

        file_path = PHOTOS[word]
        if not file_path.exists():
            bot.reply_to(message, f"Не найден файл {file_path.name} рядом с bot.py")
            continue

        try:
            with open(file_path, "rb") as photo_file:
                bot.send_photo(message.chat.id, photo_file)
        except Exception as e:
            bot.reply_to(message, f"Не удалось отправить фото по слову '{word}': {e}")


# [НЕ МЕНЯТЬ] Бесконечный опрос серверов Telegram
bot.infinity_polling(skip_pending=True, none_stop=True)

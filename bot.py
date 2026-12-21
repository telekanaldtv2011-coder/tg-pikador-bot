import os
import re
from pathlib import Path
import telebot

# [НЕ МЕНЯТЬ] Токен берётся из переменной окружения BOT_TOKEN на хостинге
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise RuntimeError("Не задана переменная окружения BOT_TOKEN")

BASE_DIR = Path(__file__).parent

# [ОБЯЗАТЕЛЬНО ПРОВЕРИТЬ] Положи все файлы (.png и .mp4) в корень репозитория рядом с bot.py
MEDIA = {
    "пикадор": ("photo", BASE_DIR / "pikador.png"),
    "ивлев": ("photo", BASE_DIR / "ivlev.png"),
    "пидор": ("photo", BASE_DIR / "pidor.png"),
    "помидоры": ("photo", BASE_DIR / "tomatoes.png"),
    "бля": ("video", BASE_DIR / "2_5278492799371622974.mp4"),
    "реклама": ("video", BASE_DIR / "VID_20261221_094119_500.mp4"),
    "гена": ("video", BASE_DIR / "TikTok_7718396590733561109.mp4"),
    "сатана": ("video", BASE_DIR / "TikTok_7608586073739955477.mp4"),
    "миша": ("video", BASE_DIR / "TikTok_7415718265055366407.mp4"),
    
    
}

# [ПО ЖЕЛАНИЮ] Оставь {"group", "supergroup"}, если бот должен молчать в личке
ALLOWED_CHAT_TYPES = {"private", "group", "supergroup"}

# [НЕ МЕНЯТЬ] Поиск слов без учёта регистра и внутри предложений (с учётом кириллицы)
PATTERNS = {
    word: re.compile(rf"(?<!\w){re.escape(word)}(?!\w)", flags=re.IGNORECASE)
    for word in MEDIA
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

        media_type, file_path = MEDIA[word]
        if not file_path.exists():
            bot.reply_to(message, f"Не найден файл {file_path.name} рядом с bot.py")
            continue

        try:
            with open(file_path, "rb") as media_file:
                if media_type == "photo":
                    bot.send_photo(message.chat.id, media_file)
                elif media_type == "video":
                    bot.send_video(message.chat.id, media_file)
        except Exception as e:
            bot.reply_to(message, f"Не удалось отправить медиа по слову '{word}': {e}")


# [НЕ МЕНЯТЬ] Бесконечный опрос серверов Telegram
bot.infinity_polling(skip_pending=True, none_stop=True)

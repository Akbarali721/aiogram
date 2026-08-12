from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, WebAppInfo

from config import WEBAPP_URL

BTN_START_TEST = "🚀 Testni boshlash"
INPUT_PLACEHOLDER = "Testni boshlash uchun tugmani bosing"


def start_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text=BTN_START_TEST,
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ],
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder=INPUT_PLACEHOLDER,
    )

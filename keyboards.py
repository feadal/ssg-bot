from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="О нас", callback_data="about")],
        [InlineKeyboardButton(text="Наши работы", callback_data="works"),
         InlineKeyboardButton(text="Почему именно мы", callback_data="why")],
        [InlineKeyboardButton(text="Где нас слушать?", callback_data="listen")],
    ])


def admin_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Статистика", callback_data="stats"),
         InlineKeyboardButton(text="Рассылка", callback_data="news")],
    ])

import asyncio

from aiogram import Router, F, Bot
from aiogram.filters import Command, BaseFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, CallbackQuery, TelegramObject

from config import ADMIN_IDS
from database import get_user_count, get_all_users_id
from keyboards import admin_menu

router = Router()


class IsAdmin(BaseFilter):
    async def __call__(self, obj: TelegramObject) -> bool:
        return obj.from_user.id in ADMIN_IDS


class AdminState(StatesGroup):
    newsletter = State()


@router.message(Command("admin"), IsAdmin())
async def admin(message: Message):
    await message.answer("welcome to admin-panel", reply_markup=admin_menu())


@router.callback_query(F.data == "stats", IsAdmin())
async def stats(query: CallbackQuery):
    await query.message.edit_text(f"Stata: {get_user_count()} users in bot")


@router.callback_query(F.data == "news", IsAdmin())
async def news(query: CallbackQuery, state: FSMContext):
    await query.message.edit_text("Input message for news")
    await state.set_state(AdminState.newsletter)


@router.message(AdminState.newsletter, IsAdmin())
async def newsletter(message: Message, state: FSMContext, bot: Bot):
    text = message.text
    users = get_all_users_id()
    await state.clear()
    sent = 0
    for user_id in users:
        try:
            await bot.send_message(user_id, text)
            sent += 1
            await asyncio.sleep(0.3)
        except Exception:
            pass
    total = len(users)
    await message.answer(
        f"send of news is done\n\n"
        f"Всего пользователей: {total}\n"
        f"Удалось отправить: {sent}\n"
        f"Не удалось отправить: {total - sent}"
    )

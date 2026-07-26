from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery

from database import add_user
from keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    add_user(message.from_user.id, message.from_user.full_name, message.from_user.username)
    await message.answer("SSG", reply_markup=main_menu())


@router.callback_query(F.data == "about")
async def about(query: CallbackQuery):
    await query.answer(
        "YUNG DZAL & SLATTOSH - Адиль Алиев и Антошин Вячеслав, "
        "самые свежие и топовые реперы в россии на данный момент",
        show_alert=True,
    )


@router.callback_query(F.data == "works")
async def works(query: CallbackQuery):
    await query.answer("BEEF, OMIKRON, SSG", show_alert=True)


@router.callback_query(F.data == "why")
async def why(query: CallbackQuery):
    await query.answer("Мы - будущеее руреп индустрии, мы исключительные", show_alert=True)


@router.callback_query(F.data == "listen")
async def listen(query: CallbackQuery):
    await query.answer("Пока только на Soundcloud", show_alert=True)

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from app.services.auth_menu import (
    auth_menu,
    admin_auth_menu
)

router = Router()


# ТВОЙ TELEGRAM ID
ADMIN_ID = 5954191564


# PHOTO FILE ID
BANNER_ID = (
    "AgACAgIAAxkBAAICZGoJxoj0Z_zbEDhxNFipRe3TrnAAA6gdaxvNVVBI4yAEXMSoxuEBAAMCAAN5AAM7BA"
)


# ================= START =================
@router.message(CommandStart())
async def start_handler(
    message: Message,
    state: FSMContext
):

    await state.clear()

    # если админ
    if message.from_user.id == ADMIN_ID:

        menu = admin_auth_menu

    # обычный пользователь
    else:

        menu = auth_menu

    await message.answer_photo(
        photo=BANNER_ID,

        caption=(
            "Добро пожаловать в IT-MARKET 👋\n\n"
            "Найдите IT-компании, специалистов "
            "и вакансии.\n\n"
            "Выберите способ входа:"
        ),

        reply_markup=menu
    )
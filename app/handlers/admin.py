from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext

from app.services.admin_menu import admin_menu

router = Router()


# ================= ADMIN =================
@router.callback_query(F.data == "admin_login")
async def admin_login(callback: CallbackQuery):

    await callback.message.edit_caption(
        caption=(
            "🔧 Админ панель\n\n"
            "Добро пожаловать, Администратор."
        ),
        reply_markup=admin_menu
    )

    await callback.answer()


# ================= STATS =================
@router.callback_query(F.data == "admin_stats")
async def admin_stats(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    responses = data.get(
        "responses",
        []
    )

    favorites = data.get(
        "favorites",
        []
    )

    stats_text = (
        "📊 Статистика платформы\n\n"

        f"👥 Пользователей: 1\n"
        f"📨 Откликов: {len(responses)}\n"
        f"❤️ Избранных: {len(favorites)}\n"
        f"💼 Вакансий: 3\n\n"

        "🚀 IT-MARKET Analytics"
    )

    await callback.message.edit_caption(
        caption=stats_text,
        reply_markup=admin_menu
    )

    await callback.answer()


# ================= ALL VACANCIES =================
@router.callback_query(F.data == "admin_all_vacancies")
async def admin_all_vacancies(callback: CallbackQuery):

    text = (
        "📋 Все вакансии:\n\n"

        "1. Python Backend Developer\n"
        "2. React Developer\n"
        "3. UI/UX Designer"
    )

    await callback.message.edit_caption(
        caption=text,
        reply_markup=admin_menu
    )

    await callback.answer()


# ================= RESPONSES =================
@router.callback_query(F.data == "admin_responses")
async def admin_responses(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    responses = data.get(
        "responses",
        []
    )

    if responses:

        text = "📨 Все отклики:\n\n"

        for i, item in enumerate(
            responses,
            start=1
        ):

            text += f"{i}. {item}\n"

    else:

        text = "📨 Откликов пока нет."

    await callback.message.edit_caption(
        caption=text,
        reply_markup=admin_menu
    )

    await callback.answer()


# ================= ADD VACANCY =================
@router.callback_query(F.data == "admin_add_vacancy")
async def admin_add_vacancy(callback: CallbackQuery):

    await callback.message.edit_caption(
        caption=(
            "➕ Добавление вакансии\n\n"
            "Функция будет подключена "
            "к FastAPI backend."
        ),
        reply_markup=admin_menu
    )

    await callback.answer()


# ================= DELETE VACANCY =================
@router.callback_query(F.data == "admin_delete_vacancy")
async def admin_delete_vacancy(callback: CallbackQuery):

    await callback.message.edit_caption(
        caption=(
            "🗑 Удаление вакансии\n\n"
            "Функция будет подключена "
            "к FastAPI backend."
        ),
        reply_markup=admin_menu
    )

    await callback.answer()
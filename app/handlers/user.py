from aiogram import Router, F
from aiogram.types import (
    CallbackQuery,
    Message
)
from aiogram.fsm.context import FSMContext

from app.services.profile_menu import profile_menu

router = Router()


# ================= LOGIN =================
@router.callback_query(F.data == "user_login")
async def user_login(callback: CallbackQuery):

    await callback.message.answer(
        "📱 Отправьте номер телефона текстом.\n\n"
        "Пример:\n"
        "+998901234567"
    )

    await callback.answer()


# ================= PHONE =================
@router.message()
async def get_phone(
    message: Message,
    state: FSMContext
):

    # если это не текст
    if not message.text:
        return

    phone = message.text.strip()

    # проверка номера
    if not phone.startswith("+"):
        return

    data = await state.get_data()

    pending_apply = data.get(
        "pending_apply",
        False
    )

    responses = data.get(
        "responses",
        []
    )

    favorites = data.get(
        "favorites",
        []
    )

    orders = data.get(
        "orders",
        []
    )

    selected_vacancy = data.get(
        "selected_vacancy"
    )

    vacancy_names = {

        "vacancy_python":
            "Python Backend Developer",

        "vacancy_react":
            "React Developer",

        "vacancy_uiux":
            "UI/UX Designer"
    }

    # ================= SAVE APPLY =================
    if pending_apply and selected_vacancy:

        vacancy_name = vacancy_names.get(
            selected_vacancy,
            selected_vacancy
        )

        if vacancy_name not in responses:

            responses.append(
                vacancy_name
            )

    # ================= SAVE =================
    await state.update_data(
        is_auth=True,
        phone=phone,
        responses=responses,
        favorites=favorites,
        orders=orders,
        pending_apply=False
    )

    # ================= ACCOUNT CREATED =================
    await message.answer(
        (
            f"✅ Аккаунт создан\n\n"
            f"📱 Номер:\n{phone}"
        )
    )

    # ================= PROFILE =================
    await message.answer(
        (
            "👤 Личный кабинет\n\n"
            "Выберите раздел:"
        ),
        reply_markup=profile_menu
    )


# ================= RESPONSES =================
@router.callback_query(F.data == "my_responses")
async def my_responses(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    responses = data.get(
        "responses",
        []
    )

    if responses:

        text = "📂 Ваши отклики:\n\n"

        for i, item in enumerate(
            responses,
            start=1
        ):

            text += f"{i}. {item}\n"

    else:

        text = "📂 У вас пока нет откликов."

    await callback.message.edit_text(
        text=text,
        reply_markup=profile_menu
    )

    await callback.answer()


# ================= FAVORITES =================
@router.callback_query(F.data == "favorites")
async def favorites(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    favorites = data.get(
        "favorites",
        []
    )

    if favorites:

        text = "❤️ Избранные вакансии:\n\n"

        for i, item in enumerate(
            favorites,
            start=1
        ):

            text += f"{i}. {item}\n"

    else:

        text = "❤️ Избранное пока пусто."

    await callback.message.edit_text(
        text=text,
        reply_markup=profile_menu
    )

    await callback.answer()


# ================= ORDERS =================
@router.callback_query(F.data == "my_orders")
async def my_orders(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    orders = data.get(
        "orders",
        []
    )

    if orders:

        text = "📝 Ваши заявки:\n\n"

        for i, item in enumerate(
            orders,
            start=1
        ):

            text += f"{i}. {item}\n"

    else:

        text = "📝 У вас пока нет заявок."

    await callback.message.edit_text(
        text=text,
        reply_markup=profile_menu
    )

    await callback.answer()


# ================= SETTINGS =================
@router.callback_query(F.data == "settings")
async def settings(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    phone = data.get(
        "phone",
        "Не найден"
    )

    await callback.message.edit_text(
        text=(
            "⚙ Настройки\n\n"
            f"📱 Телефон: {phone}"
        ),
        reply_markup=profile_menu
    )

    await callback.answer()


# ================= BACK PROFILE =================
@router.callback_query(F.data == "back_profile")
async def back_profile(callback: CallbackQuery):

    await callback.message.edit_text(
        text=(
            "👤 Личный кабинет\n\n"
            "Выберите раздел:"
        ),
        reply_markup=profile_menu
    )

    await callback.answer()


# ================= LOGOUT =================
@router.callback_query(F.data == "logout")
async def logout(
    callback: CallbackQuery,
    state: FSMContext
):

    await state.clear()

    await callback.message.edit_text(
        text="🚪 Вы вышли из аккаунта."
    )

    await callback.answer()
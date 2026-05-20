from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from app.services.auth_menu import auth_menu
from app.services.profile_menu import profile_menu

from app.services.guest_menu import (
    guest_menu,
    companies_menu,
    vacancies_menu,
    specialists_menu,
    guest_apply_menu,
    back_to_companies,
    back_to_vacancies,
    back_to_specialists,
    search_back_menu
)

router = Router()


# ================= UNIVERSAL EDIT =================
async def smart_edit(
    callback: CallbackQuery,
    text: str,
    reply_markup=None
):

    try:

        if callback.message.photo:

            await callback.message.edit_caption(
                caption=text,
                reply_markup=reply_markup
            )

        else:

            await callback.message.edit_text(
                text=text,
                reply_markup=reply_markup
            )

    except Exception:

        await callback.message.answer(
            text=text,
            reply_markup=reply_markup
        )


# ================= GUEST LOGIN =================
@router.callback_query(F.data == "guest_login")
async def guest_login(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "👀 Гостевой режим\n\n"
            "Выберите раздел:"
        ),
        guest_menu
    )

    await callback.answer()


# ================= COMPANIES =================
@router.callback_query(F.data == "guest_companies")
async def guest_companies(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "🏢 Компании\n\n"
            "Выберите компанию:"
        ),
        companies_menu
    )

    await callback.answer()


# ================= COMPANY CARD =================
@router.callback_query(F.data.startswith("company_"))
async def company_card(callback: CallbackQuery):

    companies = {

        "company_udevs": (
            "🏢 Udevs\n\n"
            "📍 Ташкент\n"
            "👨‍💻 50+ сотрудников\n"
            "🔥 FastAPI • React • Flutter"
        ),

        "company_epam": (
            "🏢 EPAM Uzbekistan\n\n"
            "📍 Ташкент\n"
            "👨‍💻 500+ сотрудников\n"
            "🔥 Java • AWS • DevOps"
        ),

        "company_exadel": (
            "🏢 Exadel\n\n"
            "📍 Ташкент\n"
            "👨‍💻 300+ сотрудников\n"
            "🔥 Python • React"
        ),

        "company_uzinfocom": (
            "🏢 Uzinfocom\n\n"
            "📍 Ташкент"
        ),

        "company_itpark": (
            "🏢 IT Park\n\n"
            "📍 Ташкент"
        )
    }

    await smart_edit(
        callback,
        companies.get(
            callback.data,
            "❌ Компания не найдена."
        ),
        back_to_companies
    )

    await callback.answer()


# ================= VACANCIES =================
@router.callback_query(F.data == "guest_vacancies")
async def guest_vacancies(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "💼 Вакансии\n\n"
            "Выберите вакансию:"
        ),
        vacancies_menu
    )

    await callback.answer()


# ================= VACANCY CARD =================
@router.callback_query(F.data.startswith("vacancy_"))
async def vacancy_card(
    callback: CallbackQuery,
    state: FSMContext
):

    vacancies = {

        "vacancy_python": (
            "💼 Python Backend Developer\n\n"
            "🏢 Udevs\n"
            "💰 1500$ - 2500$\n"
            "📍 Ташкент"
        ),

        "vacancy_react": (
            "💼 React Developer\n\n"
            "🏢 EPAM\n"
            "💰 1200$ - 2000$\n"
            "📍 Ташкент"
        ),

        "vacancy_uiux": (
            "💼 UI/UX Designer\n\n"
            "🏢 Exadel\n"
            "💰 1000$ - 1800$\n"
            "📍 Ташкент"
        )
    }

    await state.update_data(
        selected_vacancy=callback.data
    )

    await smart_edit(
        callback,
        vacancies.get(
            callback.data,
            "❌ Вакансия не найдена."
        ),
        guest_apply_menu
    )

    await callback.answer()


# ================= APPLY =================
@router.callback_query(F.data == "guest_apply")
async def guest_apply(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    if data.get("is_auth"):

        responses = data.get(
            "responses",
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

        vacancy_name = vacancy_names.get(
            selected_vacancy,
            "Unknown Vacancy"
        )

        if vacancy_name not in responses:

            responses.append(
                vacancy_name
            )

        await state.update_data(
            responses=responses
        )

        await smart_edit(
            callback,
            (
                "✅ Отклик сохранён!\n\n"
                "👤 Личный кабинет"
            ),
            profile_menu
        )

    else:

        await state.update_data(
            pending_apply=True
        )

        await smart_edit(
            callback,
            (
                "⚠ Для отклика нужна авторизация.\n\n"
                "Войдите как пользователь."
            ),
            auth_menu
        )

    await callback.answer()


# ================= CREATE ORDER =================
@router.callback_query(F.data == "create_order")
async def create_order(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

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

    vacancy_name = vacancy_names.get(
        selected_vacancy,
        "Unknown Vacancy"
    )

    if vacancy_name not in orders:

        orders.append(
            vacancy_name
        )

        await state.update_data(
            orders=orders
        )

        await callback.answer(
            "✅ Заявка отправлена!",
            show_alert=True
        )

    else:

        await callback.answer(
            "⚠ Заявка уже существует.",
            show_alert=True
        )


# ================= FAVORITES =================
@router.callback_query(F.data == "add_favorite")
async def add_favorite(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    favorites = data.get(
        "favorites",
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

    vacancy_name = vacancy_names.get(
        selected_vacancy,
        "Unknown Vacancy"
    )

    if vacancy_name not in favorites:

        favorites.append(
            vacancy_name
        )

        await state.update_data(
            favorites=favorites
        )

        await callback.answer(
            "❤️ Добавлено в избранное!",
            show_alert=True
        )

    else:

        await callback.answer(
            "⚠ Уже в избранном",
            show_alert=True
        )


# ================= SEARCH =================
@router.callback_query(F.data == "search_vacancy")
async def search_vacancy(
    callback: CallbackQuery,
    state: FSMContext
):

    await state.update_data(
        search_mode=True
    )

    await smart_edit(
        callback,
        (
            "🔎 Введите технологию "
            "или название вакансии:\n\n"

            "Например:\n"
            "• Python\n"
            "• React\n"
            "• UI/UX"
        ),
        search_back_menu
    )

    await callback.answer()


# ================= SEARCH PROCESS =================
@router.message()
async def process_search(
    message: Message,
    state: FSMContext
):

    data = await state.get_data()

    if not data.get("search_mode"):
        return

    if not message.text:
        return

    query = message.text.lower()

    vacancies = {

        "python": (
            "💼 Python Backend Developer\n\n"
            "🏢 Udevs\n"
            "💰 1500$ - 2500$\n"
            "📍 Ташкент"
        ),

        "react": (
            "💼 React Developer\n\n"
            "🏢 EPAM\n"
            "💰 1200$ - 2000$\n"
            "📍 Ташкент"
        ),

        "ui": (
            "💼 UI/UX Designer\n\n"
            "🏢 Exadel\n"
            "💰 1000$ - 1800$\n"
            "📍 Ташкент"
        )
    }

    found = False

    for key, value in vacancies.items():

        if key in query:

            found = True

            await message.answer(
                text=value,
                reply_markup=guest_apply_menu
            )

    if not found:

        await message.answer(
            "❌ Ничего не найдено."
        )

    await state.update_data(
        search_mode=False
    )


# ================= SPECIALISTS =================
@router.callback_query(F.data == "guest_specialists")
async def guest_specialists(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "👨‍💻 Специалисты\n\n"
            "Выберите специалиста:"
        ),
        specialists_menu
    )

    await callback.answer()


# ================= SPECIALIST CARD =================
@router.callback_query(F.data.startswith("specialist_"))
async def specialist_card(callback: CallbackQuery):

    specialists = {

        "specialist_ali": (
            "👨‍💻 Ali\n\n"
            "🔥 Python Developer\n"
            "📍 Ташкент\n"
            "💼 4 года опыта\n"
            "🛠 FastAPI • Django • PostgreSQL"
        ),

        "specialist_john": (
            "👨‍💻 John\n\n"
            "⚛ React Developer\n"
            "📍 Ташкент\n"
            "💼 3 года опыта\n"
            "🛠 React • TypeScript • Next.js"
        ),

        "specialist_mike": (
            "👨‍💻 Mike\n\n"
            "☁ DevOps Engineer\n"
            "📍 Ташкент\n"
            "💼 5 лет опыта\n"
            "🛠 Docker • CI/CD • AWS"
        )
    }

    await smart_edit(
        callback,
        specialists.get(
            callback.data,
            "❌ Специалист не найден."
        ),
        back_to_specialists
    )

    await callback.answer()


# ================= BACK PROFILE =================
@router.callback_query(F.data == "back_profile")
async def back_profile(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "👤 Личный кабинет\n\n"
            "Выберите раздел:"
        ),
        profile_menu
    )

    await callback.answer()


# ================= BACK TO MENU =================
@router.callback_query(F.data == "back_to_guest_menu")
async def back_guest(
    callback: CallbackQuery,
    state: FSMContext
):

    data = await state.get_data()

    if data.get("is_auth"):

        await smart_edit(
            callback,
            (
                "👤 Личный кабинет\n\n"
                "Выберите раздел:"
            ),
            profile_menu
        )

    else:

        await smart_edit(
            callback,
            (
                "👀 Гостевой режим\n\n"
                "Выберите раздел:"
            ),
            guest_menu
        )

    await callback.answer()


# ================= BACK COMPANIES =================
@router.callback_query(F.data == "back_to_companies")
async def back_companies(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "🏢 Компании\n\n"
            "Выберите компанию:"
        ),
        companies_menu
    )

    await callback.answer()


# ================= BACK VACANCIES =================
@router.callback_query(F.data == "back_to_vacancies")
async def back_vacancies(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "💼 Вакансии\n\n"
            "Выберите вакансию:"
        ),
        vacancies_menu
    )

    await callback.answer()


# ================= BACK SPECIALISTS =================
@router.callback_query(F.data == "back_to_specialists")
async def back_specialists(callback: CallbackQuery):

    await smart_edit(
        callback,
        (
            "👨‍💻 Специалисты\n\n"
            "Выберите специалиста:"
        ),
        specialists_menu
    )

    await callback.answer()
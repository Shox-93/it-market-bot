from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)


# ================= ГЛАВНОЕ МЕНЮ =================
guest_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="🏢 Компании",
                callback_data="guest_companies"
            )
        ],

        [
            InlineKeyboardButton(
                text="💼 Вакансии",
                callback_data="guest_vacancies"
            )
        ],

        [
            InlineKeyboardButton(
                text="🔎 Поиск вакансий",
                callback_data="search_vacancy"
            )
        ],

        [
            InlineKeyboardButton(
                text="👨‍💻 Специалисты",
                callback_data="guest_specialists"
            )
        ]
    ]
)


# ================= КОМПАНИИ =================
companies_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="Udevs",
                callback_data="company_udevs"
            )
        ],

        [
            InlineKeyboardButton(
                text="EPAM Uzbekistan",
                callback_data="company_epam"
            )
        ],

        [
            InlineKeyboardButton(
                text="Exadel",
                callback_data="company_exadel"
            )
        ],

        [
            InlineKeyboardButton(
                text="Uzinfocom",
                callback_data="company_uzinfocom"
            )
        ],

        [
            InlineKeyboardButton(
                text="IT Park",
                callback_data="company_itpark"
            )
        ],

        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="back_to_guest_menu"
            )
        ]
    ]
)


# ================= ВАКАНСИИ =================
vacancies_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="Python Backend Developer",
                callback_data="vacancy_python"
            )
        ],

        [
            InlineKeyboardButton(
                text="React Developer",
                callback_data="vacancy_react"
            )
        ],

        [
            InlineKeyboardButton(
                text="UI/UX Designer",
                callback_data="vacancy_uiux"
            )
        ],

        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="back_to_guest_menu"
            )
        ]
    ]
)


# ================= КАРТОЧКА ВАКАНСИИ =================
guest_apply_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="❤️ В избранное",
                callback_data="add_favorite"
            )
        ],

        [
            InlineKeyboardButton(
                text="📩 Откликнуться",
                callback_data="guest_apply"
            )
        ],

        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="back_to_vacancies"
            )
        ]
    ]
)


# ================= СПЕЦИАЛИСТЫ =================
specialists_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="Ali - Python Developer",
                callback_data="specialist_ali"
            )
        ],

        [
            InlineKeyboardButton(
                text="John - React Developer",
                callback_data="specialist_john"
            )
        ],

        [
            InlineKeyboardButton(
                text="Mike - DevOps Engineer",
                callback_data="specialist_mike"
            )
        ],

        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="back_to_guest_menu"
            )
        ]
    ]
)


# ================= SEARCH BACK =================
search_back_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="back_profile"
            )
        ]
    ]
)


# ================= НАЗАД =================
back_to_companies = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="guest_companies"
            )
        ]
    ]
)

back_to_vacancies = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="guest_vacancies"
            )
        ]
    ]
)

back_to_specialists = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅ Назад",
                callback_data="guest_specialists"
            )
        ]
    ]
)
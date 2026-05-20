from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

profile_menu = InlineKeyboardMarkup(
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
                text="👨‍💻 Специалисты",
                callback_data="guest_specialists"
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
                text="📂 Мои отклики",
                callback_data="my_responses"
            )
        ],

        [
            InlineKeyboardButton(
                text="❤️ Избранное",
                callback_data="favorites"
            )
        ],

        [
            InlineKeyboardButton(
                text="📝 Мои заявки",
                callback_data="my_orders"
            )
        ],

        [
            InlineKeyboardButton(
                text="⚙ Настройки",
                callback_data="settings"
            )
        ],

        [
            InlineKeyboardButton(
                text="🚪 Выйти",
                callback_data="logout"
            )
        ]
    ]
)
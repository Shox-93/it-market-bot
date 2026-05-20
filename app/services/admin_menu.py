from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

admin_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="➕ Добавить вакансию",
                callback_data="admin_add_vacancy"
            )
        ],

        [
            InlineKeyboardButton(
                text="📋 Все вакансии",
                callback_data="admin_all_vacancies"
            )
        ],

        [
            InlineKeyboardButton(
                text="📨 Все отклики",
                callback_data="admin_responses"
            )
        ],

        [
            InlineKeyboardButton(
                text="🗑 Удалить вакансию",
                callback_data="admin_delete_vacancy"
            )
        ]
    ]
)
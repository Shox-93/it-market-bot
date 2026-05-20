from aiogram.types import (
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

# ================= ОБЫЧНОЕ МЕНЮ =================
auth_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="👤 Войти как пользователь",
                callback_data="user_login"
            )
        ],

        [
            InlineKeyboardButton(
                text="👀 Войти как гость",
                callback_data="guest_login"
            )
        ]
    ]
)


# ================= АДМИН МЕНЮ =================
admin_auth_menu = InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(
                text="👤 Войти как пользователь",
                callback_data="user_login"
            )
        ],

        [
            InlineKeyboardButton(
                text="👀 Войти как гость",
                callback_data="guest_login"
            )
        ],

        [
            InlineKeyboardButton(
                text="🔧 Администратор",
                callback_data="admin_login"
            )
        ]
    ]
)
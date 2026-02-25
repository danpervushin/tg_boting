from pyrogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup


import buttons
main = ReplyKeyboardMarkup(
    [
        [buttons.datetime, buttons.time, buttons.date], [buttons.help]
    ],
    resize_keyboard=True
)


# inline кнопки
buttons_inline = InlineKeyboardMarkup(
    [
        [buttons.inline_button_1, buttons.inline_button_2],
        [buttons.inline_button_3]
    ]
)

from pyrogram.types import KeyboardButton, InlineKeyboardButton
from pyrogram import emoji


datetime = KeyboardButton(f"{emoji.ALARM_CLOCK} Дата/Время")
date = KeyboardButton(f"{emoji.CALENDAR} Дата")
time = KeyboardButton(f"{emoji.TIMER_CLOCK} Время")
help = KeyboardButton(f"{emoji.GEAR} Помощь")


#inlane кнопки
inline_button_1 = InlineKeyboardButton("Telegram", callback_data="button1")
inline_button_2 = InlineKeyboardButton("Yandex", callback_data="button2")
inline_button_3 = InlineKeyboardButton("Google", callback_data="longbutton3")
# catapi = InlineKeyboardButton("cat api", callback_data='cat_api')
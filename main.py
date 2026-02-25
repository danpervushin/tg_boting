import datetime


from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery, ForceReply

from cat_api import get_random_cat_url
from custom_filters import button_filter, reply_text_filter # inline_button_filter,
from work_db import show_all, insert_film
import config
import keyboards
import buttons



bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="test_dpgeek_bot"
)


@bot.on_message(filters=filters.command("age"))
async def age(client: Client, message: Message):
    await message.reply(
        text="Введите возраст: ",
        reply_markup=ForceReply(True)
    )


@bot.on_message(filters=filters.reply & reply_text_filter("Введите возраст:"))
async def film_answer(client: Client, message: Message):
    insert_film(name=message.text)
    all_films = show_all()
    await message.reply(all_films)

@bot.on_message(filters=filters.command("input")) # /input Человек - паук
async def input_film(client: Client, message: Message):
    user_input = message.text.split()
    film_name_list = user_input[1:]
    film_name = " ".join(film_name_list)
    insert_film(name=film_name)

    films = show_all()

    await message.reply(f"Все фильмы - {films}")


@bot.on_message(filters=filters.command("show")) # /input Человек - паук
async def show(client: Client, message: Message):
    films = show_all()
    await message.reply(f"Все фильмы - {films}")



@bot.on_callback_query()
async def all_isinstes(client: Client, qvery: CallbackQuery):
    await qvery.message.reply("Yes")



@bot.on_message(filters=filters.command("help") | button_filter(buttons.help))
async def help(client: Client, message: Message):
    commands = await client.get_bot_commands()
    text_commands = "Список доступных команд:\n\n"
    for command in commands:
        text_commands += f"/{command.command} - {command.description}\n"
    await message.reply(text_commands)



@bot.on_message(filters=filters.command("calc"))
async def calc(client: Client, message: Message):
    user_message = message.text.split()

    try:
        num_a = int(user_message[1])
        num_b = int(user_message[3])
        operation = user_message[2]

        if operation == "+":
            await message.reply(f"{num_a} + {num_b} = {num_a + num_b}")
        elif operation == "-":
            await message.reply(f"{num_a} - {num_b} = {num_a - num_b}")
        elif operation == "*":
            await message.reply(f"{num_a} * {num_b} = {num_a * num_b}")
        elif operation == "/":
            await message.reply(f"{num_a} / {num_b} = {num_a / num_b}")
    except:
        await message.reply(f"ПРИМЕР: /calc 2 + 2")


@bot.on_message(filters=filters.command("cat"))
async def cat(client: Client, message: Message):
    res = get_random_cat_url()
    print(res)
    await message.reply(f"Рандомный котик\n{res}")


@bot.on_message(filters=filters.command("start"))
async def start(client: Client, message: Message):
    await message.reply(f'Привет, {message.from_user.first_name}', reply_markup=keyboards.main)
    await message.reply("Крутое приложение!", reply_markup=keyboards.buttons_inline)


@bot.on_message(filters=filters.command("datetime") | button_filter(buttons.datetime))
async def date_time(client: Client, message: Message):
    date = datetime.datetime.now().date()
    time = datetime.datetime.now().time()
    await message.reply(f"date: {date} time: {time}")


@bot.on_message(filters=filters.command("date") | button_filter(buttons.date))
async def date(client: Client, message: Message):
    date = datetime.datetime.now().date()
    await message.reply(f"date: {date}")


@bot.on_message(filters=filters.command("time") | button_filter(buttons.time))
async def time(client: Client, message: Message):
    time = datetime.datetime.now().time()
    await message.reply(f"time: {time}")


@bot.on_message()
async def echo(client: Client, message: Message):
    await message.reply("Я не знаю такую команду")


bot.run()
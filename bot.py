import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, InputFile
from aiogram.filters import Command

TOKEN = "8631725881:AAFW8uvcgs5gWxsnHNv-z_ybj3EN_GeKw1U"
bot = Bot(token=TOKEN)
dp = Dispatcher()

user_custom = {}

# --- Главное меню ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("📢 Перейти в канал", callback_data="channel"),
        InlineKeyboardButton("🛍 Купить подписчиков", callback_data="buy"),
        InlineKeyboardButton("❓ Помощь", callback_data="help")
    )
    photo = InputFile("Start.jpg")
    await message.answer_photo(
        photo=photo,
        caption=f"""👾 Добро пожаловать в CHEVIP! 👾

Привет, {message.from_user.first_name}! 💥

❤️‍🔥 Здесь есть: ❤️‍🔥
🚀 Покупка подписчиков, просмотров и лайков
🛍 Доступные цены
🌐 Быстрый переход в канал

👇 Выбери действие 👇""",
        reply_markup=kb
    )

# --- Помощь ---
@dp.callback_query(lambda c: c.data == "help")
async def help_menu(call: types.CallbackQuery):
    await call.message.answer(
        """📖 Инструкция по заказу:

1️⃣ Выбери платформу  
2️⃣ Выбери услугу  
3️⃣ Выбери количество  
4️⃣ Скопируй текст  
5️⃣ Напиши менеджеру 👩‍💻 @elbukaevaa

⬅ Назад для возврата"""
    )

# --- Канал с загрузкой ---
@dp.callback_query(lambda c: c.data == "channel")
async def channel(call: types.CallbackQuery):
    msg = await call.message.answer("❤️‍🔥 Подготовка перехода в канал ❤️‍🔥\nЗагрузка: 0%")
    for i in range(0, 101, 10):
        await asyncio.sleep(0.05)
        await bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=msg.message_id,
            text=f"❤️‍🔥 Подготовка перехода в канал ❤️‍🔥\nЗагрузка: {i}%"
        )
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton("👉 Перейти", url="https://t.me/themeloveee"),
        InlineKeyboardButton("⬅ Назад", callback_data="back")
    )
    await bot.edit_message_text(
        chat_id=call.message.chat.id,
        message_id=msg.message_id,
        text="Добро пожаловать в канал! 👇",
        reply_markup=kb
    )

# --- Меню платформ ---
@dp.callback_query(lambda c: c.data == "buy")
async def platforms(call: types.CallbackQuery):
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("YouTube", callback_data="yt"),
        InlineKeyboardButton("TikTok", callback_data="tt"),
        InlineKeyboardButton("Instagram", callback_data="inst"),
        InlineKeyboardButton("Telegram", callback_data="tg"),
        InlineKeyboardButton("⬅ Назад", callback_data="back")
    )
    photo = InputFile("plat.jpg")
    await call.message.answer_photo(photo=photo, caption="👇 Выбери платформу 👇", reply_markup=kb)

# --- Меню услуг ---
@dp.callback_query(lambda c: c.data in ["yt","tt","inst","tg"])
async def service_menu(call: types.CallbackQuery):
    platform = call.data
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("Подписчики", callback_data=f"{platform}_sub"),
        InlineKeyboardButton("Просмотры", callback_data=f"{platform}_view"),
        InlineKeyboardButton("Лайки", callback_data=f"{platform}_like"),
        InlineKeyboardButton("⬅ Назад", callback_data="buy")
    )
    await call.message.answer(f"Выбери услугу для {platform} 👇", reply_markup=kb)

# --- Меню количества ---
@dp.callback_query(lambda c: "_sub" in c.data or "_view" in c.data or "_like" in c.data)
async def amount_menu(call: types.CallbackQuery):
    parts = call.data.split("_")
    platform, service = parts[0], parts[1]
    kb = InlineKeyboardMarkup(row_width=2)
    kb.add(
        InlineKeyboardButton("100", callback_data=f"{platform}_{service}_100"),
        InlineKeyboardButton("500", callback_data=f"{platform}_{service}_500"),
        InlineKeyboardButton("1000", callback_data=f"{platform}_{service}_1000"),
        InlineKeyboardButton("2500", callback_data=f"{platform}_{service}_2500"),
        InlineKeyboardButton("5000", callback_data=f"{platform}_{service}_5000"),
        InlineKeyboardButton("Свое", callback_data=f"{platform}_{service}_custom"),
        InlineKeyboardButton("⬅ Назад", callback_data="buy")
    )
    photo = InputFile("kol.jpg")
    await call.message.answer_photo(photo=photo, caption="Выберите количество 🤏", reply_markup=kb)

# --- Финальный текст ---
@dp.callback_query(lambda c: c.data.count("_") == 2 and c.data.split("_")[2].isdigit())
async def final_amount(call: types.CallbackQuery):
    platform, service, amount = call.data.split("_")
    text = f"""🌐 Платформа: {platform}  
🚀 Услуга: {service}  
👥 Количество: {amount}  

❗Скопируй текст нажав❗
Я выбрал {platform} {service} {amount}  
Сколько стоит?"""
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(InlineKeyboardButton("✍️ Написать менеджеру", url="https://t.me/elbukaevaa"))
    await call.message.answer(text, reply_markup=kb)

# --- Своё количество ---
@dp.callback_query(lambda c: c.data.endswith("_custom"))
async def custom_amount(call: types.CallbackQuery):
    platform, service = call.data.split("_")[0], call.data.split("_")[1]
    user_custom[call.from_user.id] = (platform, service)
    await call.message.answer("Напиши своё количество:")

@dp.message()
async def handle_custom(message: types.Message):
    if message.from_user.id in user_custom:
        platform, service = user_custom.pop(message.from_user.id)
        text = f"""🌐 Платформа: {platform}  
🚀 Услуга: {service}  
👥 Количество: {message.text}  

❗Скопируй текст нажав❗
Я выбрал {platform} {service} {message.text}  
Сколько стоит?"""
        kb = InlineKeyboardMarkup(row_width=1)
        kb.add(InlineKeyboardButton("✍️ Написать менеджеру", url="https://t.me/elbukaevaa"))
        await message.answer(text, reply_markup=kb)

# --- Назад ---
@dp.callback_query(lambda c: c.data == "back")
async def go_back(call: types.CallbackQuery):
    await cmd_start(call.message)

if __name__ == "__main__":
    import asyncio
    asyncio.run(dp.start_polling(bot))
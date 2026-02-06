import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

TOKEN = "8563341646:AAH3qu7d-bb4S5djkeNu5CpsW0ofyC4fU-s"
ADMIN_CHAT_ID = -1003795210063  # Admin guruh ID
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Menyu tugmasi
menu_kb = types.InlineKeyboardMarkup(
    inline_keyboard=[
        [types.InlineKeyboardButton(
            text="🛒 Menuga marhamat",
            url="https://incredible-stardust-c2a005.netlify.app/"
        )]
    ]
)

# Telefon tugmasi
phone_kb = types.ReplyKeyboardMarkup(
    keyboard=[
        [types.KeyboardButton(text="📱 Telefon raqamni yuborish", request_contact=True)]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "🎉 HUSH KELIBSIZ!\nRo‘yxatdan o‘tish uchun telefon raqamingizni yuboring:",
        reply_markup=phone_kb
    )

@dp.message(lambda m: m.contact is not None)
async def get_contact(message: types.Message):
    phone = message.contact.phone_number
    await message.answer(f"{phone} tasdiqlandi ✅")
    await message.answer("🛒 Menuga marhamat:", reply_markup=menu_kb)

@dp.message()
async def get_text_phone(message: types.Message):
    text = message.text.strip()
    if text.startswith("+998") and text[1:].isdigit():
        await message.answer(f"{text} tasdiqlandi ✅")
        await message.answer("🛒 Menuga marhamat:", reply_markup=menu_kb)

# Buyurtma tasdiqlash
async def send_order(phone, orders, user_id):
    text = "✅ Buyurtma tasdiqlandi!\n"
    text += f"Telefon: {phone}\nBuyurtmalar:\n"
    total = 0
    for item in orders:
        summa = item['qty'] * item['price']
        total += summa
        text += f"{item['name']} ×{item['qty']} = {summa} so‘m\n"
    text += f"Umumiy: {total} so‘m"

    # Mijozga
    await bot.send_message(user_id, text)

    # Admin guruhga
    await bot.send_message(ADMIN_CHAT_ID, "✅ Buyurtma tushdi\n" + text)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
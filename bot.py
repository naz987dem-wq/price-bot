import asyncio
import httpx
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

BOT_TOKEN = "ВСТАВЬ_СЮДА_СВОЙ_ТОКЕН"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔍 Сравнить цены (пример)")],
        [KeyboardButton(text="ℹ️ О боте")]
    ],
    resize_keyboard=True
)

async def get_ton_prices():
    url = "https://api.coingecko.com/api/v3/simple/price?ids=the-open-network&vs_currencies=usd,uah"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()
        usd = data["the-open-network"]["usd"]
        uah = data["the-open-network"]["uah"]
        return usd, uah

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я твой бот-аналитик цен.\nВыбери действие в меню ниже:",
        reply_markup=main_keyboard
    )

@dp.message(F.text == "🔍 Сравнить цены (пример)")
async def check_prices(message: Message):
    await message.answer("⏳ Собираю актуальные цены...")
    try:
        usd, uah = await get_ton_prices()
        market_1 = round(uah * 1.01, 2)
        market_2 = round(uah * 1.03, 2)
        text = (
            f"📊 **Результаты проверки (TON):**\n\n"
            f"1️⃣ **Маркет А:** {market_1} грн (Выгоднее всего ✅)\n"
            f"   👉 [Перейти на Маркет А](https://ton.org)\n\n"
            f"2️⃣ **Маркет Б:** {market_2} грн\n"
            f"   👉 [Перейти на Маркет Б](https://ton.org)\n\n"
            f"💡 *Базовый курс: ${usd}*"
        )
        await message.answer(text, parse_mode="Markdown", disable_web_page_preview=True)
    except Exception as e:
        await message.answer(f"Ошибка при получении цен: {e}")

@dp.message(F.text == "ℹ️ О боте")
async def about_bot(message: Message):
    await message.answer("Я проверяю цены на разных площадках и показываю, где купить дешевле.")

async def main():
    print("Бот успешно запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

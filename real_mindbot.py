import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
import g4f

# Faqat Telegram Tokeningizni yozing, AI kalit shart emas!
TELEGRAM_TOKEN = "8530925411:AAGo79rp1vZCsroJsvGs2NvYBUa8zSE0-LE"

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: types.Message):
    await message.answer("Salom! Men mutlaqo cheksiz rejimda ishlaydigan MindBotman.")

@dp.business_message()
async def business_message_handler(business_message: types.Message):
    try:
        # Bepul va cheklovsiz AI provayderi orqali javob olish
        response = await g4f.ChatCompletion.create_async(
            model=g4f.models.default, # Eng barqaror bepul modelni avtomatik tanlaydi
            messages=[{"role": "user", "content": business_message.text}],
        )
        
       # Sizning nomingizdan shaxsiy chatda javob qaytarish
        await business_message.answer(text=str(response))
        print(f"Xabarga bepul javob yuborildi: {business_message.text}")
        
    except Exception as e:
        print(f"Xatolik yuz berdi: {e}")

async def main():
    print("MindBot BEPUL va CHEKSIZ rejimda ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
import os
import yt_dlp
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "8886916011:AAHi7MKWwdeRbpNrD555IpMcmRdSYchbOVQ "

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=['start'])
async def start(message: types.Message):
    await message.answer(
        "🎬 Komil Insta Bot\n\n"
        "Instagram yoki boshqa video link yuboring."
    )

@dp.message_handler()
async def download(message: types.Message):
    url = message.text

    try:
        await message.answer("📥 Video yuklanmoqda...")

        ydl_opts = {
            'outtmpl': 'video.%(ext)s',
            'format': 'mp4'
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        for file in os.listdir():
            if file.endswith(".mp4"):
                with open(file, "rb") as video:
                    await message.answer_video(video)

                os.remove(file)
                return

    except Exception as e:
        await message.answer(f"❌ Xato: {e}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True) 

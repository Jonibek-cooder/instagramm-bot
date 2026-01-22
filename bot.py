import logging
import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, InputFile
from aiogram.filters import Command, Text
import instaloader

logging.basicConfig(level=logging.INFO)

# Token to'g'ridan-to'g'ri shu yerda
API_TOKEN = "8405076051:AAF2FSoiZymcBKL7rADSQpwnsEUJbu2wPW4"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Instaloader sozlamasi
L = instaloader.Instaloader(
    download_videos=True,
    download_video_thumbnails=False,
    download_geotags=False,
    download_comments=False,
    save_metadata=False,
    post_metadata_txt_pattern=""
)

# /start komandasi
@dp.message(Command("start"))
async def start(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Tasdiqlash ✅", callback_data="verify")]
        ]
    )

    await message.answer(
        "Assalomu alaykum! Botimizga Xush kelibsiz.\n"
        "Siz bot orqali quyidagilarni yuklab olishingiz mumkin:\n"
        "> Instagram - post, stories, reels\n\n"
        "Botdan foydalanish uchun quyidagi kanallarga obuna bo'ling:\n"
        "1. https://t.me/premium_channel_official\n"
        "2. https://t.me/qaxxorvusa",
        reply_markup=keyboard
    )

# Tasdiqlash tugmasi bosilganda
@dp.callback_query(Text("verify"))
async def verify(callback: types.CallbackQuery):
    await callback.message.answer("Obuna tasdiqlandi ✅\n\nEndi Instagram video havolasini yuboring:")
    await callback.answer()

# Havola kelganda
@dp.message()
async def handle_link(message: types.Message):
    url = message.text.strip()

    await message.reply("Yuklanmoqda ⏳, iltimos kuting...")

    try:
        shortcode = url.split("/")[-2]

        post = instaloader.Post.from_shortcode(L.context, shortcode)

        L.download_post(post, target=".")

        video_file = None
        for file in os.listdir("."):
            if file.endswith(".mp4"):
                video_file = file
                break

        if not video_file:
            await message.reply("Video topilmadi 😕")
            return

        await message.reply_video(video=InputFile(video_file))

        os.remove(video_file)

    except Exception as e:
        await message.reply(f"Xatolik yuz berdi: {e}")

# Botni ishga tushirish
if __name__ == "__main__":
    asyncio.run(dp.start_polling())

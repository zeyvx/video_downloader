import yt_dlp
from aiogram.types import Message
from aiogram import Router, F
import asyncio
from aiogram.types import FSInputFile
import os

router = Router()

def get_info(url):
    try:
        with yt_dlp.YoutubeDL() as ydl:
            return ydl.extract_info(url, download=False)
    except Exception:
        return None

def download_video(url):
    ydl_opts = {
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        "outtmpl": "downloads/%(id)s.%(ext)s",
        "quiet": True,
        "no_warnings": True,
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return ydl.prepare_filename(info)


    
@router.message(F.text.startswith(("http://", "https://")))
async def download(message: Message):
    url = message.text
    info = await asyncio.to_thread(get_info, url)

    if info is None:
        await message.answer("Не удалось распознать ссылку")
        return

    await message.answer("Начинаю скачивание...")

    path = await asyncio.to_thread(download_video, url)

    video = FSInputFile(path)

    await message.bot.send_video(
    chat_id=message.chat.id,
    video=FSInputFile(path),
    request_timeout=300
    )

# Video Downloader Bot

A Telegram bot that downloads videos from supported links and sends the resulting file directly in chat.

## Features
- Accept video links in Telegram
- Retrieve video information
- Download available video and audio streams
- Send the downloaded video back to the user

## Tech stack
- Python
- aiogram 3
- yt-dlp

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file and add your Telegram bot token:
   `BOT_TOKEN=your_token`
3. Run the bot: `python bot.py`

Availability depends on the source platform and its restrictions.

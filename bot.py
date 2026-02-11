from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import yt_dlp
import os

TOKEN = "8337719092:AAEBayPDdMscKLjNtK_LEZONbdfi_aQ1Mks"

async def download_youtube(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    await update.message.reply_text("Downloading... ⏳")

    ydl_opts = {
        'format': 'best',
        'outtmpl': 'video.%(ext)s'
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        # Find downloaded file
        for file in os.listdir():
            if file.startswith("video"):
                await update.message.reply_video(video=open(file, "rb"))
                os.remove(file)
                break

    except Exception as e:
        await update.message.reply_text("Failed to download 😅")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_youtube))

app.run_polling()

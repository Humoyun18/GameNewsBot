from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import feedparser
from deep_translator import GoogleTranslator


TOKEN = "8703321902:AAEF11xxJPALfWaX4yY2bjmPJ2DYfUn7-i8"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎮 Game News UZ bot ishga tushdi!\n\n"
        "Buyruqlar:\n"
        "/news - so‘nggi o‘yin yangiliklari"
    )


async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):

    rss_url = "https://www.gamespot.com/feeds/mashup/"

    feed = feedparser.parse(rss_url)

    translator = GoogleTranslator(
        source="en",
        target="uz"
    )


    await update.message.reply_text(
        "⏳ Yangiliklar yuklanmoqda..."
    )


    for item in feed.entries[:5]:

        title = item.title

        try:
            translated_title = translator.translate(title)
        except:
            translated_title = title


        image = None


        if hasattr(item, "media_content"):
            image = item.media_content[0]["url"]

        elif hasattr(item, "enclosures") and item.enclosures:
            image = item.enclosures[0]["url"]


        text = (
            "🎮 Game News UZ\n\n"
            f"🔥 {translated_title}\n\n"
            "🌐 Manba: GameSpot"
        )


        if image:
            await update.message.reply_photo(
                photo=image,
                caption=text
            )

        else:
            await update.message.reply_text(text)



app = Application.builder().token(TOKEN).build()


app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("news", news))


print("🤖 Game News UZ bot ishlayapti...")


app.run_polling()
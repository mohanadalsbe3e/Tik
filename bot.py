import telebot
import requests
import os

# توكن البوت من المتغيرات البيئية
BOT_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(BOT_TOKEN)

# دالة تحميل رابط الفيديو من تيك توك
def download_tiktok(url):
    api_url = "https://tikwm.com/api/"
    params = {"url": url}
    try:
        response = requests.get(api_url, params=params)
        data = response.json()
        if data.get("data") and data["data"].get("play"):
            return data["data"]["play"]
    except Exception as e:
        print("خطأ:", e)
        return None
    return None

# عند استقبال أي رسالة
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    text = message.text
    if "tiktok.com" in text:
        bot.send_message(message.chat.id, "جاري تحميل الفيديو...")
        video_url = download_tiktok(text)
        if video_url:
            bot.send_video(message.chat.id, video=video_url)
        else:
            bot.send_message(message.chat.id, "تعذر تحميل الفيديو. تأكد من الرابط.")
    else:
        bot.send_message(message.chat.id, "أرسل رابط فيديو من تيك توك فقط.")

# تشغيل البوت
print("Bot is running...")
bot.polling()

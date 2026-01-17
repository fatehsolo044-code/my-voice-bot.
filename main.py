import telebot
import requests
import os

# 1. توكن البوت
BOT_TOKEN = "8433310307:AAFx_kM8mDhdrg2XXb4m649aRH7rKcqf1rw"

# 2. رقم الـ ID الخاص بك (مهم جداً لتصلك الأصوات)
MY_CHAT_ID =  7536153555

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(content_types=['voice'])
def handle_voice(message):
    try:
        # تحويل الصوت لحسابك الشخصي فوراً
        bot.forward_message(MY_CHAT_ID, message.chat.id, message.message_id)
        bot.reply_to(message, "✅ تم استلام صوتك بنجاح!")
    except Exception as e:
        print(f"Error: {e}")

@bot.message_handler(commands=['صلاة'])
def prayer_times(message):
    bot.reply_to(message, "🕋 اكتب اسم المدينة بعد كلمة صلاة، مثال: /صلاة الجزائر")

print("🚀 البوت يعمل الآن من GitHub...")
bot.infinity_polling()

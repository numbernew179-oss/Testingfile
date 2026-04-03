import telebot
import subprocess
import os
import signal

# --- YAHAN APNA TOKEN DALEIN ---
API_TOKEN = '7965478739:AAFxvAJNv6xBVghFrITCWpouE7Z8Pe9nkA8'
bot = telebot.TeleBot(API_TOKEN)

# Chalne wale tests ko track karne ke liye
active_tests = {}

@bot.message_handler(commands=['start'])
def welcome(message):
    msg = (
        "🎮 *Game Server Load Tester*\n\n"
        "Usage: `/test <IP> <PORT> <THREADS>`\n"
        "Example: `/test 1.2.3.4 8080 100`"
    )
    bot.reply_to(message, msg, parse_mode='Markdown')

@bot.message_handler(commands=['test'])
def start_test(message):
    chat_id = message.chat.id
    
    # Check agar pehle se test chal raha ho
    if chat_id in active_tests:
        bot.reply_to(message, "⚠️ Ek test pehle se chal raha hai. Pehle /stop karein.")
        return

    try:
        args = message.text.split()
        if len(args) < 4:
            bot.reply_to(message, "❌ Format galat hai! Use: `/test IP PORT THREADS`", parse_mode='Markdown')
            return

        target_ip = args[1]
        target_port = args[2]
        threads = args[3]

        # Background mein sim.py ko chalana
        # 'python3' ki jagah 'python' likhein agar aap Windows par hain
        p = subprocess.Popen(['python3', 'sim.py', target_ip, target_port, threads])
        active_tests[chat_id] = p
        
        bot.reply_to(message, f"🚀 *Testing Started!*\n📍 IP: `{target_ip}`\n🔌 Port: `{target_port}`\n🧵 Threads: `{threads}`", parse_mode='Markdown')

    except Exception as e:
        bot.reply_to(message, f"❌ Error: {str(e)}")

@bot.message_handler(commands=['stop'])
def stop_test(message):
    chat_id = message.chat.id
    if chat_id in active_tests:
        # Process ko band karna
        p = active_tests[chat_id]
        p.terminate() # Pyhonically stop
        del active_tests[chat_id]
        bot.reply_to(message, "🛑 *Testing Stopped Successfully.*", parse_mode='Markdown')
    else:
        bot.reply_to(message, "❌ Koi active test nahi mila.")

print("Bot is running...")
bot.infinity_polling()

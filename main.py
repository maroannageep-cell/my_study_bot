import telebot
from telebot import types
import random
import os

# 1. التوكن والآيدي الخاص بك
TOKEN = '8295045430:AAF-RnF4z9Px6ckPVUz9Xlo6BUtGzXVDmrY'
MY_CHAT_ID = "6518814011" 

bot = telebot.TeleBot(TOKEN, threaded=True)

# قائمة النصائح
STUDY_TIPS = [
    "💡 نصيحة: اتبع قاعدة الـ 50/10؛ ادرس 50 دقيقة واسترح 10 دقائق.",
    "💡 نصيحة: أفضل طريقة للفهم هي محاولة شرح المعلومة لشخص آخر.",
    "💡 نصيحة: ابدأ دائماً بالمواد الصعبة في بداية يومك الدراسي.",
    "💡 نصيحة: التدوين اليدوي أفضل من الكتابة على الأجهزة للحفظ.",
    "💡 نصيحة: النوم الكافي (7-8 ساعات) يعيد ترتيب معلوماتك.",
    "💡 نصيحة: اشرب الماء بكثرة، فالدماغ يحتاج للترطيب للتركيز.",
    "💡 نصيحة: راجع ما درسته خلال 24 ساعة لتقليل النسيان.",
    "💡 نصيحة: خصص مكاناً للدراسة فقط، بعيداً عن السرير.",
    "💡 نصيحة: استخدم الخرائط الذهنية لربط الدروس ببعضها.",
    "💡 نصيحة: التوازن مهم؛ خصص وقتاً لراحتك وهواياتك."
]

def save_user(user_id):
    if not os.path.exists("users.txt"):
        with open("users.txt", "w") as f: f.write("")
    with open("users.txt", "r") as f:
        users = f.read().splitlines()
    if str(user_id) not in users:
        with open("users.txt", "a") as f:
            f.write(str(user_id) + "\n")

@bot.message_handler(commands=['start'])
def welcome(message):
    save_user(message.chat.id)
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    markup.add('نصيحة دراسية 🎓', 'فيديوهات انستجرام 📱', 'ملفات جامعية 📚', 'إرسال استفسار ❓')
    bot.send_message(message.chat.id, "أهلاً بك في بوت السلطان! اختر ما تريد من القائمة:", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    text = message.text

    # نظام "البحث عن الكلمة" لضمان عمل النصائح 100%
    if 'نصيحة' in text or 'نصائح' in text:
        bot.reply_to(message, random.choice(STUDY_TIPS))
        
    elif 'انستجرام' in text:
        url = "https://www.instagram.com/vzu8o?igsh=MWpxdWpkdDk1bTRoYQ=="
        bot.send_message(message.chat.id, f"📱 تابع حسابي الرسمي واليوميات الجامعية هنا:\n\n{url}")
        
    elif 'ملفات' in text:
        bot.send_message(message.chat.id, "قريباً سأرفع لكم هنا ملخصات حصرية ✍️.")
        
    elif 'استفسار' in text:
        msg = bot.send_message(message.chat.id, "اكتب استفسارك الآن وسأقوم بالرد عليك شخصياً 👇:")
        bot.register_next_step_handler(msg, forward_to_owner)

    elif text == "/bc" and str(message.chat.id) == MY_CHAT_ID:
        msg = bot.send_message(MY_CHAT_ID, "اكتب رسالة الإذاعة التي تريد إرسالها للجميع 👇:")
        bot.register_next_step_handler(msg, send_broadcast)

def send_broadcast(message):
    with open("users.txt", "r") as f:
        users = f.read().splitlines()
    for user_id in users:
        try:
            bot.send_message(user_id, message.text)
        except:
            pass
    bot.send_message(MY_CHAT_ID, "✅ تم الإرسال للجميع.")

def forward_to_owner(message):
    try:
        bot.send_message(MY_CHAT_ID, f"❓ استفسار جديد من: {message.from_user.first_name}\n\n{message.text}")
        bot.send_message(message.chat.id, "✅ تم إرسال استفسارك بنجاح.")
    except:
        bot.send_message(message.chat.id, "⚠️ خطأ في الإرسال.")

print("البوت يعمل الآن...")
bot.infinity_polling()

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8072962558:AAFW6-1xfYgdHBL9qeaL_j4yY4al_1MqqMk"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton("✅ Согласен", callback_data='agree'),
            InlineKeyboardButton("❌ Нет", callback_data='disagree'),
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "👋 Привет!\n\n"
        "Если вы хотите работать без вложений, нажмите кнопку *Согласен* или *Нет*.",
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'agree':
        await query.edit_message_text(
            text=(
                "💼 *Описание работы:*\n\n"
                "1️⃣ Вы находите заказчика, который нуждается в отзывах.\n"
                "2️⃣ Вы публикуете заказы в нашем канале, который мы вам предоставляем.\n"
                "3️⃣ Клиенты пишут вам, и вы объясняете им, как правильно написать отзыв.\n"
                "4️⃣ Вы самостоятельно назначаете цену за отзыв.\n\n"
                "💰 Например:\n"
                "• Заказчик платит 100 ₽ за отзыв.\n"
                "• Вы платите исполнителю 50 ₽.\n"
                "• Остальное — ваша прибыль.\n"
                "• При этом 15% с каждого выполненного отзыва вы отдаёте нам как комиссию.\n\n"
                "🔔 Комиссия начисляется только с реально выполненных и подтверждённых отзывов.\n\n"
                "📌 Если вы не можете найти заказчиков, мы пришлём бесплатный пример, где можно брать отзывы без вложений.\n\n"
                "💬 Для общения и вопросов присоединяйтесь к чату работников:\n"
                "👉 [Чат работников](https://t.me/+Z3K-xYr6Cxo4YjJi)\n\n"
                "📢 Канал с заказами:\n"
                "👉 [Канал Stellary2](https://t.me/Stellary2)\n\n"
                "📲 Связь с менеджером:\n"
                "👉 [@mashi_kss](https://t.me/mashi_kss)"
            ),
            parse_mode='Markdown'
        )
    else:
        await query.edit_message_text(text="Жаль, если передумаете, нажмите /start.")

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    app.run_polling()

if __name__ == '__main__':
    main()

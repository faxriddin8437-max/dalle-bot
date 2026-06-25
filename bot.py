import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    CallbackQueryHandler, ContextTypes, filters
)
from openai import OpenAI

# Logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# API clients
TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
openai_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

# User settings (xotira)
user_settings = {}

def get_user_settings(user_id: int) -> dict:
    if user_id not in user_settings:
        user_settings[user_id] = {
            "size": "1024x1024",
            "quality": "standard",
            "style": "vivid"
        }
    return user_settings[user_id]


# ─── /start ───────────────────────────────────────────────────
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎨 *Rasm Yaratuvchi Bot*\n\n"
        "Ishlash juda oddiy:\n"
        "• Menga rasm tavsifini yozing\n"
        "• Men DALL·E 3 orqali rasm yarataman\n\n"
        "📌 *Buyruqlar:*\n"
        "/start — Boshlash\n"
        "/settings — Sozlamalar\n"
        "/help — Yordam\n\n"
        "✏️ Birinchi rasmingiz uchun tavsif yozing!",
        parse_mode="Markdown"
    )


# ─── /help ────────────────────────────────────────────────────
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💡 *Maslahatlar:*\n\n"
        "Yaxshi natija uchun:\n"
        "• Ingliz tilida yozing\n"
        "• Batafsil tavsif bering\n\n"
        "*Misol:*\n"
        "_A snow leopard on Tian Shan mountains, golden hour, photorealistic, 8K_\n\n"
        "📐 *O'lchamlar:*\n"
        "• 1024×1024 — Kvadrat (standart)\n"
        "• 1792×1024 — Keng (landscape)\n"
        "• 1024×1792 — Baland (portrait)\n\n"
        "⚙️ Sozlamalar: /settings",
        parse_mode="Markdown"
    )


# ─── /settings ────────────────────────────────────────────────
async def settings(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    s = get_user_settings(user_id)

    keyboard = [
        [
            InlineKeyboardButton("📐 O'lcham", callback_data="menu_size"),
            InlineKeyboardButton("✨ Sifat", callback_data="menu_quality"),
        ],
        [
            InlineKeyboardButton("🎨 Uslub", callback_data="menu_style"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    size_label = {"1024x1024": "Kvadrat", "1792x1024": "Keng", "1024x1792": "Baland"}
    await update.message.reply_text(
        f"⚙️ *Joriy sozlamalar:*\n\n"
        f"📐 O'lcham: `{size_label.get(s['size'], s['size'])}`\n"
        f"✨ Sifat: `{s['quality'].upper()}`\n"
        f"🎨 Uslub: `{s['style'].capitalize()}`",
        parse_mode="Markdown",
        reply_markup=reply_markup
    )


# ─── Inline keyboard callbacks ────────────────────────────────
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = update.effective_user.id
    data = query.data

    # Size menu
    if data == "menu_size":
        keyboard = [
            [InlineKeyboardButton("◻️ Kvadrat (1024×1024)", callback_data="size_1024x1024")],
            [InlineKeyboardButton("▬ Keng (1792×1024)",     callback_data="size_1792x1024")],
            [InlineKeyboardButton("▮ Baland (1024×1792)",   callback_data="size_1024x1792")],
            [InlineKeyboardButton("⬅️ Orqaga",              callback_data="back_settings")],
        ]
        await query.edit_message_text("📐 O'lchamni tanlang:", reply_markup=InlineKeyboardMarkup(keyboard))

    # Quality menu
    elif data == "menu_quality":
        keyboard = [
            [InlineKeyboardButton("⚡ Standard (tez, arzon)", callback_data="quality_standard")],
            [InlineKeyboardButton("💎 HD (yuqori sifat)",     callback_data="quality_hd")],
            [InlineKeyboardButton("⬅️ Orqaga",                callback_data="back_settings")],
        ]
        await query.edit_message_text("✨ Sifatni tanlang:", reply_markup=InlineKeyboardMarkup(keyboard))

    # Style menu
    elif data == "menu_style":
        keyboard = [
            [InlineKeyboardButton("🔥 Vivid (yorqin, dramatik)", callback_data="style_vivid")],
            [InlineKeyboardButton("🌿 Natural (tabiiy, real)",   callback_data="style_natural")],
            [InlineKeyboardButton("⬅️ Orqaga",                  callback_data="back_settings")],
        ]
        await query.edit_message_text("🎨 Uslubni tanlang:", reply_markup=InlineKeyboardMarkup(keyboard))

    # Apply size
    elif data.startswith("size_"):
        user_settings[user_id]["size"] = data[5:]
        await query.edit_message_text(f"✅ O'lcham saqlandi: `{data[5:]}`", parse_mode="Markdown")

    # Apply quality
    elif data.startswith("quality_"):
        user_settings[user_id]["quality"] = data[8:]
        await query.edit_message_text(f"✅ Sifat saqlandi: `{data[8:].upper()}`", parse_mode="Markdown")

    # Apply style
    elif data.startswith("style_"):
        user_settings[user_id]["style"] = data[6:]
        await query.edit_message_text(f"✅ Uslub saqlandi: `{data[6:].capitalize()}`", parse_mode="Markdown")

    # Back to settings
    elif data == "back_settings":
        await settings_from_query(query, user_id)


async def settings_from_query(query, user_id):
    s = get_user_settings(user_id)
    keyboard = [
        [
            InlineKeyboardButton("📐 O'lcham", callback_data="menu_size"),
            InlineKeyboardButton("✨ Sifat", callback_data="menu_quality"),
        ],
        [InlineKeyboardButton("🎨 Uslub", callback_data="menu_style")],
    ]
    size_label = {"1024x1024": "Kvadrat", "1792x1024": "Keng", "1024x1792": "Baland"}
    await query.edit_message_text(
        f"⚙️ *Joriy sozlamalar:*\n\n"
        f"📐 O'lcham: `{size_label.get(s['size'], s['size'])}`\n"
        f"✨ Sifat: `{s['quality'].upper()}`\n"
        f"🎨 Uslub: `{s['style'].capitalize()}`",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ─── Rasm yaratish ────────────────────────────────────────────
async def generate_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    prompt = update.message.text.strip()
    s = get_user_settings(user_id)

    # Loading xabari
    msg = await update.message.reply_text("⏳ Rasm yaratilmoqda...")

    try:
        response = openai_client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size=s["size"],
            quality=s["quality"],
            style=s["style"],
            n=1,
        )
        image_url = response.data[0].url
        revised_prompt = response.data[0].revised_prompt

        await msg.delete()
        await update.message.reply_photo(
            photo=image_url,
            caption=(
                f"✅ *Rasm tayyor!*\n\n"
                f"📝 Asl: _{prompt[:100]}{'...' if len(prompt)>100 else ''}_\n\n"
                f"🔧 DALL·E qayta yozdi:\n_{revised_prompt[:200]}..._"
            ),
            parse_mode="Markdown"
        )

    except Exception as e:
        await msg.edit_text(f"❌ Xatolik: {str(e)}\n\nIltimos qayta urining.")
        logger.error(f"Error generating image: {e}")


# ─── Main ─────────────────────────────────────────────────────
def main():
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("settings", settings))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, generate_image))

    logger.info("Bot ishga tushdi!")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

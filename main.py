import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import os

BOT_TOKEN = "7618182560:AAHwuMW9bJO5rb_DHexrofAfz8MM0hFkmSk"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# ========== MENUS ==========
main_menu = [["Know AIChE", "AIChE Technical Products", "Academic"]]

know_aiche_menu = [
    ["Who We Are", "Our Mission"],
    ["Our Vision", "AIChE Official Accounts"],
    ["AIChE Mega Events", "AIChE Sponsor"],
    ["⬅️ Back", "🏠 Main Menu"]
]

tech_products_menu = [
    ["ATB", "Spark"],
    ["Capsuls", "Library"],
    ["⬅️ Back", "🏠 Main Menu"]
]

academic_levels_menu = [
    ["Level 1", "Level 2"],
    ["Level 3", "Level 4"],
    ["⬅️ Back", "🏠 Main Menu"]
]

semester_menu = [
    ["Semester 1", "Semester 2"],
    ["⬅️ Back", "🏠 Main Menu"]
]

# ========== SUBJECTS ==========
subjects = {
    "Level 1": [
        "Introduction to Petroleum Refining",
        "Fundamentals of Chemical Engineering",
        "Organic Chemistry"
    ],
    "Level 2": [
        "Petroleum Refining Engineering 1",
        "Crude Oil Evaluation",
        "Unit Operation 1",
        "Water Treatment"
    ],
    "Level 3 - Semester 1": [
        "Unit Operation 2",
        "Reactions",
        "Corrosion",
        "Introduction to Petroleum Engineering",
        "Petrochemicals 1"
    ],
    "Level 3 - Semester 2": [
        "Computer Applications",
        "Heat Transfer",
        "Petroleum Products Testing",
        "HYSYS",
        "Storage and Transportation",
        "Unit Processes"
    ],
    "Level 4 - Semester 1": [
        "Plant Design",
        "Pollution Control",
        "Design of Refining Equipment",
        "Process Control",
        "Petroleum Refining 2",
        "Operation Research in Chemical Engineering"
    ],
    "Level 4 - Semester 2": [
        "Furnace Design",
        "Petrochemicals 2",
        "Process Design",
        "Gas Engineering"
    ]
}

# ========== HANDLERS ==========

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to AIChE Suez Chapter Bot! 👋\nPlease choose an option below:",
        reply_markup=ReplyKeyboardMarkup(main_menu, resize_keyboard=True)
    )

async def send_subject_material(update: Update, level: str, semester: str, subject: str):
    base_dir = "materials"
    if level in ["Level 1", "Level 2"]:
        file_path = os.path.join(base_dir, level, f"{subject}.rar")
    else:
        file_path = os.path.join(base_dir, level, semester, f"{subject}.rar")

    if os.path.exists(file_path):
        await update.message.reply_document(document=open(file_path, "rb"))
    else:
        await update.message.reply_text(f"⚠️ Sorry, material for *{subject}* not found.", parse_mode="Markdown")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # === MAIN MENU ===
    if text == "Know AIChE":
        await update.message.reply_text(
            "Learn more about AIChE 👇",
            reply_markup=ReplyKeyboardMarkup(know_aiche_menu, resize_keyboard=True)
        )
        return

    elif text == "AIChE Technical Products":
        await update.message.reply_text(
            "Explore AIChE Technical Products 👇",
            reply_markup=ReplyKeyboardMarkup(tech_products_menu, resize_keyboard=True)
        )
        return

    elif text == "Academic":
        await update.message.reply_text(
            "Choose your academic level 👇",
            reply_markup=ReplyKeyboardMarkup(academic_levels_menu, resize_keyboard=True)
        )
        return
    
    # === KNOW AIChE SUBOPTIONS ===
    elif text == "Who We Are":
        photo_path = "photos/who_we_are.jpg"
        caption = "🌐 *Who We Are*\nAIChE Suez Chapter is a student organization dedicated to advancing chemical engineering through innovation, collaboration, and professional growth."
        await update.message.reply_photo(open(photo_path, "rb"), caption=caption, parse_mode="Markdown")

    elif text == "Our Mission":
        message = "🎯 *Our Mission*\nTo empower students with technical knowledge, leadership skills, and industrial exposure, preparing them to become future leaders in the energy and chemical industries."
        await update.message.reply_text(message, parse_mode="Markdown")

    elif text == "Our Vision":
        photo_path = "photos/our_vision.jpg"
        caption = "🚀 *Our Vision*\nTo create a strong, innovative community that connects academia with industry and contributes to sustainable energy solutions."
        await update.message.reply_photo(open(photo_path, "rb"), caption=caption, parse_mode="Markdown")

    elif text == "AIChE Official Accounts":
        message = (
            "📱 *Follow AIChE Official Accounts:*\n\n"
            "🌍 Website: [www.aiche.org](https://www.aiche.org)\n"
            "🔗 LinkedIn: [AIChE LinkedIn](https://www.linkedin.com/company/aiche)\n"
            "📸 Instagram: [@aicheorg](https://www.instagram.com/aicheorg)"
        )
        await update.message.reply_text(message, parse_mode="Markdown", disable_web_page_preview=True)

    elif text == "AIChE Mega Events":
        events = [
            ("photos/event1.jpg", "🔥 *Event 1:* AIChE Annual Conference\nA global gathering of chemical engineers sharing innovation and experience."),
            ("photos/event2.jpg", "⚗️ *Event 2:* Chem-E-Car Competition\nStudents design and operate cars powered by chemical reactions!"),
            ("photos/event3.jpg", "🎓 *Event 3:* Student Regional Conference\nConnect, compete, and grow with AIChE chapters worldwide."),
            ("photos/event4.jpg", "🌍 *Event 4:* Global Chemical Engineering Summit\nShaping the future of sustainable energy and materials."),
        ]
        # Send each event as a separate message
        for photo_path, caption in events:
            with open(photo_path, "rb") as photo:
                await update.message.reply_photo(photo, caption=caption, parse_mode="Markdown")

    elif text == "AIChE Sponsor":
        photo_path = "photos/sponsor.jpg"
        caption = "💼 *Our Sponsor*\nWe are proudly supported by industry leaders who share our vision of empowering future chemical engineers."
        await update.message.reply_photo(open(photo_path, "rb"), caption=caption, parse_mode="Markdown")

    # === TECHNICAL PRODUCTS ===
    elif text == "ATB":
        await update.message.reply_document(document=open("pdfs/ATB.pdf", "rb"))
    elif text == "Spark":
        await update.message.reply_document(document=open("pdfs/Spark.pdf", "rb"))
    elif text == "Capsuls":
        await update.message.reply_document(document=open("pdfs/Capsuls.pdf", "rb"))
    elif text == "Library":
        await update.message.reply_text("📚 Access our digital library:\n👉 https://drive.google.com/drive/folders/1xjaS-ok3c37gqg5Jq_IbYbOugASO_qCF")

    # === ACADEMIC ===
    elif text in ["Level 1", "Level 2", "Level 3", "Level 4"]:
        context.user_data["level"] = text
        if text in ["Level 1", "Level 2"]:
            subs = subjects[text]
            sub_menu = [[s] for s in subs] + [["⬅️ Back", "🏠 Main Menu"]]
            await update.message.reply_text(
                f"{text} subjects 👇",
                reply_markup=ReplyKeyboardMarkup(sub_menu, resize_keyboard=True)
            )
        else:
            await update.message.reply_text(
                f"You selected {text}. Choose a semester 👇",
                reply_markup=ReplyKeyboardMarkup(semester_menu, resize_keyboard=True)
            )

    elif text in ["Semester 1", "Semester 2"]:
        level = context.user_data.get("level")
        context.user_data["semester"] = text
        key = f"{level} - {text}"
        subs = subjects.get(key, [])
        sub_menu = [[s] for s in subs] + [["⬅️ Back", "🏠 Main Menu"]]
        await update.message.reply_text(
            f"{key} subjects 👇",
            reply_markup=ReplyKeyboardMarkup(sub_menu, resize_keyboard=True)
        )

    elif any(text in sublist for sublist in subjects.values()):
        level = context.user_data.get("level", "")
        semester = context.user_data.get("semester", "")
        await send_subject_material(update, level, semester, text)

    # === NAVIGATION ===
    elif text == "⬅️ Back":
        if "semester" in context.user_data:
            context.user_data.pop("semester")
            await update.message.reply_text(
                "Choose a semester 👇",
                reply_markup=ReplyKeyboardMarkup(semester_menu, resize_keyboard=True)
            )
        elif "level" in context.user_data:
            context.user_data.pop("level")
            await update.message.reply_text(
                "Choose your academic level 👇",
                reply_markup=ReplyKeyboardMarkup(academic_levels_menu, resize_keyboard=True)
            )
        else:
            await update.message.reply_text(
                "Main menu 👇",
                reply_markup=ReplyKeyboardMarkup(main_menu, resize_keyboard=True)
            )

    elif text == "🏠 Main Menu":
        context.user_data.clear()
        await update.message.reply_text(
            "Main menu 👇",
            reply_markup=ReplyKeyboardMarkup(main_menu, resize_keyboard=True)
        )

    else:
        await update.message.reply_text("Please choose an option from the menu below.")

# ========== RUN BOT ==========

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT, handle_message))
    logger.info("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()

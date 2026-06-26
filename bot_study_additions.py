# ============================================================
# BOT.PY — MINIMAL ADDITIONS TO WIRE IN study.py
# Apply these changes to your existing bot.py exactly as shown.
# ============================================================


# ── 1. Add this import near the top (after existing imports) ──────────────────

from study import (
    init_study, extract_knowledge,
    cmd_flashcard, cmd_mc, cmd_identify, cmd_tf,
    cmd_enum, cmd_search, cmd_answer,
    cmd_studystats, cmd_studydocs,
    QUIZ_STATE,
)


# ── 2. Call init_study right after ai_client is created ──────────────────────
#
#   ai_client = genai.Client(api_key=GEMINI_API_KEY)
#   init_study(bot, ai_client)          ← add this line
#


# ── 3. Modify handle_done_saving — add one line before the final reply ────────
#
# Replace the existing handle_done_saving with this version:

@bot.message_handler(commands=['donesaving'])
def handle_done_saving(message):
    chat_id = message.chat.id
    pending = get_pending(chat_id)
    if not pending:
        bot.reply_to(message, "⚠️ No active upload session. Start one with /upload [title]")
        return

    count = len(pending["collected"])
    title = pending["title"]
    clear_pending(chat_id)
    bot.reply_to(
        message,
        f"✅ Done! Saved {count} photo(s) under *'{title}'*.\n"
        f"Type *show me {title}* anytime to view them.\n"
        f"⏳ Extracting knowledge in the background…",
        parse_mode="Markdown"
    )
    # Trigger knowledge extraction without blocking the bot
    threading.Thread(
        target=extract_knowledge, args=(title, chat_id), daemon=True
    ).start()


# ── 4. Study command handlers — add these before the threading.Thread startup ─

@bot.message_handler(commands=['flashcard'])
def handle_flashcard(message):
    args = message.text.split(maxsplit=2)
    if len(args) < 2:
        bot.reply_to(message, "Usage: /flashcard [title]\n       /flashcard reverse [title]")
        return
    rest    = args[1:]
    reverse = rest[0].lower() == "reverse"
    title   = " ".join(rest[1:]) if reverse else " ".join(rest)
    title   = title.strip()
    if not title:
        bot.reply_to(message, "⚠️ Provide a document title. See /studydocs")
        return
    cmd_flashcard(message, title, reverse)

@bot.message_handler(commands=['mc'])
def handle_mc(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        bot.reply_to(message, "Usage: /mc [title]")
        return
    cmd_mc(message, args[1].strip())

@bot.message_handler(commands=['identify'])
def handle_identify(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        bot.reply_to(message, "Usage: /identify [title]")
        return
    cmd_identify(message, args[1].strip())

@bot.message_handler(commands=['tf'])
def handle_tf(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        bot.reply_to(message, "Usage: /tf [title]")
        return
    cmd_tf(message, args[1].strip())

@bot.message_handler(commands=['enum'])
def handle_enum(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        bot.reply_to(message, "Usage: /enum [title]")
        return
    cmd_enum(message, args[1].strip())

@bot.message_handler(commands=['search'])
def handle_search(message):
    args = message.text.split(maxsplit=2)
    if len(args) < 3:
        bot.reply_to(message, "Usage: /search [title] [query]\nExample: /search physics radiation")
        return
    cmd_search(message, args[1].strip(), args[2].strip())

@bot.message_handler(commands=['answer'])
def handle_answer(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        bot.reply_to(message, "Usage: /answer [your answer]")
        return
    cmd_answer(message, args[1].strip())

@bot.message_handler(commands=['studydocs'])
def handle_studydocs(message):
    cmd_studydocs(message)

@bot.message_handler(commands=['studystats'])
def handle_studystats(message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        bot.reply_to(message, "Usage: /studystats [title]")
        return
    cmd_studystats(message, args[1].strip())

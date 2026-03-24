import os

BOT_TOKEN = os.getenv("8745367828:AAFv-RV5R5QjCNqyUYrycj3tLbJ_aHttGuE")
ADMIN_ID = os.getenv("6630267758")
CHANNEL_LINK = os.getenv("https://t.me/azamov_academy")
GROQ_API_KEY = os.getenv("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")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN topilmadi!")

if not ADMIN_ID:
    raise ValueError("ADMIN_ID topilmadi!")
else:
    ADMIN_ID = int(ADMIN_ID)

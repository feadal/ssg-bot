import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
PROXY = os.getenv("PROXY")
ADMIN_IDS = [1751124669]
DB_PATH = "adil.db"

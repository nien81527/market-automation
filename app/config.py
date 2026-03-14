import os
from dotenv import load_dotenv

load_dotenv()

SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
SHEET_NAME = os.getenv("SHEET_NAME", "Sheet1")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
WATCH_THRESHOLD_PCT = float(os.getenv("WATCH_THRESHOLD_PCT", "2.0"))

SYMBOLS = [
    symbol.strip()
    for symbol in os.getenv("SYMBOLS", "VOO,QQQ").split(",")
    if symbol.strip()
]
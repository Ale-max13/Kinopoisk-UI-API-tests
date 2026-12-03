import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://api.poiskkino.dev/v1.4")
API_TOKEN = os.getenv("API_TOKEN")
UI_URL = "https://www.kinopoisk.ru/"
CHROME_BROWSER_PATH = os.getenv("CHROME_BROWSER_PATH")

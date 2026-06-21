from pathlib import Path
import importlib.util

DB_NAME = 'app.db'

BASE_DIR = Path(__file__).resolve().parent

# مسیر دیتابیس در داخل پوشه پروژه
DB_PATH = BASE_DIR / DB_NAME

TEMPLATE_DIR = BASE_DIR / "templates"

STATIC_DIR = BASE_DIR / "static"
STATIC_URL_PREFIX = "/static/" # پیشوند URL برای فایل‌های استاتیک
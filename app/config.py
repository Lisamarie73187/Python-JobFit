"""Settings in one place: paths, the model name, and the .env file."""

from pathlib import Path

from dotenv import load_dotenv

# Load .env once, before anything creates an API client.
load_dotenv()

APP_DIR = Path(__file__).parent
ROOT = APP_DIR.parent

DB_PATH = ROOT / "data" / "jobfit.db"
PROFILE_PATH = ROOT / "data" / "profile.yaml"
PROMPTS_DIR = APP_DIR / "prompts"

# Web pages allowed to call this API from a browser: JobFit's Vite dev server (its port is fixed
# in web/vite.config.ts). The deployed site gets added on Day 35.
CORS_ORIGINS = ["http://localhost:5180"]

MODEL = "claude-haiku-5-5"

# Dollars per million tokens for MODEL (prompts up to 100K tokens). Update these if MODEL changes.
INPUT_USD_PER_MTOK = 0.10
OUTPUT_USD_PER_MTOK = 0.50

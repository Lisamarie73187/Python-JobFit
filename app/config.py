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

MODEL = "claude-haiku-5-5"

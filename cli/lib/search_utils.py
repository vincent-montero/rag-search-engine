import json
from pathlib import Path

# cli/lib/search_utils.py → parents[0]=lib, [1]=cli, [2]=project root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
MOVIES_PATH = DATA_DIR / "movies.json"
STOPWORDS_PATH = DATA_DIR / "stopwords.txt"
CACHE_DIR = PROJECT_ROOT / "cache"

DEFAULT_SEARCH_LIMIT = 5


def load_movies() -> list[dict]:
    with open(MOVIES_PATH, "r") as f:
        return json.load(f)["movies"]


def load_stopwords() -> list[str]:
    with open(STOPWORDS_PATH, "r") as f:
        return f.read().splitlines()

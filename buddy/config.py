import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    api_key: str
    threshold: float
    docs_path: Path = Path('docs')
    index_path: Path = Path('index.json')


def load_settings() -> Settings:
    load_dotenv()
    try:
        threshold = float(os.getenv('BUDDY_SIMILARITY_THRESHOLD', '0.3'))
        if not -1 <= threshold <= 1:
            raise ValueError
    except ValueError:
        raise ValueError('Invalid similarity threshold') from None
    return Settings(api_key=os.getenv('GEMINI_API_KEY', ''), threshold=threshold)

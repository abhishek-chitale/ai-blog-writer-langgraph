import json
from datetime import datetime
from pathlib import Path

HISTORY_FILE = Path("data/history/blog_history.json")

def load_history():
    if not HISTORY_FILE.exists():
        return []
    try:
        return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_history(history):
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
    HISTORY_FILE.write_text(
        json.dumps(history[:50], indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

def add_history(topic: str, blog: str):
    history = load_history()
    history.insert(0, {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "topic": topic,
        "blog": blog,
        "created_at": datetime.now().strftime("%d %b %Y, %I:%M %p"),
    })
    save_history(history)

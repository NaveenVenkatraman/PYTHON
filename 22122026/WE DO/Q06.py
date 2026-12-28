
from pathlib import Path

path = Path("data") / "settings.txt"

if path.exists():
    print("Settings found:")
    print(path.read_text(encoding="utf-8"))
else:
    print("File not found:", path)



# Q6: Locate and read a settings file (inspect_settings.py)
# Run this from the project folder.
from pathlib import Path

path = Path("data") / "settings.txt"

if path.exists():
    print("Settings found:")
    print(path.read_text(encoding="utf-8"))
else:
    print("File not found:", path)

# To test the missing-file case, rename data/settings.txt and run again.

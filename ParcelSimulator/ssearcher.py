
from pathlib import Path

root = Path(r"C:\Users\evanr\Documents\ParcelSimulator\ExtractedGameAssets\legacy")

needle = "No more parcel deliveries today. Go to bed to start the next day."

encodings = [
    needle.encode("utf-8"),
    needle.encode("utf-16-le"),
]

for file in root.rglob("*"):
    if not file.is_file():
        continue

    try:
        data = file.read_bytes()
        if any(encoded in data for encoded in encodings):
            print(file)
    except (PermissionError, OSError):
        pass

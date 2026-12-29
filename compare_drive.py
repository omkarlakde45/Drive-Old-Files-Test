
import json
from datetime import datetime, timezone

with open("drive_files.json", "r", encoding="utf-8-sig") as f:
    files = json.load(f)

cutoff = datetime(2025, 1, 1, tzinfo=timezone.utc)
old_files = []

for file in files:
    modified = file.get("ModTime")
    if not modified:
        continue

    date = datetime.fromisoformat(modified.replace("Z", "+00:00"))

    if date < cutoff:
        old_files.append((file.get("Path", file.get("Name", "")), modified))

print("Total files listed by rclone:", len(files))
print("Files modified before 2025:", len(old_files))
print("\nOlder files:")

for path, modified in old_files:
    print(f"{modified} | {path}")

with open("rclone_old_files.txt", "w", encoding="utf-8") as f:
    for path, modified in old_files:
        f.write(f"{modified} | {path}\n")

print("\nSaved results to rclone_old_files.txt")

import os
import shutil

SOURCE = "sample_logs"
DEST_ROOT = "sorted_logs"

for name in os.listdir(SOURCE):
    path = os.path.join(SOURCE, name)
    if not os.path.isfile(path):
        continue

    if name.startswith("auth"):
        folder = "auth"
    elif name.startswith("web"):
        folder = "web"
    elif name.startswith("system"):
        folder = "system"
    else:
        folder = "other"

    dest = os.path.join(DEST_ROOT, folder)
    os.makedirs(dest, exist_ok=True)
    shutil.move(path, os.path.join(dest, name))
    print(f"Moved {name} -> {dest}")
import os
import shutil

SOURCE = "sample_logs"
DEST = "sorted_logs"


def category(name):
    if name.startswith("auth"):
        return "auth"
    if name.startswith("web"):
        return "web"
    if name.startswith("system"):
        return "system"
    return "other"


summary = {}

for name in sorted(os.listdir(SOURCE)):
    path = os.path.join(SOURCE, name)
    if not os.path.isfile(path):
        continue
    folder = category(name)
    target = os.path.join(DEST, folder)
    os.makedirs(target, exist_ok=True)
    with open(path) as f:
        lines = len(f.readlines())
    shutil.move(path, os.path.join(target, name))
    print(f"Moved {name} -> {target}")
    summary.setdefault(folder, []).append((name, lines))

with open("summary.txt", "w") as report:
    report.write("Log organiser summary\n")
    for folder, files in sorted(summary.items()):
        total = sum(n for _, n in files)
        report.write(f"\n{folder}: {len(files)} file(s), {total} line(s)\n")
        for name, n in files:
            report.write(f"  - {name}: {n} line(s)\n")

print("Report saved to summary.txt")
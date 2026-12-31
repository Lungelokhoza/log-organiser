import argparse
import os
import shutil
import sys
from collections import Counter

parser = argparse.ArgumentParser(
    description="Sort log files into folders and flag possible brute-force logins."
)
parser.add_argument("--source", default="sample_logs", help="folder containing the log files")
parser.add_argument("--threshold", type=int, default=2, help="failed logins that trigger an alert")
args = parser.parse_args()

SOURCE = args.source
DEST = "sorted_logs"
THRESHOLD = args.threshold

if not os.path.isdir(SOURCE):
    print(f"Folder not found: {SOURCE}")
    sys.exit(1)


def category(name):
    if name.startswith("auth"):
        return "auth"
    if name.startswith("web"):
        return "web"
    if name.startswith("system"):
        return "system"
    return "other"


def find_failed_logins(folder):
    failed = Counter()
    if not os.path.isdir(folder):
        return failed
    for name in sorted(os.listdir(folder)):
        with open(os.path.join(folder, name)) as f:
            for line in f:
                if "Failed login" in line:
                    failed[line.split()[-1]] += 1
    return failed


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

failed = find_failed_logins(os.path.join(DEST, "auth"))

with open("summary.txt", "w") as report:
    report.write("Log organiser summary\n")
    for folder, files in sorted(summary.items()):
        total = sum(n for _, n in files)
        report.write(f"\n{folder}: {len(files)} file(s), {total} line(s)\n")
        for name, n in files:
            report.write(f"  - {name}: {n} line(s)\n")
    report.write("\nSecurity alerts\n")
    if not failed:
        report.write("  No failed logins found.\n")
    for ip, count in failed.items():
        if count >= THRESHOLD:
            report.write(f"  ALERT: {ip} had {count} failed logins (possible brute force)\n")
        else:
            report.write(f"  {ip}: {count} failed login(s)\n")

print("Report saved to summary.txt")
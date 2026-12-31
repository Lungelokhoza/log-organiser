import argparse
import os
import shutil
import sys
from collections import defaultdict
from datetime import datetime, timedelta

parser = argparse.ArgumentParser(
    description="Sort log files into folders and flag possible brute-force logins."
)
parser.add_argument("--source", default="sample_logs", help="folder containing the log files")
parser.add_argument("--threshold", type=int, default=3, help="failed logins that trigger an alert")
parser.add_argument("--window", type=int, default=5, help="time window in minutes")
args = parser.parse_args()

SOURCE = args.source
DEST = "sorted_logs"
THRESHOLD = args.threshold
WINDOW = timedelta(minutes=args.window)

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


def parse_time(line):
    try:
        return datetime.strptime(" ".join(line.split()[:2]), "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None


def find_failed_logins(folder):
    failed = defaultdict(list)
    if not os.path.isdir(folder):
        return failed
    for name in sorted(os.listdir(folder)):
        with open(os.path.join(folder, name)) as f:
            for line in f:
                if "Failed login" in line:
                    failed[line.split()[-1]].append(parse_time(line))
    return failed


def has_burst(times, threshold, window):
    times = sorted(t for t in times if t is not None)
    for i in range(len(times) - threshold + 1):
        if times[i + threshold - 1] - times[i] <= window:
            return True
    return False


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
    for ip, times in sorted(failed.items()):
        count = len(times)
        if has_burst(times, THRESHOLD, WINDOW):
            report.write(
                f"  ALERT: {ip} had {THRESHOLD}+ failed logins within "
                f"{args.window} min ({count} total, possible brute force)\n"
            )
        else:
            report.write(
                f"  {ip}: {count} failed login(s), none clustered within {args.window} min\n"
            )

print("Report saved to summary.txt")

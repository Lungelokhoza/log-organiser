# Log Organiser

A Python script that sorts log files into folders by type (auth, web, system, other), writes a summary report and flags IP addresses with repeated failed logins as possible brute-force attacks.

## How to run

```
bash make_samples.sh
python3 organiser.py
cat summary.txt
```

`make_samples.sh` creates a folder of made-up sample logs. The script moves each file into `sorted_logs/` and saves the report.

## Options

```
python3 organiser.py --source my_logs --threshold 5
```

- `--source`: the folder that contains the log files (default: `sample_logs`)
- `--threshold`: how many failed logins from one IP trigger an alert (default: 2)
- `--help`: shows all options

## Example output

```
Log organiser summary

auth: 2 file(s), 4 line(s)
  - auth.log: 3 line(s)
  - auth_old.log: 1 line(s)

other: 1 file(s), 1 line(s)
  - notes.txt: 1 line(s)

system: 1 file(s), 1 line(s)
  - system.log: 1 line(s)

web: 1 file(s), 1 line(s)
  - web.log: 1 line(s)

Security alerts
  ALERT: 192.168.1.20 had 2 failed logins (possible brute force)
  10.0.0.8: 1 failed login(s)
```

## How it works

- Files are sorted by the start of their name (auth, web, system) and anything else goes to `other`.
- Failed logins are counted per IP in the sorted auth logs.
- The alert threshold is 2 so the small sample data triggers an alert. It can be changed at the top of the script.

## What I learned

- Linux file management (mkdir, mv, cp) and how to do the same things in Python with `os` and `shutil`
- Reading files, counting patterns and building a report
- Using Git and GitHub Codespaces

## Next steps

- Let the user choose the folder and threshold from the command line
- Read timestamps and flag IPs that fail several times within a few minutes
# Log Organiser

A Python script that sorts log files into folders by type (auth, web, system, other) and writes a summary report with the number of files and lines in each folder.

## How to run

```
bash make_samples.sh
python3 organiser.py
cat summary.txt
```

`make_samples.sh` creates a folder of made-up sample logs. The script then moves each file into `sorted_logs/` and saves the report.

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
```

## What I learned

- Linux file management (mkdir, mv, cp) and how to do the same things in Python with `os` and `shutil`
- Reading files and building a report
- Using Git and GitHub Codespaces

## Next steps

- Run my failed-login detector on the sorted auth logs and add its alerts to the report
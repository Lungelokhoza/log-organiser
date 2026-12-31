#!/bin/bash
mkdir -p sample_logs
printf '2026-12-31 10:00:01 Failed login from 192.168.1.20\n2026-12-31 10:00:20 Failed login from 192.168.1.20\n2026-12-31 10:00:45 Failed login from 192.168.1.20\n2026-12-31 10:01:10 Failed login from 10.0.0.8\n' > sample_logs/auth.log
printf '2026-12-31 08:15:00 Successful login from 192.168.1.5\n2026-12-31 09:00:00 Failed login from 10.0.0.8\n2026-12-31 11:30:00 Failed login from 10.0.0.8\n' > sample_logs/auth_old.log
echo "2026-12-31 10:05:00 GET /index.html 200" > sample_logs/web.log
echo "2026-12-31 07:00:00 Service started" > sample_logs/system.log
echo "random notes" > sample_logs/notes.txt
echo "Sample logs created in sample_logs/"

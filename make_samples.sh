#!/bin/bash
mkdir -p sample_logs
printf 'Failed login from 192.168.1.20\nFailed login from 192.168.1.20\nFailed login from 10.0.0.8\n' > sample_logs/auth.log
echo "Successful login from 192.168.1.5" > sample_logs/auth_old.log
echo "GET /index.html 200" > sample_logs/web.log
echo "Service started" > sample_logs/system.log
echo "random notes" > sample_logs/notes.txt
echo "Sample logs created in sample_logs/"
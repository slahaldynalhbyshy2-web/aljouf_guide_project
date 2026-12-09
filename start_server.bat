@echo off
chcp 65001 >nul
title Al Jouf Guide Server
start "" "http://localhost:8000"
python -m http.server 8000
pause
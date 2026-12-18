@echo off
title SNATCHER — 24/7 Global Denim Scanner
cd /d "%~dp0"
echo Installing/verifying Python packages...
pip install -r requirements.txt --quiet
echo Starting SNATCHER web app + continuous scanner...
start "" http://127.0.0.1:5050
python app.py
pause

@echo off
echo =========================================
echo  Delhi Diaries - Game Launcher Setup
echo =========================================

echo 1. Checking Virtual Environment...
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

echo 2. Activating Environment...
call venv\Scripts\activate.bat

echo 3. Installing Required Packages (Flask, Pygame)...
python -m pip install --upgrade pip -q
pip install flask flask-cors pygame -q

echo 4. Starting the Background Game Server...
echo Leave this window open while playing!
python game_launcher.py

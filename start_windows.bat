@echo off
chcp 65001 >nul
echo ==========================================
echo Astral Sigil: Pixel Covenant
echo 星痕刻印：像素契约
echo ==========================================

if not exist ".venv" (
    echo [1/3] Creating virtual environment...
    python -m venv .venv
)

echo [2/3] Installing dependencies...
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt

echo [3/3] Starting game...
python run_game.py

pause

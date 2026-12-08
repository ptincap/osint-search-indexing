@echo off
rem Setup for Windows: creates .venv and installs requirements.txt.
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    py -3 -m venv .venv
    if errorlevel 1 (
        echo Gagal membuat virtual environment. Pastikan Python 3 terpasang.
        exit /b 1
    )
)

".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 exit /b 1
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 exit /b 1

echo Setup selesai. Jalankan aplikasi dengan: run.bat

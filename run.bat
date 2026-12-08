@echo off
rem Run the Streamlit app (Windows). Run setup.bat first.
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Virtual environment belum tersedia. Jalankan setup.bat terlebih dahulu.
    exit /b 1
)

".venv\Scripts\python.exe" -m streamlit run app.py %*

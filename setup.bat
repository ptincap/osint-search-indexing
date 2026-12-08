@echo off
rem Pasang dependensi ke Python embedded di folder python\ (tidak perlu Python terpasang di sistem).
setlocal
cd /d "%~dp0"

if not exist "python\python.exe" (
    echo Python embedded tidak ditemukan di folder python\.
    exit /b 1
)

"python\python.exe" -m pip install --no-warn-script-location -r requirements.txt
if errorlevel 1 exit /b 1

echo Setup selesai. Jalankan aplikasi dengan: run.bat

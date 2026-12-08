@echo off
rem Jalankan aplikasi Streamlit menggunakan Python embedded di folder python\.
setlocal
cd /d "%~dp0"

if not exist "python\python.exe" (
    echo Python embedded tidak ditemukan di folder python\.
    exit /b 1
)

"python\python.exe" -m streamlit run app.py %*

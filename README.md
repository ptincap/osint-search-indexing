# Cek Situs Terindeks Google (Streamlit)

Aplikasi Streamlit untuk memeriksa apakah daftar domain terindeks Google dengan memeriksa `robots.txt` dan meta tag `noindex` pada halaman utama masing-masing domain. Hasil akhir tersedia sebagai tabel di UI dan dapat diunduh sebagai file CSV.

## Prasyarat

- Windows, Linux, atau macOS
- Python 3.10 atau lebih (dikirim dengan installer [python.org](https://www.python.org/downloads/))

## Setup

Jalankan salah satu dari berikut untuk membuat virtual environment dan menginstal dependensi:

- Windows: `setup.bat`
- Linux/macOS: `./setup.sh`

## Menjalankan aplikasi

- Windows: `run.bat`
- Linux/macOS: `./run.sh`

Aplikasi akan berjalan di `http://localhost:8501`.

## Struktur file

- `app.py` — kode aplikasi Streamlit
- `requirements.txt` — daftar dependensi
- `setup.bat` / `setup.sh` — pembuatan virtual environment
- `run.bat` / `run.sh` — menjalankan aplikasi

## Cara pakai

1. Buka aplikasi Streamlit.
2. Unggah file teks (`.txt`) berisi daftar domain (satu domain per baris, baris mulai `#` diabaikan).
3. Klik "Mulai Memeriksa".
4. Setelah semua domain diperiksa, klik "Unduh Hasil (CSV)" untuk mengunduh hasil sebagai CSV (`hasil_cek_situs.csv`).

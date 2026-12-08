# Cek Situs Terindeks Google (Streamlit)

Aplikasi Streamlit untuk memeriksa apakah daftar domain terindeks Google dengan memeriksa `robots.txt` dan meta tag `noindex` pada halaman utama masing-masing domain. Hasil tersedia sebagai tabel di UI dan dapat diunduh sebagai CSV.

## Prasyarat

- Windows 64-bit
- **Tidak perlu** menginstal Python. Aplikasi membawa Python embedded di folder `python\`.

## Setup (sekali saja)

Jalankan `setup.bat` untuk memasang dependensi ke Python embedded.

## Menjalankan aplikasi

Jalankan `run.bat`, lalu buka `http://localhost:8501` di browser.

## Struktur file

- `app.py` — kode aplikasi Streamlit
- `requirements.txt` — daftar dependensi
- `python\` — Python embedded beserta dependensinya
- `setup.bat` — memasang dependensi
- `run.bat` — menjalankan aplikasi

## Cara pakai

1. Unggah file teks (`.txt`) berisi daftar domain (satu domain per baris; baris diawali `#` diabaikan).
2. Klik "Mulai Memeriksa".
3. Setelah selesai, klik "Unduh Hasil (CSV)".

## Catatan portabilitas

Folder `python\` berisi Python yang sudah lengkap dengan dependensi. Untuk memindahkan aplikasi, salin seluruh folder proyek (tanpa `.git`) ke komputer lain, lalu jalankan `run.bat`.

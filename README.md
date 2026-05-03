# 🌱 Smart Farming Tracker

**Smart Farming Tracker** adalah aplikasi *desktop* berbasis sistem *dashboard admin* yang dirancang untuk membantu pengelolaan dan pemantauan data pertanian cerdas secara berkala. Aplikasi ini dibangun menggunakan Python dengan *framework* antarmuka grafis **PySide6** dan penyimpanan data persisten menggunakan **SQLite**.

Proyek ini dibuat untuk memenuhi tugas akhir (Mini Project) mata kuliah Pemrograman Visual.

## ✨ Fitur Utama

- **Dashboard Interaktif**: Menampilkan ringkasan data *real-time* (Total Tanaman, Status Sehat, Perlu Pantauan, dan Terkena Hama) dalam bentuk *cards* bergaya web modern.
- **Manajemen Data (CRUD)**: Fungsionalitas penuh untuk menambah (Create), membaca (Read), memperbarui (Update), dan menghapus (Delete) data tanaman beserta riwayat perawatannya.
- **Pencarian & Filter Cerdas**: Pencarian data spesifik berdasarkan ID/Jenis tanaman dan filter berdasarkan status kesehatan tanaman.
- **Separation of Concerns (SoC)**: Struktur kode yang rapi dan modular, memisahkan antara *Model* (Database), *View* (UI/Dialog), *Controller* (Logika Utama), dan *Styling* (QSS).
- **Desain Modern**: Antarmuka bersih tanpa garis *grid* kaku, dilengkapi dengan *badge* indikator warna otomatis untuk status kesehatan.

## 🛠️ Teknologi yang Digunakan

- **Bahasa Pemrograman**: Python 3.x
- **GUI Framework**: PySide6
- **Database**: SQLite3 (Bawaan Python)
- **Styling**: QSS (Qt Style Sheets)

## 📂 Struktur Proyek
```text
pv26-miniproject-MonitoringTanaman-F1D02310061/
│
├── main.py              # Layer Controller & UI Utama Dashboard
├── dialogs.py           # Layer View (Form Dialog Pop-up)
├── database.py          # Layer Model (Logika & Koneksi SQLite)
├── style.qss            # Layer Visual / Styling CSS
└── README.md            # Dokumentasi Proyek

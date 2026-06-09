# SIMKUL-OPTIMIZER

Sistem Optimasi Penjadwalan Mata Kuliah Menggunakan Hill Climbing, Simulated Annealing, dan Genetic Algorithm.
Aplikasi web berbasis Flask Python lengkap, modern, dan siap deployment untuk memenuhi tugas mata kuliah Kecerdasan Buatan dengan topik "Pencarian Lokal dan Optimasi".

## Fitur
- **Hill Climbing**: Simple, Steepest Ascent, Stochastic, Random Restart.
- **Simulated Annealing**: Custom Cooling Rate, T0, dll.
- **Genetic Algorithm**: Tournament Selection, Single Point Crossover, Random Slot Mutation.
- **Dashboard & Comparison**: Bandingkan kinerja setiap algoritma.
- **Export**: Export jadwal ke format PDF dan Excel.

## Instalasi

1. Clone repositori ini atau download source code.
2. Buat virtual environment: `python -m venv venv`
3. Aktifkan virtual environment:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Jalankan aplikasi: `python app.py`

*Catatan: Database dan dummy dataset akan otomatis di-generate saat pertama kali dijalankan.*

## Struktur Folder
- `algorithms/`: Logika algoritma pencarian lokal dan optimasi.
- `database/`: Model SQLite dan file seeder.
- `routes/`: Routing aplikasi Flask.
- `services/`: Helper logic dan exporter.
- `static/`: Aset CSS, JS, dan Gambar.
- `templates/`: File HTML Bootstrap 5.

## Deployment Guide
Aplikasi ini dapat langsung dideploy ke platform Render menggunakan file `render.yaml` dan `Procfile` yang telah disediakan.

## Penjelasan Algoritma
- **Hill Climbing**: Melakukan pencarian tetangga terdekat secara lokal, jika lebih baik akan diambil.
- **Simulated Annealing**: Menggunakan konsep probabilitas pendinginan (cooling schedule) untuk dapat keluar dari local optimum.
- **Genetic Algorithm**: Menggunakan konsep evolusi biologis (seleksi, crossover, mutasi) untuk populasi individu jadwal.

---
*Dibuat untuk tugas mata kuliah Kecerdasan Buatan.*

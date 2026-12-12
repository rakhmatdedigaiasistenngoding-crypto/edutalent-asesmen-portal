# Laporan Teknis Step-27X: Assessment Input Layer (Real User Input)

## Deskripsi
Implementasi "Layer Input" yang mengubah interaksi pengguna dari input angka manual menjadi kuesioner berbasis pertanyaan nyata. Sistem kini mampu melakukan penilaian (scoring) otomatis dari jawaban skala Likert (1-5) menjadi vector data yang dimengerti oleh Engine.

## Perubahan yang Dilakukan

### 1. Database & Model (Step-27X-A)
- **Tabel `questions`**: Menyimpan butir pertanyaan asesmen.
    - Kolom: `text`, `dimension` (trait/riasec/environment), `key` (indeks vector), `weight`.
- **`QuestionSeeder`**: Mengisi 20+ pertanyaan awal yang mencakup semua dimensi (Big Five, RIASEC, dan Lingkungan).

### 2. Antarmuka Pengguna (Step-27X-B)
- **`assessment.blade.php`**: Perubahan total UI.
    - Mengambil pertanyaan secara dinamis dari database.
    - Menggunakan input radio button skala 1-5.
    - Validasi sisi klien (Alpine.js) untuk memastikan semua pertanyaan terjawab.

### 3. Engine Adapter & Pipeline (Step-27X-C & D)
- **`ScoringService`**: Menangani logika konversi jawaban.
    - Mengelompokkan jawaban berdasarkan dimensi dan key.
    - Menghitung nilai rata-rata per kategori.
    - Menghasilkan vector input untuk `EngineService`.
- **`AssessmentController`**: Refaktorisasi method `run()`.
    - Menerima payload `answers` (JSON).
    - Menghubungkan alur: Kuesioner -> Scoring -> Engine -> Result.

### 4. Data Riil (Step-27X-E)
- **`ProfessionSeeder`**: Menambahkan data profesi riil (Chef, Pemandu Wisata, Guru SD, dll) dengan mapping vector yang lebih akurat sesuai data kamus profesi.

## Cara Testing
1. Jalankan migrasi dan seeder:
   ```bash
   php artisan migrate
   php artisan db:seed --class=QuestionSeeder
   php artisan db:seed --class=ProfessionSeeder
   ```
2. Buka halaman `/assessment`.
3. Isi kuesioner dan submit.
4. Hasil rekomendasi akan muncul berdasarkan jawaban Anda.

---
**Status: Selesai (Step-27X)**

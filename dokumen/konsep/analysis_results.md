# Laporan Analisis Konsep vs. Implementasi Sistem Shiro Asesmen

Laporan ini merangkum hasil audit terhadap file-file konsep di folder `dokumen` dan perbandingannya dengan kode sumber saat ini.

## 📊 Ringkasan Temuan
Secara garis besar, terdapat **kesenjangan signifikan** antara konsep yang telah "LOCKED" (dibekukan sebagai standar) dengan implementasi teknis di dalam folder `app/` dan `database/`. Implementasi saat ini masih bersifat dasar (*generic*), sedangkan dokumen konsep menuntut logika yang jauh lebih spesifik dan adaptif.

---

## 🔍 Detail Analisis & Inkonsistensi

### 1. Perbedaan Logika Pembobotan (Weighting)
*   **Dokumen Konsep (`CORE_v05_LOCKED`):** Menyebutkan "Perhitungan Domain (Bobot 50:50)" dan sistem Hybrid.
*   **Implementasi (`EngineService.php:L44`):** Menggunakan rumus:
    `score = (trait * 0.5) + (riasec * 0.3) + (env * 0.2)`.
*   **Masalah:** Pembobotan di kode tidak mencerminkan filosofi 50:50 yang ada di dokumen. Selain itu, pembobotan 20% untuk lingkungan (`env`) di kode terlalu menyederhanakan peran "Condition & Operational Module".

### 2. Struktur Data Indikator Lingkungan (I1 - I15)
*   **Dokumen Konsep (`CORE_v05_LOCKED` & `ProfessionEngine_v05_LOCKED`):** Mendefinisikan **15 indikator spesifik** (I1-I15) dengan kategori *Critical*, *Informative*, dan *Not Relevant*.
*   **Implementasi (`ProfessionSeeder.php`):** Hanya menggunakan array 3 angka acak untuk `environment`.
*   **Potensi Masalah:** Sistem tidak akan bisa mendeteksi kondisi "Critical" (misal: I6 Darah/Luka bagi dokter) jika datanya tidak mengikuti struktur I1-I15. Ini bisa merusak validitas rekomendasi profesi.

### 3. Ketidaksesuaian Dimensi Kepribadian (Big Five)
*   **Dokumen Konsep:** Berbasis Big Five (5 Dimensi: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism).
*   **Implementasi (`ProfessionSeeder.php:L20`):** Kolom `trait` hanya berisi array 3 angka.
*   **Potensi Masalah:** Kepribadian "Big Five" secara definisi memiliki 5 dimensi. Penggunaan 3 angka di kode merusak landasan psikometri sistem.

### 4. Ketiadaan Adjustment Engine (Fungsi Penyesuaian)
*   **Dokumen Konsep:** Menyaratkan aturan baku: "Maksimal turun 1 tingkat kategori", "Maksimal pengaruh total 15%", dan "Maksimal 2 indikator kritikal".
*   **Implementasi:** Tidak ada logika ini di `EngineService.php`. Hasil hanya berupa skor linear biasa.
*   **Risiko:** Sistem saat ini bisa memberikan rekomendasi yang secara teknis tidak mungkin dilakukan oleh user karena mengabaikan batasan kondisi fisik/operasional.

### 5. Multi-Stage System (SMP vs SMA vs Mahasiswa)
*   **Dokumen Konsep:** Menetapkan perbedaan output (SMP/SMA → Domain, Mahasiswa/Umum → Profesi).
*   **Implementasi:** Belum ada logika pemisahan ini di `EngineService`.

---

## ⚠️ Potensi Masalah & Risiko Kerusakan Sistem
1.  **Kegagalan Skema PKM/Publikasi:** Jika sistem dibangun tanpa mengikuti dokumen LOCKED, maka klaim ilmiah dalam proposal PKM dan artikel publikasi (Skema B & C) akan menjadi tidak valid karena tidak ada bukti implementasi teknis yang sesuai.
2.  **Skalabilitas Data:** Basis data profesi akan berantakan jika pengisian data awal tidak mengikuti format 15 indikator lingkungan dan 5 dimensi kepribadian.
3.  **Akurasi Rendah:** Rekomendasi profesi akan terasa "dangkal" karena hanya berdasarkan kemiripan angka kasar, bukan berdasarkan kecocokan indikator operasional yang kritikal.

---

## 💡 Rekomendasi Tindakan Segera
1.  **Sinkronisasi Metadata:** Update `ProfessionSeeder` agar mengikuti struktur data di `KamusProfesi_v03a_LOCKED`.
2.  **Refactor EngineService:** Tambahkan tahap *Adjustment* setelah perhitungan skor dasar untuk mengakomodasi penalti dari indikator lingkungan.
3.  **Standarisasi Array:** Pastikan semua vector similarity menggunakan panjang array yang konsisten (Trait: 5, RIASEC: 6, Environment: 15).

---
**Status Analisis:** Selesai. Laporan ini disimpan di folder `dokumen/` untuk referensi pengembangan.

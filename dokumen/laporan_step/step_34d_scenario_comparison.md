# LAPORAN PENGEMBANGAN: STEP-34D
## JUDUL: Perbandingan Antar Skenario (Delta Logic)

**Status:** Selesai  
**Tanggal Eksekusi:** 2026-04-20  
**Folder Terkait:** `app/Http/Controllers/AssessmentController.php`, `resources/views/result/show.blade.php`

---

### DESKRIPSI PENGERJAAN
Pada step ini, sistem meningkatkan kemampuan analisis perbandingan antar skenario dengan menghitung selisih (delta) skor kecocokan dan mendeteksi jika terjadi pergeseran profesi peringkat pertama.

---

### RINCIAN IMPLEMENTASI

#### [34D.1] Logika Delta di Controller
- **Apa yang dikerjakan:** Menghitung `score_diff` (selisih skor) antara skenario simulasi dengan skenario baseline (current).
- **Logika:** `(Scenario Score) - (Baseline Score)`.
- **Tujuan:** Memberikan angka kuantitatif seberapa besar dampak perubahan profil terhadap tingkat kecocokan profesi.

#### [34D.2] UI Indikator Perbandingan
- **Indikator Persentase:** Menampilkan angka selisih (misal: `+5.2% vs saat ini`) dengan warna hijau jika naik dan merah jika turun.
- **Auto-Detection Insight:** Jika simulasi menghasilkan profesi teratas yang *berbeda* dari aslinya, sistem akan menampilkan box highlight kuning:
    - *"✨ Perubahan profil ini membuka potensi baru di bidang [Nama Profesi]..."*
- **Tujuan:** Mempermudah user membandingkan hasil secara instan tanpa perlu mengingat skor sebelumnya.

---

### ALASAN & TUJUAN
- **Alasan:** Data skenario akan kurang bermakna jika user tidak bisa melihat "seberapa jauh" perbedaannya dari profil asli mereka.
- **Tujuan:** Memberikan pengalaman interaktif di mana user merasa bahwa perubahan karakter/minat mereka benar-benar berdampak nyata pada sistem rekomendasi.

---

### AUDIT & VALIDASI
- **Looping:** Berjalan lancar untuk 3 skenario (current, improved, shift).
- **Precision:** Delta dihitung dengan presisi desimal yang sama dengan skor utama (1 angka di belakang koma).
- **Guard Logic:** Penanganan kondisi profesi sama vs profesi berubah sudah berfungsi dengan benar menggunakan conditional rendering di Blade.
